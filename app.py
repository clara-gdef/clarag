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
        st.success(f"Loaded {len(chunks)} chunks.")


    # Chat
    if "embeddings" in st.session_state:
        st.subheader("Start Chatting!")
        q = st.text_input("Your question:")
        if st.button("Ask") and q:
            with st.spinner("Thinking..."):
                q_emb = openai.embeddings.create(model=EMBEDDING_MODEL, input=q).data[0].embedding
                sims = [cosine_similarity(q_emb, e) for e in st.session_state["embeddings"]]
                top_ids = np.argsort(sims)[::-1][:3]
                context = "\n\n".join(st.session_state["chunks"][i] for i in top_ids)
                prompt = f"Answer the question using only the context below.\n\nContext:\n{context}\n\nQuestion: {q}"
                resp = openai.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0
                )
                answer = resp.choices[0].message.content
                st.markdown("Answer")
                st.write(answer)


if __name__ == "__main__":
    main()
