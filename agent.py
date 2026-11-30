"""
agent.py: the brain of the Web Research Agent.

Flow:
  1. Plan    -> LLM decides what search queries to run
  2. Search  -> DuckDuckGo search for each query
  3. Scrape  -> Read each result page
  4. Reflect -> LLM decides if more searches are needed
  5. Report  -> LLM synthesises everything into a structured markdown report
"""

import os
from groq import Groq
from tools import search_web, scrape_page
from dotenv import load_dotenv
from typing import Callable, Optional

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL  = "openai/gpt-oss-120b"

# Groq free tier allows 8,000 tokens per minute for this model.
# Roughly 4 characters = 1 token, so we cap how much text we send.
MAX_PAGE_CHARS    = 1200   # text kept from each page
MAX_CONTEXT_CHARS = 8000   # total text sent to the report step

# ── Prompts ──────────────────────────────────────────────────────────────────

PLANNER_SYSTEM = """You are a senior research agent. Your job is to plan web searches.

Given a research question, output ONLY 2-3 short, specific search queries (one per line).
Each query should target a different angle of the question.
No explanations. No numbering. No extra text. Just the queries."""

REFLECTION_SYSTEM = """You are a research quality evaluator.

Given a research question and the information collected so far, decide:
- Is there enough information to write a comprehensive, accurate report?
- Are there obvious gaps that a quick extra search would fill?

Reply with ONLY one of:
  SUFFICIENT
  NEED_MORE: <one additional search query>

Nothing else."""

REPORT_SYSTEM = """You are an expert research analyst and technical writer.

Using the provided sources, write a comprehensive, well-structured research report in markdown.

Format:
## Summary
(2-3 sentence executive summary)

## Key Findings
(bullet points of the most important facts)

## Detailed Analysis
(thorough discussion, organised with subheadings if needed)

## Sources
(list the URLs you drew from)

Rules:
- Be factual and grounded in the sources provided
- Use clear, professional language
- Highlight surprising or important details
- If sources conflict, mention it
- Do NOT make up information"""

# ── Agent ─────────────────────────────────────────────────────────────────────

def run_agent(
    question: str,
    status_callback: Optional[Callable[[str], None]] = None
) -> str:
    """
    Run the full research agent loop.

    Args:
        question:        The user's research question.
        status_callback: Called with each status message for live UI updates.

    Returns:
        A markdown-formatted research report as a string.
    """

    def log(msg: str):
        if status_callback:
            status_callback(msg)

    collected_context = ""
    sources_used      = []

    # ── Stage 1: Plan ────────────────────────────────────────────────────────
    log("🧠 **Planning** — deciding what to search...")

    plan_resp = client.chat.completions.create(
        model=MODEL,
        temperature=0.3,
        messages=[
            {"role": "system", "content": PLANNER_SYSTEM},
            {"role": "user",   "content": question}
        ]
    )

    raw_queries = plan_resp.choices[0].message.content.strip().split("\n")
    queries     = [q.strip() for q in raw_queries if q.strip()][:3]

    log(f"📋 **Queries planned:** {len(queries)}")

    # ── Stage 2: Search & Scrape ─────────────────────────────────────────────
    for i, query in enumerate(queries, 1):
        log(f"🔍 **Search {i}/{len(queries)}:** `{query}`")
        results = search_web(query, max_results=3)

        if not results:
            log(f"⚠️ No results found for this query, skipping.")
            continue

        for r in results:
            log(f"📄 Reading: {r['url']}")
            page_text = scrape_page(r["url"])

            # Fallback to snippet if scraping failed
            if not page_text or "Could not" in page_text or "timed out" in page_text:
                page_text = r.get("snippet", "")

            if page_text:
                collected_context += (
                    f"\n\n--- Source: {r['url']} ---\n"
                    f"Title: {r['title']}\n"
                    f"{page_text[:MAX_PAGE_CHARS]}"
                )
                sources_used.append(r["url"])

    # ── Stage 3: Reflect — do we need more? ──────────────────────────────────
    log("🤔 **Reflecting** — evaluating coverage...")

    reflect_resp = client.chat.completions.create(
        model=MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": REFLECTION_SYSTEM},
            {
                "role": "user",
                "content": (
                    f"Research question: {question}\n\n"
                    f"Information collected so far:\n{collected_context[:3000]}"
                )
            }
        ]
    )

    reflection = reflect_resp.choices[0].message.content.strip()

    if reflection.startswith("NEED_MORE:"):
        extra_query = reflection.replace("NEED_MORE:", "").strip()
        log(f"🔍 **Extra search:** `{extra_query}`")

        extra_results = search_web(extra_query, max_results=3)
        for r in extra_results:
            log(f"📄 Reading: {r['url']}")
            page_text = scrape_page(r["url"])
            if not page_text or "Could not" in page_text or "timed out" in page_text:
                page_text = r.get("snippet", "")
            if page_text:
                collected_context += (
                    f"\n\n--- Source: {r['url']} ---\n"
                    f"Title: {r['title']}\n"
                    f"{page_text[:MAX_PAGE_CHARS]}"
                )
                sources_used.append(r["url"])
    else:
        log("✅ **Coverage is sufficient** — writing report...")

    # ── Stage 4: Generate Report ──────────────────────────────────────────────
    log("✍️ **Generating** your research report...")

    report_resp = client.chat.completions.create(
        model=MODEL,
        temperature=0.4,
        max_tokens=2500,
        messages=[
            {"role": "system", "content": REPORT_SYSTEM},
            {
                "role": "user",
                "content": (
                    f"Research question: {question}\n\n"
                    f"Sources collected:\n{collected_context[:MAX_CONTEXT_CHARS]}"
                )
            }
        ]
    )

    return report_resp.choices[0].message.content