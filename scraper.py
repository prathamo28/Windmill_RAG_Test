import asyncio
from typing import Optional, List
from playwright.async_api import async_playwright
from langchain.schema import Document

URLS = [
    "https://windmill.digital/",
    "https://windmill.digital/about/",
    "https://windmill.digital/services/",
    "https://windmill.digital/industries/",
    "https://windmill.digital/product-design-sprint/",
    "https://windmill.digital/experiences/",
]


async def _scrape_page(page, url: str) -> Optional[Document]:
    try:
        await page.goto(url, wait_until="networkidle", timeout=30000)
        content = await page.evaluate("""() => {
            document.querySelectorAll('nav, footer, script, style, header').forEach(el => el.remove());
            return document.body.innerText;
        }""")
        text = content.strip()
        if not text:
            return None
        return Document(page_content=text, metadata={"source": url})
    except Exception as e:
        print(f"Failed to scrape {url}: {e}")
        return None


async def _scrape_all() -> List[Document]:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        docs = []
        for url in URLS:
            doc = await _scrape_page(page, url)
            if doc:
                docs.append(doc)
                print(f"Scraped: {url} ({len(doc.page_content)} chars)")
        await browser.close()
        return docs


def get_documents() -> List[Document]:
    return asyncio.run(_scrape_all())
