#!/bin/sh
if [ ! -d "./chroma_db" ]; then
    echo "Running ingestion pipeline..."
    python ingest.py
fi
exec streamlit run app.py --server.port=8501 --server.address=0.0.0.0
