# Poetry Summarizer

A simple command-line application that uses a large language model (GPT-4o-mini) to generate a detailed literary analysis and summary of user-submitted poems.  
The project demonstrates the use of **LangChain**, **Pydantic**, and **prompt engineering** to produce structured, high-quality outputs from an LLM.

---

## Features

- Accepts a poem as user input via the terminal
- Uses a structured LangChain pipeline (LCEL)
- Generates an in-depth literary explanation (themes, tone, symbolism)
- Validates input and output using Pydantic models
- Clean, modular, and well-documented codebase

---

## Project Structure

```poetry_summarizer/
│
├── main.py # CLI entry point
├── chain.py # LangChain prompt + LLM pipeline
├── llm.py # LLM configuration (GPT-4o-mini)
├── models.py # Pydantic data models
├── .env # Environment variables (not committed)
├── requirements.txt
└── README.md```


```
---

## Requirements

- Python 3.10+
- OpenAI API key

---

## Installation

1. Clone the repository:

```git clone <your-repo-url>
cd poetry_summarizer
pip install -r requirements.txt
python main.py
