# RAG Pipeline — Windmill Digital

A minimal Retrieval-Augmented Generation (RAG) application that answers questions about [Windmill Digital](https://windmill.digital/) using their public website as the knowledge base.

## Stack

- **Scraping:** Jina Reader API (handles JS-rendered pages, no browser needed)
- **Chunking:** LangChain `RecursiveCharacterTextSplitter`
- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` (local, free)
- **Vector Store:** ChromaDB (local)
- **LLM:** Groq API — `llama-3.1-8b-instant` (free tier)
- **UI:** Streamlit

## Prerequisites

- A free [Groq API key](https://console.groq.com)
- **Docker** (recommended) or Python 3.9+

---

## Option A — Run with Docker (recommended)

```bash
git clone https://github.com/prathamo28/Windmill_RAG_Test.git
cd Windmill_RAG_Test
cp .env.example .env
# Add your Groq API key to .env
docker build -t rag-windmill .
docker run -p 8501:8501 --env-file .env rag-windmill
```

Opens at [http://localhost:8501](http://localhost:8501).

The container automatically scrapes and ingests content on first run.

---

## Option B — Run locally

### 1. Clone and install

```bash
git clone https://github.com/prathamo28/Windmill_RAG_Test.git
cd Windmill_RAG_Test
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Add your Groq API key to .env
```

### 3. Ingest content (run once)

```bash
python ingest.py
```

Takes ~1-2 minutes. Creates a `./chroma_db/` directory.

### 4. Run the app

```bash
streamlit run app.py
```

Opens at [http://localhost:8501](http://localhost:8501).

---

## Changing the knowledge base

To use a different content source:
1. Edit the `URLS` list in `scraper.py`
2. Delete the `./chroma_db/` folder
3. Re-run `python ingest.py` (or restart the Docker container)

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
