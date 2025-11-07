# The ClaRAG Chatbot

## Overview

This project is a **Retrieval-Augmented Generation (RAG)** demo built in Python.  
It allows a user to **chat with an AI assistant** about a user-provided wikipedia page.

![A screenshot of the webapp](docs/illustration.jpg)

### Assumptions and Tech stack
To fit the 4-hour scope of the assignment, I used a tech stack I'm familiar with rather than researching the new and latest tools.
The whole project is in Python 3.13, I used [BeautifulSoup](https://beautiful-soup-4.readthedocs.io/en/latest/#) for the scraping, [NumPy](https://numpy.org/) for the math, and [Streamlit](https://streamlit.io/) for the webapp.

I also assumed that the end user is reasonably tech-savvy and well-intentioned :)

Finally, I assumed (but did not check) that all wikipedia pages contain a container with the id `mw-content-text`.
### Project Structure
```bash 
├── app.py                  # Main Streamlit app
├── data_processing.py      # Utility functions
├── pyproject.toml          # Poetry configuration
├── README.md               # Project documentation
```

## Installation

This repo uses [Poetry](https://python-poetry.org/) to manage code environments as well as dependencies. You will need to [install](https://python-poetry.org/docs/#installation) it to run the demo.
You'll also need a personal [OpenAI api key](https://platform.openai.com/api-keys) to run the webapp.

### Set your OpenAI API key

I recommend you export it in your environment:

```bash
export OPENAI_API_KEY="sk-..."
```

### Clone the repo

```bash
git clone https://github.com/clara-gdef/clarag.git
cd ClaRAG
```
### Install dependencies with Poetry

```bash
poetry install --without dev
```

You're all set and ready to run the demo!

## Run the app

To launch the Streamlit app:

```bash 
poetry run streamlit run app.py
```

Then open your browser at:
 http://localhost:8501


## Final words 

Possible improvements for the current project include:

- [x] Improve the chat UI, to something closer to chatGPT for instance
- [ ] Add unit tests for the functions in data_processing.py
- [ ] Create a small list of various wikipedia URLs to sample from, to have random URL placeholders in the text field and spark the user's interest
- [ ] Load the wikipedia page image next to the chat area
- [ ] Auto-scroll to the bottom of the chat area
- [ ] Print the “top retrieved chunks” under each answer



