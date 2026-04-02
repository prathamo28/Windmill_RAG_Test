from unittest.mock import MagicMock
from langchain.schema import Document


def test_query_returns_answer_and_sources():
    mock_chain = MagicMock()
    mock_chain.invoke.return_value = {
        "result": "Windmill Digital offers product design and design sprints.",
        "source_documents": [
            Document(
                page_content="We offer product design.",
                metadata={"source": "https://windmill.digital/services/"}
            ),
            Document(
                page_content="Design sprints in 10 days.",
                metadata={"source": "https://windmill.digital/product-design-sprint/"}
            ),
        ],
    }

    from rag import query
    result = query(mock_chain, "What services does Windmill offer?")

    assert "answer" in result
    assert "sources" in result
    assert isinstance(result["answer"], str)
    assert len(result["answer"]) > 0
    assert isinstance(result["sources"], list)
    assert "https://windmill.digital/services/" in result["sources"]
    assert "https://windmill.digital/product-design-sprint/" in result["sources"]


def test_query_deduplicates_sources():
    mock_chain = MagicMock()
    mock_chain.invoke.return_value = {
        "result": "Windmill is a design studio.",
        "source_documents": [
            Document(
                page_content="Windmill builds products.",
                metadata={"source": "https://windmill.digital/about/"}
            ),
            Document(
                page_content="Windmill designs experiences.",
                metadata={"source": "https://windmill.digital/about/"}
            ),
        ],
    }

    from rag import query
    result = query(mock_chain, "Tell me about Windmill.")

    assert result["sources"].count("https://windmill.digital/about/") == 1
