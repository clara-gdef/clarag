import re

import requests
from bs4 import BeautifulSoup
from typing import List

HEADERS = {
        "User-Agent": "Mozilla/5.0 (compatible; ClaraBot/0.1; +https://github.com/clarag)"
    }


def clean_wikipedia_html(url: str) -> str:
    """Scrape and clean main text from a Wikipedia page."""

    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.find(id="mw-content-text")
    if not content:
        raise Exception("Could not find main content.")
    paragraphs = content.find_all(["p", "h2", "h3"])
    text = "\n".join(p.get_text() for p in paragraphs)
    return text.strip()


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 100) -> List[str]:
    """Divides a text into smaller chunks."""
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks


if __name__ == "__main__":
    # for the purpose of this tech test, I replace unit tests with small snippets to empirically test my code.
    # I find this method easier than notebooks when no big visualization is required
    import ipdb
    with ipdb.launch_ipdb_on_exception():
        url = "https://en.wikipedia.org/wiki/Artificial_intelligence"
        clean_wikipedia_html(url)