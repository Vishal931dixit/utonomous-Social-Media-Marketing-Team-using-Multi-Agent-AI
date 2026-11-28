# 🤖 Instagram Marketing Automation Pipeline

> **An AI-powered multi-agent pipeline built with CrewAI that simulates a complete marketing team — automating research, strategy, visual ideation, and copywriting for Instagram in one sequential workflow.**

---

## 🎯 Problem Statement

Manual Instagram content creation is time-consuming and inconsistent. Small businesses and content creators struggle with:

- 🔍 Market research and trend analysis
- 📅 Content strategy and calendar planning
- 🎨 Visual content ideation with brand consistency
- ✍️ SEO-optimized copywriting with hashtags and CTAs
- ⏰ Maintaining consistent posting schedules

**Solution:** A 4-agent AI pipeline where each specialized agent hands off its output to the next — simulating a full marketing team in minutes.

---

## 🏗️ System Architecture

```
User Input (Account Description + Weekly Topic)
       │
       ▼
┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│  Market          │────▶│  Content         │────▶│  Visual          │────▶│  Copywriter      │
│  Researcher      │     │  Strategist      │     │  Creator         │     │  Agent           │
│                  │     │                  │     │                  │     │                  │
│ • Trend Analysis │     │ • 3-5 Day Plan   │     │ • Image Prompts  │     │ • Caption Copy   │
│ • Hashtag Res.   │     │ • Content Themes │     │ • Visual Design  │     │ • SEO Keywords   │
│ • Competitor Ins.│     │ • Posting Times  │     │ • Brand Align.   │     │ • CTAs & Hashtags│
└──────────────────┘     └──────────────────┘     └──────────────────┘     └──────────────────┘
       │                                                   │
       ▼                                                   ▼
 market_research.md                               visual-content.md
```

**Process:** `Process.sequential` — each agent's output becomes the next agent's context.

---

## 🔧 Tech Stack

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| **Agent Orchestration** | CrewAI | `^0.27.0` | Multi-agent framework, task delegation & memory |
| **LLM Backend** | OpenAI GPT-4o / GPT-3.5-turbo | 1.42.0 | Natural language reasoning for all agents |
| **AI Framework** | LangChain + LangChain-OpenAI | 0.1.20 / 0.1.7 | Tool integration, memory, embeddings chain |
| **Vector Database** | ChromaDB | 0.4.24 | Embedding storage for semantic context retrieval |
| **Web Search** | Serper API (`requests`) | — | Real-time Google search for trend analysis |
| **Web Scraping** | BeautifulSoup4 | 4.12.3 | HTML parsing for competitor page analysis |
| **Token Management** | Tiktoken | 0.7.0 | OpenAI token counting for cost optimization |
| **PDF Processing** | PyPDF | 4.3.1 | Extract text from competitor/industry PDFs |
| **Config Management** | YAML + python-dotenv | — | Declarative agent/task config & secure API keys |
| **Dependency Mgmt** | Poetry | — | Reproducible virtual environment & packaging |

---

## 📁 Project Structure

```
Agentic_AI_Project/
├── src/
│   └── instagram/
│       ├── __init__.py              # Package init — exports InstagramCrew
│       ├── crew.py                  # Core: agent/task wiring, Crew assembly
│       ├── main.py                  # Entry point — interactive prompts, pipeline trigger
│       ├── config/
│       │   ├── agents.yaml          # Declarative agent definitions (role, goal, backstory)
│       │   └── tasks.yaml           # Declarative task definitions (description, output, file)
│       └── tools/
│           ├── __init__.py
│           └── search.py            # @tool — Serper API web search with fallback
├── .env                             # 🔒 API keys (gitignored)
├── .env.example                     # Template for required environment variables
├── .gitignore
├── pyproject.toml                   # Poetry config: deps, entry point script
├── poetry.lock                      # Locked dependency tree (509 KB)
├── README.md                        # This file
├── PIPELINE_GUIDiE.md               # Step-by-step setup & execution guide
├── PROJECT_PRESENTATION.md          # Technical deep-dive & interview talking points
└── analysis.md                      # Architecture analysis & comparison notes
```

---

## ⚙️ How It Works — Agent Pipeline

### Agent 1 — Market Researcher
- **Tool:** `SearchTools.search_internet` (Serper API → Google results, with graceful fallback)
- **Input:** `{instagram_description}` + `{topic_of_the_week}` + `{current_date}`
- **Output file:** `market_research.md`
- Delivers: trend overview, competitor strategies, categorized hashtags (broad / niche / community), content recommendations

