# ResearchMind

### Multi-Agent AI Research System

*Four specialized AI agents collaborate — searching, scraping, writing, and critiquing — to deliver a polished research report on any topic.*

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/langgraph)
[![Groq](https://img.shields.io/badge/Groq-LLM%20Inference-F55036?style=for-the-badge)](https://groq.com/)
[![Tavily](https://img.shields.io/badge/Tavily-Web%20Search-FF6B00?style=for-the-badge)](https://tavily.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web%20UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![uv](https://img.shields.io/badge/uv-Package%20Manager-DE5FE9?style=for-the-badge&logo=astral&logoColor=white)](https://docs.astral.sh/uv/)

[Features](#features) · [Architecture](#architecture) · [Quick Start](#quick-start) · [Usage](#usage) · [Tech Stack](#tech-stack) · [Project Structure](#project-structure)

<br />

<!-- Save your UI screenshot as assets/preview.png or drag-and-drop it directly into GitHub's README editor -->
<img src="<img width="1846" height="893" alt="Screenshot 2026-12-30 125732" src="https://github.com/user-attachments/assets/ff8cbf93-15de-4686-b805-f24645746a07" />
>
" alt="ResearchMind Streamlit Interface" width="100%" />

</div>

---

## Overview

Manual research takes hours of searching links, skimming long articles, synthesizing notes, and verifying coverage. **ResearchMind** automates the entire pipeline using a **4-stage multi-agent workflow** built with LangChain, LangGraph, and Groq—accessible through both an interactive **Streamlit** web app and a **Rich** terminal CLI.

## Features

- **Automated Web Search** — Discovers recent, relevant sources via the **Tavily** search API.
- **Deep Content Extraction** — Parses and extracts clean article text from target URLs using **BeautifulSoup**.
- **Structured Report Generation** — Synthesizes findings into a complete, multi-section research report.
- **Built-in Quality Critique** — Reviews the draft for relevance, clarity, completeness, and source quality.
- **Dual Interface** — Run via the dark-themed **Streamlit** dashboard (`app.py`) or directly from the **CLI** (`pipeline.py`).
- **Fast Setup & Inference** — Powered by **Groq** for low-latency LLM execution and **uv** for reproducible dependency management.

---

## Architecture

~~~mermaid
flowchart LR
    A["User Topic"] --> B["01 Search Agent<br/>Tavily Web Search"]
    B --> C["02 Reader Agent<br/>BeautifulSoup Scraper"]
    C --> D["03 Writer Agent<br/>Structured Report"]
    D --> E["04 Critic Agent<br/>Quality Evaluation"]
    E --> F["Final Report & Feedback"]
~~~

| Stage | Agent | Responsibility |
| :---: | :--- | :--- |
| **01** | **Search Agent** | Queries the web via Tavily to gather recent, relevant URLs and snippets. |
| **02** | **Reader Agent** | Selects relevant URLs and scrapes detailed page content with BeautifulSoup. |
| **03** | **Writer Agent** | Synthesizes search results and extracted content into a structured report. |
| **04** | **Critic Agent** | Audits the draft for clarity, completeness, relevance, and source support. |

---

## Quick Start

### 1. Get Your API Keys

Create free API keys from both providers before running the pipeline:

- **Groq API Key:** [console.groq.com/keys](https://console.groq.com/keys)
- **Tavily API Key:** [app.tavily.com](https://app.tavily.com/)

### 2. Clone the Repository

~~~bash
git clone https://github.com/2Prerna0/Multi_Agent_Research_System.git
cd Multi_Agent_Research_System
~~~

### 3. Install Dependencies with `uv`

If you don't have `uv` installed yet:

~~~bash
pip install uv
~~~

Sync the project dependencies (this automatically creates `.venv` and installs locked packages from `pyproject.toml` / `uv.lock`):

~~~bash
uv sync
~~~

### 4. Set Up Environment Variables

Create a `.env` file in the project root (or copy `.env.example`):

**Windows (PowerShell):**
~~~powershell
Copy-Item .env.example .env
~~~

**macOS / Linux:**
~~~bash
cp .env.example .env
~~~

Add your keys to `.env`:

~~~env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
~~~

> [!WARNING]
> Never commit your `.env` file or expose your real API keys on GitHub. Make sure `.env` remains listed in `.gitignore`.

<details>
<summary>Alternative Setup: Manual Virtual Environment / <code>requirements.txt</code></summary>

If you prefer creating and activating a virtual environment manually:

~~~bash
uv venv
~~~

Activate it:
- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
- **macOS / Linux:** `source .venv/bin/activate`

Then install from `requirements.txt`:

~~~bash
uv pip install -r requirements.txt
~~~

</details>

---

## Usage

### Option 1: Interactive Web App (Streamlit)

~~~bash
uv run streamlit run app.py
~~~

Open the local URL shown in your terminal (typically `http://localhost:8501`), enter a topic—such as `LLM agents 2025` or `CRISPR gene editing`—and click **Run Research Pipeline**.

### Option 2: Command-Line Pipeline (CLI)

~~~bash
uv run python pipeline.py
~~~

Enter your research topic when prompted. The terminal displays progress and prints the final structured report alongside Critic Agent feedback using **Rich**.

> [!TIP]
> If your `.venv` is already activated, you can run `streamlit run app.py` or `python pipeline.py` directly without the `uv run` prefix.

---

## Output & Evaluation

| Report Sections (`Writer Agent`) | Review Criteria (`Critic Agent`) |
| :--- | :--- |
| Executive Summary | Relevance to the research topic |
| Key Findings | Clarity and logical organization |
| Detailed Analysis | Completeness of information |
| Impact Analysis | Quality of supporting sources |
| Conclusion & References | Concrete areas for improvement |

---

## Tech Stack

| Technology | Role |
| :--- | :--- |
| **Python** | Core language |
| **LangChain** | LLM integration & agent abstractions |
| **LangGraph** | Multi-agent workflow orchestration |
| **Groq** | High-speed LLM inference |
| **Tavily** | Real-time web search API |
| **BeautifulSoup** | HTML parsing & webpage text extraction |
| **Streamlit** | Interactive web interface |
| **Rich** | Formatted terminal output |
| **uv** | Fast dependency & environment management |

---

## Project Structure

~~~text
Multi_Agent_Research_System/
├── agents.py          # Agent and chain definitions
├── pipeline.py        # CLI research pipeline execution
├── app.py             # Streamlit web application
├── .env               # Local API keys (git-ignored)
├── .env.example       # Environment variable template
├── .gitignore
├── pyproject.toml     # Project metadata & dependencies
├── uv.lock            # Locked dependency versions
├── requirements.txt   # Optional pip requirements
└── README.md
~~~

---

## Limitations & Roadmap

<details>
<summary>Known Limitations</summary>

- Search results may occasionally include noisy or lower-quality sources.
- Some target websites block automated scraping requests.
- LLM outputs may contain inaccuracies and Groq API rate limits can affect runs.
- Critic Agent feedback improves structure and coverage, but does not independently verify factual truth—always double-check critical claims against primary sources.

</details>

<details>
<summary>Planned Improvements</summary>

- More resilient URL extraction, scraping retries, and rate-limit / token optimization
- Source verification and automated citation validation
- Stronger factual evaluation in the Critic Agent and optional human-in-the-loop feedback
- Research history storage and one-click export to **PDF** and **Markdown**

</details>

---

## Contributing

Contributions, issues, and feature suggestions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## Author

**Prerna Prashar**  
B.Tech – Computer Science and Engineering (AI & ML) · Haldia Institute of Technology

[![GitHub](https://img.shields.io/badge/GitHub-2Prerna0-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/2Prerna0)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Prerna%20Prashar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/prerna-parashar-15859728a/)

## Acknowledgements

Built with the open-source communities behind **LangChain**, **LangGraph**, **Groq**, **Tavily**, **BeautifulSoup**, **Streamlit**, **Rich**, and **uv**.
