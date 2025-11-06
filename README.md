# The ClaRAG Chatbot

## Introduction

This project is a **Retrieval-Augmented Generation (RAG)** demo built in Python.  
It allows a user to **chat with an AI assistant** about a user-provided wikipedia page.



## Installation

This repo uses [Poetry](https://python-poetry.org/) to manage code environments as well as dependencies. You will need to [install](https://python-poetry.org/docs/#installation) it to run the demo.



Clone the repo.

```bash
git clone https://github.com/yourusername/wikipedia-rag.git
cd ClaRAG
```
Install dependencies with Poetry

Make sure you have Poetry installed:

```bash
pip install poetry
```


Then install project dependencies:

poetry install


Set your OpenAI API key

You can either export it in your environment:

export OPENAI_API_KEY="sk-..."


Or, if you prefer, create a .env file (optional) and load it via python-dotenv:

OPENAI_API_KEY=sk-...

▶️ Run the app

To launch the Streamlit app:

poetry run streamlit run wiki_rag_app.py


Then open your browser at:
👉 http://localhost:8501

🧩 Usage

Paste a Wikipedia URL (e.g. https://en.wikipedia.org/wiki/Artificial_intelligence
)

Click "Load page" → the app scrapes and processes the text

Ask any question in the chat box — the model will answer based only on the page content

🧠 RAG Pipeline Summary
Wikipedia URL → Scraper → Text chunks → Embeddings → Similarity Search → GPT-4o-mini Answer


Scrape: Extract main article text from the Wikipedia page.

Chunk: Split the text into manageable segments (~800 tokens).

Embed: Convert each chunk into a numerical vector using OpenAI embeddings.

Retrieve: When a question is asked, find the chunks with the highest cosine similarity to the question embedding.

Generate: Send these chunks as context to GPT-4o-mini to form a grounded answer.

📁 Project Structure
.
├── wiki_rag_app.py         # Main Streamlit app
├── pyproject.toml          # Poetry configuration
├── README.md               # Project documentation
└── requirements.txt        # (Optional) Exported dependencies

🧑‍💻 Example Session

User: “When was the term ‘Artificial Intelligence’ first coined?”
Assistant: “The term ‘Artificial Intelligence’ was first coined in 1956 at the Dartmouth Conference by John McCarthy.”

✅ Notes

This is a prototype, not production code.

No database or persistent storage — embeddings live in memory.

Designed to demonstrate your understanding of the RAG architecture rather than UI polish.

📚 References

OpenAI Embeddings API

Streamlit Documentation

Wikipedia API Reference

Vercel RAG SDK (inspiration)