"""
app.py — Web Research Agent · Streamlit UI
A production-grade AI research tool powered by GPT-OSS 120B + Groq.
"""

import streamlit as st
from agent import run_agent
import time

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Web Research Agent",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Custom CSS — clean professional light theme ───────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

/* ── Variables ── */
:root {
    --bg:         #f5f5f0;
    --white:      #ffffff;
    --border:     #e0dfd8;
    --border-dark:#c8c7c0;
    --accent:     #1a6ef5;
    --accent-dk:  #1458c8;
    --green:      #1a8a4a;
    --green-bg:   #f0faf4;
    --text:       #1a1a1a;
    --text-2:     #4a4a4a;
    --muted:      #888880;
    --mono:       'IBM Plex Mono', monospace;
    --sans:       'IBM Plex Sans', sans-serif;
}

/* ── Global reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: var(--sans) !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
[data-testid="stSidebar"] { display: none; }
.block-container {
    padding-top: 0 !important;
    padding-bottom: 3rem !important;
    max-width: 860px !important;
}

/* ── Top nav bar ── */
.topbar {
    background: var(--white);
    border-bottom: 1px solid var(--border);
    padding: 0.75rem 0;
    margin-bottom: 2.5rem;
}
.topbar-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    max-width: 860px;
    margin: 0 auto;
    padding: 0 1rem;
}
.brand {
    font-family: var(--mono);
    font-size: 0.88rem;
    font-weight: 600;
    color: var(--text);
}
.brand span { color: var(--accent); }
.nav-links { display: flex; gap: 1.5rem; }
.nav-links a {
    font-size: 0.8rem;
    color: var(--muted);
    text-decoration: none;
    font-weight: 400;
}
.nav-links a:hover { color: var(--text); }
.status-dot {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-family: var(--mono);
    font-size: 0.7rem;
    color: var(--green);
}
.dot-live {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: var(--green);
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.35; }
}

/* ── Hero ── */
.hero {
    padding: 1.5rem 0 2rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2rem;
}
.hero-tag {
    display: inline-block;
    background: #eef3ff;
    border: 1px solid #c5d5fb;
    color: var(--accent);
    font-family: var(--mono);
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 0.25rem 0.7rem;
    border-radius: 3px;
    margin-bottom: 1rem;
}
.hero h1 {
    font-family: var(--sans) !important;
    font-size: 2.4rem !important;
    font-weight: 600 !important;
    color: var(--text) !important;
    line-height: 1.2 !important;
    margin: 0 0 0.5rem !important;
    letter-spacing: -0.03em;
}
.hero p {
    color: var(--text-2);
    font-size: 1rem;
    font-weight: 300;
    margin: 0;
    line-height: 1.6;
}

/* ── Input card ── */
.input-card {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.6rem;
    margin-bottom: 1rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}
.input-label {
    font-family: var(--mono);
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 0.6rem;
}

/* ── Streamlit input overrides ── */
.stTextInput > div > div {
    background: var(--bg) !important;
    border: 1.5px solid var(--border-dark) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: var(--sans) !important;
    font-size: 0.95rem !important;
}
.stTextInput > div > div:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(26,110,245,0.1) !important;
    background: var(--white) !important;
}
.stTextInput input { color: var(--text) !important; }
.stTextInput label { display: none !important; }

/* ── Button ── */
.stButton > button {
    background: var(--accent) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 6px !important;
    font-family: var(--sans) !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.5rem !important;
    width: 100%;
    transition: background 0.15s !important;
}
.stButton > button:hover {
    background: var(--accent-dk) !important;
    box-shadow: 0 4px 12px rgba(26,110,245,0.22) !important;
}

/* ── Example pills ── */
.examples-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin-top: 1rem;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
}
.example-label {
    font-family: var(--mono);
    font-size: 0.62rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    width: 100%;
    margin-bottom: 0.2rem;
}
.pill {
    background: var(--bg);
    border: 1px solid var(--border-dark);
    color: var(--text-2);
    font-family: var(--sans);
    font-size: 0.75rem;
    padding: 0.28rem 0.75rem;
    border-radius: 100px;
    white-space: nowrap;
}

