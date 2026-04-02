from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter


def test_chunking_splits_long_document():
    long_text = "Windmill Digital is a design studio. " * 50  # ~1800 chars
    docs = [Document(page_content=long_text, metadata={"source": "https://windmill.digital/"})]

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    assert len(chunks) > 1
    for chunk in chunks:
        assert len(chunk.page_content) <= 550  # chunk_size + small tolerance
        assert chunk.metadata["source"] == "https://windmill.digital/"


def test_chunking_preserves_short_document():
    short_text = "Windmill Digital builds great products."
    docs = [Document(page_content=short_text, metadata={"source": "https://windmill.digital/about/"})]

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    assert len(chunks) == 1
    assert chunks[0].page_content == short_text
    assert chunks[0].metadata["source"] == "https://windmill.digital/about/"