### Agent 2 — Content Strategist
- **Tools:** None (relies on LLM reasoning over Agent 1's context)
- **Input:** Market research findings (passed via CrewAI sequential context)
- **Output:** 3–5 day content calendar with post objectives, formats (carousel / reel / single image), posting times

### Agent 3 — Visual Creator
- **Tools:** None
- **Input:** Content calendar
- **Output file:** `visual-content.md`
- Delivers: Detailed AI image prompts per post (mood, color palette, subjects, framing) — ready for DALL-E / Midjourney

### Agent 4 — Copywriter
- **Tools:** None
- **Input:** All previous outputs
- **Output:** Publication-ready Instagram captions — hook + body + CTA + 15–25 hashtags per post

---

## 🚀 Setup & Installation

### Prerequisites
- Python `>=3.10, <=3.13`
- [Poetry](https://python-poetry.org/docs/#installation)
- OpenAI API key (required)
- Serper API key (optional — falls back to simulated results)

### Step 1 — Clone & Navigate
```bash
git clone <repo-url>
cd Agentic_AI_Project
```

### Step 2 — Configure Environment
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your keys:
# OPENAI_API_KEY=sk-...
# SERPER_API_KEY=...   (optional)
```

### Step 3 — Install Dependencies
```bash
pip install poetry
python -m poetry lock
python -m poetry install
```

### Step 4 — Run the Pipeline
```bash
python -m poetry run instagram
```

You will be prompted interactively:
```
1. Instagram Account Description
   [Default: A fitness coaching page focused on home workouts and healthy lifestyle tips]

2. Topic of the Week
   [Default: New Year fitness resolutions and motivation]
```

---

## 📋 Configuration — YAML-Driven Design

Agents and tasks are **fully declarative** — no code changes needed to customise behaviour.

### Customise Agents (`src/instagram/config/agents.yaml`)
```yaml
market_researcher:
  role: "Instagram Market Researcher"
  goal: "Conduct thorough research on trends and hashtags for {instagram_description}"
  backstory: "Expert digital marketing analyst with deep Instagram algorithm knowledge"
```

### Customise Tasks (`src/instagram/config/tasks.yaml`)
```yaml
market_research:
  description: >-
    Analyze current Instagram trends for "{instagram_description}".
    Focus on: "{topic_of_the_week}". Date: {current_date}.
  expected_output: "Markdown report: trends, competitor insights, hashtags, recommendations"
  output_file: market_research.md
```

Variables `{instagram_description}`, `{topic_of_the_week}`, `{current_date}` are injected at runtime via `crew.kickoff(inputs=inputs)`.

---

## 📤 Pipeline Outputs

| File | Generated By | Contents |
|---|---|---|
| `market_research.md` | Market Researcher | Trend overview, competitor insights, hashtag categories, content recommendations |
| `visual-content.md` | Visual Creator | Per-post image descriptions, AI prompts for DALL-E/Midjourney, style guidelines |
| _(stdout / return)_ | Copywriter | Ready-to-publish captions, hooks, CTAs, 15–25 hashtags per post |

---

## 🔄 Alternative Execution Methods

```bash
# Direct Python (without Poetry script alias)
python src/instagram/main.py

# Custom batch script
python - <<'EOF'
from instagram.crew import InstagramCrew
import datetime

inputs = {
    'current_date': datetime.datetime.now().strftime("%Y-%m-%d"),
    'instagram_description': 'Healthy recipe blog for busy professionals',
    'topic_of_the_week': 'Meal prep Sunday inspiration',
}
InstagramCrew().crew().kickoff(inputs=inputs)
EOF
```

---

## 📊 Performance Metrics

| Metric | Value |
|---|---|
| Total pipeline time | 5–10 minutes |
| OpenAI API calls | ~10–15 per run |
| Estimated cost per run | \$0.50–\$2.00 (GPT-4o) |
| Automation level | ~95% hands-off after setup |
| Agents | 4 specialized agents |
| Output files | 2 markdown files + console output |

---

## 🛠️ Troubleshooting

| Issue | Fix |
|---|---|
| `OPENAI_API_KEY` not found | Ensure `.env` is in the project root with a valid key |
| `poetry` not recognized | Use `python -m poetry` instead |
| Dependency conflicts | Run `python -m poetry lock --no-update && python -m poetry install` |
| Search returning simulated data | Add `SERPER_API_KEY` to `.env` for real results |
| ModuleNotFoundError on `instagram` | Run from project root or use `python -m poetry run instagram` |

---

## 🔐 Security Best Practices

- ✅ All API keys stored in `.env` (gitignored via `.gitignore`)
- ✅ `.env.example` provided as a safe template for collaborators
- ✅ No credentials hardcoded anywhere in the codebase
- ✅ Graceful fallback when optional `SERPER_API_KEY` is absent

---

## 🔮 Future Roadmap

- [ ] **Instagram Graph API** — Direct post scheduling and publishing
- [ ] **A/B Testing** — Automated content variation experiments with performance tracking
- [ ] **Multi-platform Support** — Extend to TikTok, LinkedIn, Twitter/X
- [ ] **AI Image Generation** — Integrate DALL-E / Stability AI directly in the Visual Creator agent
- [ ] **Analytics Dashboard** — Engagement metrics feedback loop to improve future runs
- [ ] **Docker Support** — Containerized deployment for cloud (AWS / GCP / Azure)
- [ ] **Parallel Processing** — Run agents concurrently where tasks are independent

---

## 📄 License

This project is licensed under the terms included in the [LICENSE](./LICENSE) file.