/* ── Agent log — dark terminal ── */
.agent-log {
    background: #1c1c1c;
    border: 1px solid #2e2e2e;
    border-radius: 8px;
    padding: 1.2rem 1.4rem;
    margin: 1.2rem 0;
    font-family: var(--mono);
    font-size: 0.78rem;
    line-height: 2;
}
.log-header {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding-bottom: 0.6rem;
    margin-bottom: 0.4rem;
    border-bottom: 1px solid #2a2a2a;
}
.log-dots { display: flex; gap: 5px; }
.ld { width: 10px; height: 10px; border-radius: 50%; }
.ld-r { background: #ff5f57; }
.ld-y { background: #febc2e; }
.ld-g { background: #28c840; }
.log-title { font-size: 0.68rem; color: #555; margin-left: 4px; }

/* Line colours — readable, not garish */
.ll-plan   { color: #8ab4f8; }
.ll-search { color: #7ecfff; }
.ll-read   { color: #aaaaaa; }
.ll-ok     { color: #6dbf87; }
.ll-warn   { color: #f4a45a; }
.ll-write  { color: #6dbf87; }
.ll-cursor { color: #444; margin-top: 0.3rem; }

/* ── Stats bar ── */
.stats-bar {
    display: flex;
    gap: 0.6rem;
    flex-wrap: wrap;
    margin: 1rem 0;
}
.stat-chip {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 0.35rem 0.85rem;
    font-family: var(--mono);
    font-size: 0.72rem;
    color: var(--text-2);
}
.stat-chip strong { color: var(--text); }

/* ── Report card ── */
.report-card {
    background: var(--white);
    border: 1px solid var(--border);
    border-top: 3px solid var(--accent);
    border-radius: 8px;
    padding: 1.8rem 2.2rem;
    margin-top: 0.5rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}
.report-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    padding-bottom: 1rem;
    margin-bottom: 1rem;
    border-bottom: 1px solid var(--border);
}
.report-badge {
    background: var(--green-bg);
    border: 1px solid #b8e5cc;
    color: var(--green);
    font-family: var(--mono);
    font-size: 0.65rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    padding: 0.2rem 0.6rem;
    border-radius: 3px;
}
.report-title-text {
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--text);
}

/* ── Download button ── */
.stDownloadButton > button {
    background: var(--white) !important;
    color: var(--text) !important;
    border: 1.5px solid var(--border-dark) !important;
    border-radius: 6px !important;
    font-family: var(--sans) !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    margin-top: 1rem;
}
.stDownloadButton > button:hover {
    border-color: var(--accent) !important;
    color: var(--accent) !important;
    background: #f0f5ff !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background: var(--white) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
}
[data-testid="stExpander"] summary {
    font-family: var(--sans) !important;
    font-size: 0.85rem !important;
    color: var(--text-2) !important;
    padding: 0.8rem 1rem !important;
}
[data-testid="stExpanderDetails"] {
    font-size: 0.88rem !important;
    color: var(--text-2) !important;
    line-height: 1.7 !important;
    padding: 0 1rem 1rem !important;
}

/* ── Warning ── */
.stAlert {
    border-radius: 6px !important;
    font-family: var(--sans) !important;
    font-size: 0.85rem !important;
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 2rem 0 1rem;
    border-top: 1px solid var(--border);
    margin-top: 3rem;
    font-family: var(--mono);
    font-size: 0.68rem;
    color: var(--muted);
    letter-spacing: 0.05em;
}
.footer a { color: var(--accent); text-decoration: none; }
.footer a:hover { text-decoration: underline; }
</style>
""", unsafe_allow_html=True)

# ── Top nav ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="topbar">
    <div class="topbar-inner">
        <div class="brand">Research<span>Agent</span></div>
        <div class="nav-links">
            <a href="https://rahim-adnan.github.io" target="_blank">Portfolio</a>
            <a href="https://github.com/rahim-adnan" target="_blank">GitHub</a>
        </div>
        <div class="status-dot">
            <div class="dot-live"></div>
            GPT-OSS 120B · Online
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-tag">⚡ Groq + DuckDuckGo · 100% Free</div>
    <h1>Web Research Agent</h1>
    <p>Ask any question. The agent plans searches, reads web pages,
    reflects on coverage, and delivers a structured report.</p>
</div>
""", unsafe_allow_html=True)

# ── Input card ────────────────────────────────────────────────────────────────
EXAMPLES = [
    "Best AI startups hiring in Europe 2026",
    "Latest breakthroughs in LLM research",
    "How does RAG compare to fine-tuning?",
    "Python vs Rust for AI systems",
    "What is Model Context Protocol?",
]

st.markdown('<div class="input-card">', unsafe_allow_html=True)
st.markdown('<div class="input-label">Research Question</div>', unsafe_allow_html=True)

col_input, col_btn = st.columns([5, 1])
with col_input:
    question = st.text_input(
        label="question",
        placeholder="e.g. What are the latest AI agent frameworks in 2026?",
        key="question_input",
        label_visibility="collapsed"
    )
with col_btn:
    run_button = st.button("Run →", type="primary")

pills_html = '<div class="examples-row"><div class="example-label">Try an example</div>'
for ex in EXAMPLES:
    pills_html += f'<span class="pill">{ex}</span>'
pills_html += '</div>'
st.markdown(pills_html, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Agent execution ───────────────────────────────────────────────────────────
if run_button and question.strip():

    start_time = time.time()
    steps = []
    log_placeholder = st.empty()

    def get_cls(msg):
        if "Planning" in msg or "Queries" in msg:  return "ll-plan"
        if "Search" in msg and "/" in msg:         return "ll-search"
        if "Reading" in msg:                        return "ll-read"
        if "⚠️" in msg:                             return "ll-warn"
        if "Generating" in msg or "Done" in msg:   return "ll-write"
        if "sufficient" in msg.lower() or "✅" in msg: return "ll-ok"
        return "ll-read"

    def render_log(steps_list, done=False):
        lines = "".join(
            f'<div class="{get_cls(s)}">{s.replace("**","")}</div>'
            for s in steps_list
        )
        title  = "agent.py — completed" if done else "agent.py — running..."
        cursor = "" if done else '<div class="ll-cursor">▌</div>'
        log_placeholder.markdown(f"""
        <div class="agent-log">
            <div class="log-header">
                <div class="log-dots">
                    <div class="ld ld-r"></div>
                    <div class="ld ld-y"></div>
                    <div class="ld ld-g"></div>
                </div>
                <span class="log-title">{title}</span>
            </div>
            {lines}{cursor}
        </div>
        """, unsafe_allow_html=True)

    def update_status(msg: str):
        steps.append(msg)
        render_log(steps)

    with st.spinner("Agent working..."):
        report = run_agent(question, status_callback=update_status)

    elapsed   = round(time.time() - start_time, 1)
    n_searches = len([s for s in steps if "Search" in s and "/" in s])
    n_pages    = len([s for s in steps if "Reading" in s])

    render_log(steps, done=True)

    # Stats
    st.markdown(f"""
    <div class="stats-bar">
        <div class="stat-chip">⏱ <strong>{elapsed}s</strong></div>
        <div class="stat-chip">🔍 Searches: <strong>{n_searches}</strong></div>
        <div class="stat-chip">📄 Pages read: <strong>{n_pages}</strong></div>
        <div class="stat-chip">🤖 <strong>GPT-OSS 120B</strong></div>
    </div>
    """, unsafe_allow_html=True)

    # Report
    st.markdown("""
    <div class="report-card">
        <div class="report-header">
            <span class="report-badge">✓ Complete</span>
            <span class="report-title-text">Research Report</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(report)

    st.download_button(
        label="⬇  Download Report (.md)",
        data=report,
        file_name="research_report.md",
        mime="text/markdown"
    )

elif run_button and not question.strip():
    st.warning("Please enter a research question first.")

# ── How it works ──────────────────────────────────────────────────────────────
with st.expander("⚙️  How it works"):
    st.markdown("""
The agent runs in **4 autonomous stages:**

1. **Plan** — GPT-OSS 120B reads your question and picks the best 2–3 search queries
2. **Search & Scrape** — DuckDuckGo fetches results; BeautifulSoup extracts clean text
3. **Reflect** — Agent self-evaluates and runs an extra search if coverage is thin
4. **Report** — LLM synthesises all sources into a structured markdown report

**Stack:** Python · Groq API · GPT-OSS 120B · DuckDuckGo · BeautifulSoup · Streamlit

**Fully free** — no paid APIs or credit cards required.
    """)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built by <a href="https://rahim-adnan.github.io" target="_blank">Adnan Rahim</a> &nbsp;·&nbsp;
    <a href="https://github.com/rahim-adnan/web-research-agent" target="_blank">GitHub</a> &nbsp;·&nbsp;
    Powered by Groq + GPT-OSS 120B
</div>
""", unsafe_allow_html=True)