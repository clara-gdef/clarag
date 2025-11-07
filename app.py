import os

import numpy as np
import openai
import streamlit as st

from data_processing import chunk_text, clean_wikipedia_html

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY") or None
EMBEDDING_MODEL = "text-embedding-3-small"


def cosine_similarity(a: np.array, b: np.array) -> np.array:
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def main():
    openai.api_key = OPENAI_API_KEY
    # Main page
    st.set_page_config(page_title="Wikipedia RAG", layout="centered")
    st.title("🧠 Wikipedia (cla)RAG")

    # URL field
    url = st.text_input("Paste a Wikipedia URL",
                        value="https://en.wikipedia.org/wiki/Ada_Lovelace")
    if st.button("Load page") and url:
        with st.spinner("Scraping Wikipedia..."):
            text = clean_wikipedia_html(url)
            st.session_state["text"] = text

        with st.spinner("Chunking & embedding..."):
            chunks = chunk_text(st.session_state["text"])
            st.session_state["chunks"] = chunks
            embeddings = []
            for chunk in chunks:
                emb = openai.embeddings.create(model=EMBEDDING_MODEL, input=chunk)
                embeddings.append(emb.data[0].embedding)
            st.session_state["embeddings"] = embeddings
            st.session_state["chunks"] = chunks
            st.session_state["messages"] = [{"role": "assistant", "content": "Ask me anything about this page!"}]

    # Chat UI
    if "messages" in st.session_state:
        st.markdown("---")
        # Custom chat-like container
        chat_container = st.container(height=400, border=True)

        # Render chat history (ChatGPT style)
        with chat_container:
            for msg in st.session_state["messages"]:
                if msg["role"] == "user":
                    st.markdown(f"""
                        <div style="background-color:#DCF8C6; padding:8px 12px; border-radius:10px; 
                                    margin:5px 0; text-align:right; max-width:80%; float:right; clear:both;">
                            {msg['content']}
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div style="background-color:#F1F0F0; padding:8px 12px; border-radius:10px;
                                    margin:5px 0; text-align:left; max-width:80%; float:left; clear:both;">
                            {msg['content']}
                        </div>
                        """, unsafe_allow_html=True)

        # User input bar at the bottom
        user_input = st.chat_input("Type your question...")
        if user_input:
            st.session_state["messages"].append({"role": "user", "content": user_input})
            with st.spinner("Thinking..."):
                q_emb = openai.embeddings.create(model="text-embedding-3-small", input=user_input).data[0].embedding
                sims = [cosine_similarity(q_emb, e) for e in st.session_state["embeddings"]]
                top_ids = np.argsort(sims)[::-1][:3]
                context = "\n\n".join(st.session_state["chunks"][i] for i in top_ids)
                prompt = f"Use the context to answer concisely.\n\nContext:\n{context}\n\nQuestion: {user_input}"
                resp = openai.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.2
                )
                answer = resp.choices[0].message.content
            st.session_state["messages"].append({"role": "assistant", "content": answer})
            st.rerun()


if __name__ == "__main__":
    main()
