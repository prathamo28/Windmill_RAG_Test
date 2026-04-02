from unittest.mock import patch, MagicMock
from langchain.schema import Document


def test_get_documents_returns_documents():
    mock_response = MagicMock()
    mock_response.text = "Windmill is a digital design studio."
    mock_response.raise_for_status = MagicMock()

    with patch("scraper.requests.get", return_value=mock_response):
        from scraper import get_documents
        docs = get_documents()
        assert isinstance(docs, list)
        assert len(docs) == len(__import__("scraper").URLS)
        assert all(isinstance(d, Document) for d in docs)
        assert all(len(d.page_content) > 0 for d in docs)
        assert docs[0].metadata["source"] == "https://windmill.digital/"
