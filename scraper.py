import requests
from typing import List, Optional
from langchain.schema import Document

URLS = [
    "https://windmill.digital/",
    "https://windmill.digital/about/",
    "https://windmill.digital/services/",
    "https://windmill.digital/industries/",
    "https://windmill.digital/product-design-sprint/",
    "https://windmill.digital/experiences/",
]

JINA_PREFIX = "https://r.jina.ai/"


def _scrape_page(url: str) -> Optional[Document]:
    try:
        response = requests.get(JINA_PREFIX + url, timeout=30)
        response.raise_for_status()
        text = response.text.strip()
        if not text:
            return None
        return Document(page_content=text, metadata={"source": url})
    except Exception as e:
        print(f"Failed to scrape {url}: {e}")
        return None


def get_documents() -> List[Document]:
    docs = []
    for url in URLS:
        doc = _scrape_page(url)
        if doc:
            docs.append(doc)
            print(f"Scraped: {url} ({len(doc.page_content)} chars)")
    return docs
