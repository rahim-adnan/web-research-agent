# Web Research Agent

An autonomous AI agent that plans its own web searches, reads the pages it finds, checks for gaps in what it has covered, and writes a structured research report. Powered by GPT-OSS 120B on Groq.

Live demo: [web-research-agent.streamlit.app](https://web-research-agent-dc6c7ynzqbuydofskjww7j.streamlit.app)

---

## What it does

Unlike a simple chatbot that answers in one step, this is a multi-step agent that decides its own next actions:

```
Your question
     ↓
Plan     → the LLM writes 2 to 3 search queries, each covering a different angle
     ↓
Search   → DuckDuckGo fetches real web results for each query
     ↓
Scrape   → BeautifulSoup extracts clean text from each page
     ↓
Reflect  → the LLM checks: is this enough, or is something missing?
     ↓         if something is missing, it runs one extra search
Report   → the LLM writes a structured markdown report with sources
```

---

## Features

- **Autonomous planning**: the agent chooses its own search queries
- **Reflection step**: it evaluates its own coverage and searches again if it finds a gap
- **Live progress**: watch each step happen in real time in the UI
- **Grounded reports**: summary, key findings, detailed analysis, and the source URLs used
- **Fallback handling**: if a page can't be scraped, the search snippet is used instead
- **Token budget control**: page text and total context are capped to stay within the LLM's rate limits
- **Downloadable reports**: export any report as a `.md` file
- **Free to run**: Groq free tier, and DuckDuckGo needs no API key

---

## Tech stack

| Component | Tool |
|---|---|
| LLM | GPT-OSS 120B via Groq API (`openai/gpt-oss-120b`) |
| Web search | DuckDuckGo (no key needed) |
| Web scraping | BeautifulSoup + lxml |
| Frontend | Streamlit |
| Hosting | Streamlit Cloud |
| Language | Python 3.11 |

Dependency versions are pinned in `requirements.txt`, so local and cloud runs use exactly the same libraries.

---

## Project structure

```
web-research-agent/
├── app.py              # Streamlit UI
├── agent.py            # Agent loop: plan → search → reflect → report
├── tools.py            # DuckDuckGo search and BeautifulSoup scraper
├── requirements.txt    # Pinned dependency versions
├── .env.example
├── .gitignore
└── README.md
```

---

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/rahim-adnan/web-research-agent.git
cd web-research-agent
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux

python -m pip install -r requirements.txt
```

### 3. Set up your API key

```bash
cp .env.example .env
```

Edit `.env` and add your Groq API key (free at [console.groq.com](https://console.groq.com)):

```
GROQ_API_KEY=your_key_here
```

### 4. Run

```bash
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Example questions

- "What are the best AI startups hiring in Europe?"
- "Summarise the latest research on LLM hallucination"
- "Compare Python vs Rust for AI systems"
- "How does RAG compare to fine-tuning LLMs?"

---

## Deploy for free

### Streamlit Cloud

1. Push the repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository, and choose Python 3.11 under Advanced settings
4. Add `GROQ_API_KEY` in the app's Secrets settings
5. Deploy

### Render

1. Push the repository to GitHub
2. Create a new **Web Service** on [render.com](https://render.com)
3. Build command: `pip install -r requirements.txt`
4. Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
5. Add `GROQ_API_KEY` as an environment variable

---

## Author

**Adnan Rahim**, MSc AI & Data Science student at Heinrich Heine University Düsseldorf

- [Portfolio](https://rahim-adnan.github.io)
- [LinkedIn](https://linkedin.com/in/adnan-rahim-565b90319)
- [GitHub](https://github.com/rahim-adnan)

---

## License

MIT