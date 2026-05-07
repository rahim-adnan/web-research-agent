# 🔍 Web Research Agent

> An autonomous AI agent that searches the web, reads pages, reflects on coverage, and delivers structured research reports — all powered by **LLaMA 3.3 70B** via **Groq** (free tier).

![Python](https://img.shields.io/badge/Python-3.10+-3776ab?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-ff4b4b?style=flat-square&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-f55036?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🧠 What It Does

Unlike a simple chatbot, this is a **multi-step autonomous agent**:

```
Your Question
     ↓
🧠 Plan     → LLM decides 2-3 optimal search queries
     ↓
🔍 Search   → DuckDuckGo fetches real web results
     ↓
📄 Scrape   → BeautifulSoup extracts clean page content
     ↓
🤔 Reflect  → Agent evaluates: "Is this enough? Need more?"
     ↓
✍️ Report   → LLM synthesises into a structured markdown report
```

---

## ✨ Features

- **Fully autonomous** — plans its own searches, reads pages, decides if more info is needed
- **Live terminal UI** — watch the agent think in real time
- **Reflection loop** — agent self-evaluates and runs extra searches if gaps are found
- **Downloadable reports** — export any report as a `.md` file
- **100% free** — Groq free tier + DuckDuckGo (no API key needed for search)
- **Production-quality UI** — dark terminal aesthetic, responsive design

---

## 🛠 Tech Stack

| Component        | Tool                        |
|------------------|-----------------------------|
| LLM              | LLaMA 3.3 70B via Groq API  |
| Web Search       | DuckDuckGo (no key needed)  |
| Web Scraping     | BeautifulSoup + lxml        |
| Frontend         | Streamlit                   |
| Hosting          | Render / Streamlit Cloud    |
| Language         | Python 3.10+                |

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/rahim-adnan/web-research-agent.git
cd web-research-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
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
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## 💡 Example Queries

- *"What are the best AI startups hiring in Europe in 2026?"*
- *"Summarise the latest research on LLM hallucination"*
- *"Compare Python vs Rust for AI systems"*
- *"What happened with OpenAI this week?"*
- *"How does RAG compare to fine-tuning LLMs?"*

---

## 📁 Project Structure

```
web-research-agent/
├── app.py              # Streamlit UI
├── agent.py            # Agentic loop (plan → search → reflect → report)
├── tools.py            # DuckDuckGo search + BeautifulSoup scraper
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🌐 Deploy (Free)

### Streamlit Cloud
1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo
4. Add `GROQ_API_KEY` in Secrets settings
5. Deploy ✅

### Render
1. Push to GitHub
2. Create a new **Web Service** on [render.com](https://render.com)
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
5. Add `GROQ_API_KEY` as environment variable
6. Deploy ✅

---

## 👤 Author

**Adnan Rahim** — AI Engineer & CS Graduate, ELTE Budapest

- 🌐 [Portfolio](https://rahim-adnan.github.io)
- 💼 [LinkedIn](https://linkedin.com/in/adnan-rahim-565b90319)
- 🐙 [GitHub](https://github.com/rahim-adnan)

---

## 📄 License

MIT — free to use, modify, and distribute.
