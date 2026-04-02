# RAG Pipeline — Windmill Digital

A minimal Retrieval-Augmented Generation (RAG) application that answers questions about [Windmill Digital](https://windmill.digital/) using their public website as the knowledge base.

## Stack

- **Scraping:** Playwright (handles JS-rendered pages)
- **Chunking:** LangChain `RecursiveCharacterTextSplitter`
- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` (local, free)
- **Vector Store:** ChromaDB (local)
- **LLM:** Groq API — `llama-3.1-8b-instant` (free tier)
- **UI:** Streamlit

## Prerequisites

- Python 3.9+
- A free [Groq API key](https://console.groq.com)

## Setup

### 1. Clone and install

```bash
git clone <repo-url>
cd rag-windmill
pip install -r requirements.txt
playwright install chromium
```

### 2. Configure environment

```bash
cp .env.example .env
```

Open `.env` and add your Groq API key:

```
GROQ_API_KEY=your_groq_api_key_here
```

### 3. Ingest content (run once)

Scrapes windmill.digital, generates embeddings, and stores them locally:

```bash
python ingest.py
```

Takes ~1-2 minutes. Creates a `./chroma_db/` directory.

### 4. Run the app

```bash
streamlit run app.py
```

Opens at [http://localhost:8501](http://localhost:8501).

## Changing the knowledge base

To use a different content source:
1. Edit the `URLS` list in `scraper.py`
2. Delete the `./chroma_db/` folder
3. Re-run `python ingest.py`

## Running tests

```bash
pytest tests/ -v
```

## Architecture

```
User Query
    │
    ▼
Embed query (all-MiniLM-L6-v2, local)
    │
    ▼
ChromaDB similarity search → top-4 chunks + source URLs
    │
    ▼
Custom prompt (context + question)
    │
    ▼
Groq LLM (llama-3.1-8b-instant, free)
    │
    ▼
Answer + Citations → Streamlit UI
```
