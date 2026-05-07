"""
tools.py — Search and scraping utilities for the Web Research Agent.
Handles DuckDuckGo search and clean webpage text extraction.
"""

import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
from typing import List, Dict
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
}

# Tags that add noise — remove before extracting text
NOISE_TAGS = [
    "script", "style", "nav", "footer", "header",
    "aside", "form", "noscript", "iframe", "ads",
    "cookie", "popup", "banner"
]


def search_web(query: str, max_results: int = 4) -> List[Dict]:
    """
    Search DuckDuckGo and return a list of result dicts.

    Each dict contains:
        - title   (str): page title
        - url     (str): page URL
        - snippet (str): short excerpt from the page
    """
    results = []

    # Try up to 3 times — DDG sometimes rate-limits on first attempt
    for attempt in range(3):
        try:
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=max_results):
                    results.append({
                        "title":   r.get("title", ""),
                        "url":     r.get("href", ""),
                        "snippet": r.get("body", "")
                    })
            if results:
                break  # Success — stop retrying
        except Exception as e:
            logger.warning(f"Search attempt {attempt+1} failed for '{query}': {e}")
            import time
            time.sleep(2)  # Wait before retrying

    return results


def scrape_page(url: str, max_chars: int = 4000) -> str:
    """
    Fetch a webpage, strip boilerplate, and return clean plain text.

    Args:
        url:       The URL to fetch.
        max_chars: Maximum characters to return (avoids token overflow).

    Returns:
        Clean extracted text, or an error string if scraping fails.
    """
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")

        # Remove noisy tags
        for tag in soup(NOISE_TAGS):
            tag.decompose()

        # Prefer <article> or <main> if present — usually the real content
        content_tag = soup.find("article") or soup.find("main") or soup.body
        if content_tag is None:
            return "No readable content found on this page."

        text = content_tag.get_text(separator=" ", strip=True)

        # Collapse whitespace
        import re
        text = re.sub(r"\s{2,}", " ", text)

        return text[:max_chars]

    except requests.exceptions.Timeout:
        return "Page timed out."
    except requests.exceptions.HTTPError as e:
        return f"HTTP error: {e}"
    except Exception as e:
        logger.warning(f"Scrape failed for {url}: {e}")
        return f"Could not read page: {str(e)}"
