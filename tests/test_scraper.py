from unittest.mock import patch
from langchain.schema import Document


def test_get_documents_returns_documents():
    mock_doc = Document(
        page_content="Windmill is a digital design studio.",
        metadata={"source": "https://windmill.digital/"}
    )
    with patch("scraper.asyncio.run", return_value=[mock_doc]):
        from scraper import get_documents
        docs = get_documents()
        assert isinstance(docs, list)
        assert len(docs) == 1
        assert isinstance(docs[0], Document)
        assert docs[0].metadata["source"] == "https://windmill.digital/"
        assert len(docs[0].page_content) > 0
