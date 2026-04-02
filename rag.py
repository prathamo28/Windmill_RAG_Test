import os
from typing import List
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

CHROMA_PATH = "./chroma_db"

PROMPT_TEMPLATE = """You are a helpful assistant for Windmill Digital.
Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't have enough information about that."

Context:
{context}

Question: {question}

Provide a clear, concise answer and mention which page(s) the information came from."""


def load_chain():
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    retriever = db.as_retriever(search_kwargs={"k": 4})

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.1,
    )

    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"],
    )

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": prompt},
    )
    return chain


def query(chain, question: str) -> dict:
    result = chain.invoke({"query": question})
    sources = list({doc.metadata["source"] for doc in result["source_documents"]})
    return {
        "answer": result["result"],
        "sources": sources,
    }
