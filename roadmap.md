# 🗺️ Full Roadmap: Code → Make Money (India, 2026)

> **Goal:** Go from zero to earning ₹50K–₹3L/month in 4–6 months.
> **Path:** Python → AI Apps → Telegram Bots → Freelance → SaaS
> **Daily commitment:** 4–6 hours

---

## 📌 The Big Picture (One Glance)

```
Month 1        Month 2         Month 3         Month 4+
─────────────────────────────────────────────────────────────
Python Core →  AI Stack     →  Telegram Bots →  Freelance
(async, types,  (Pydantic,     (python-tg-bot,   (Upwork,
 API calls)     FastAPI,       RAG, Business     cold outreach)
                LLM APIs)      Mode)

                         ↓
                   First paying
                   client (₹30K–1L)

                         ↓
                   Play 1: RTO/Ad tools (₹50K–2L/project)

                         ↓
                   Play 3: SaaS (₹3K–10K/month recurring)
```

---

## Phase 1: Python Core (Weeks 1–4)

### What to Learn

- [ ] Variables, functions, classes, modules
- [ ] **async/await** (non-negotiable — every LLM call is async)
- [ ] **Type hints** (Pydantic, FastAPI, LangChain all depend on them)
- [ ] Virtual environments (`uv` or `venv`)
- [ ] Error handling (try/except, custom exceptions)
- [ ] `httpx` / `aiohttp` (API calls)
- [ ] JSON handling
- [ ] Git + GitHub (commit daily)
- [ ] SQLite basics

### Practice

- [ ] Write a CLI tool that calls an API and formats JSON output
- [ ] Build a simple async web scraper
- [ ] Store results in SQLite, display via CLI

### Resources

- Official Python docs (asyncio chapter)
- `uv` docs for venv management
- Build things, don't watch 20-hour courses

### ❌ Skip

- Metaclasses, descriptors, CPython internals
- OOP design patterns (learn by doing, not theory)

---

## Phase 2: AI App Stack (Weeks 5–8)

### What to Learn

- [ ] **Pydantic** v2 (structured outputs, validation)
- [ ] **FastAPI** (REST endpoints, async, auto-docs)
- [ ] **OpenAI SDK** or **Groq SDK** (completions, streaming, function calling)
- [ ] **LangChain** (one framework only — prompts, chains, RAG)
- [ ] **Chroma** (local vector DB for RAG)
- [ ] Embeddings (how they work, how to call them)
- [ ] Prompt engineering basics (system prompt, few-shot, structured output)

### Build

- [ ] **Project A:** FastAPI endpoint that takes a question, searches a PDF via RAG, returns grounded answer
- [ ] **Project B:** Streaming chat endpoint (token-by-token) with conversation memory

### Cost

- Groq API: **free tier** (enough for learning)
- OpenAI: ~$5–10/month during learning
- Chroma: free, local

### ❌ Skip

- PyTorch, TensorFlow, NumPy, Pandas
- Training your own models
- Multiple LLM frameworks (pick LangChain, ignore LlamaIndex for now)

---

## Phase 3: Telegram Bot Specialization (Weeks 9–12)

### What to Learn

- [ ] `python-telegram-bot` v21+ (async, handlers, filters)
- [ ] BotFather: create bot, set commands, enable **Business Mode**
- [ ] Webhooks (production) vs. Long Polling (dev)
- [ ] Inline keyboards, callback queries
- [ ] Per-user conversation state (SQLite)
- [ ] **Telegram Business Mode** (bot replies on behalf of owner)

### Build (Your Portfolio — 3 Bots)

- [ ] **Bot 1 — AI Support Bot**
  - RAG over a business's PDF/website
  - Answers FAQs, product questions
  - Human handoff when confidence is low
  - Deploy on $5 VPS (Hetzner)

- [ ] **Bot 2 — Lead Capture Bot**
  - Collects name, phone, interest via inline buttons
  - Stores in SQLite
  - Forwards to admin Telegram group
  - Optional: Google Sheets sync

- [ ] **Bot 3 — Business Mode Bot**
  - Auto-replies on behalf of a Telegram Business account
  - This is **rare** and high-value right now
  - Show it to clients as a differentiator

### Deployment

- [ ] Docker (containerize each bot)
- [ ] Hetzner VPS ($5/month) or Railway
- [ ] Environment variables for API keys
- [ ] GitHub Actions (auto-deploy on push)

### ❌ Skip

- Telegram Mini Apps (yet — that's Phase 5)
- Multiple bot frameworks
- Custom NLP models

---

## Phase 4: First Client (Weeks 13–16)

### Where to Find Clients

| Channel | Action |
|---------|--------|
| **Upwork** | Profile: "AI Telegram Bot Developer". Bid on "Telegram bot" + "AI chatbot" jobs. Start at $25–40/hr. |
| **Fiverr** | Gig: "I will build an AI-powered Telegram bot for your business". Price ₹30K–80K. |
| **Freelancer.in** | Indian clients, lower competition. Search "Telegram bot", "AI chatbot". |
| **Cold outreach** | Find D2C brands on Instagram/Shopify India. DM: "I built an AI bot that answers customer questions 24/7. Want a free demo on your store?" |
| **Local businesses** | Coaching institutes, clinics, gyms. They use WhatsApp/Telegram and have no bot. Walk in or call. |

### Pricing (start here)

| Deliverable | Price |
|------------|-------|
| Simple FAQ/notification bot | ₹20K–40K |
| AI support bot (RAG) | ₹50K–1L |
| Lead capture + admin panel | ₹80K–1.5L |
| Ongoing support (retainer) | ₹15K–30K/month |

### Rules

- **Always build a demo first.** Send it to the client before they pay.
- **Never work for free** beyond a 30-min demo call.
- **Get 50% upfront.**
- **Scope tightly.** No "can you also add X?" without extra payment.

---

## Phase 5: Scale (Month 5+)

### Play 1: Automation Tools for Dropshippers

- [ ] RTO prediction API (CatBoost model, FastAPI)
- [ ] Shopify plugin (hide COD for high-risk orders)
- [ ] Ad kill switch (Meta/Google API, auto-pause underperforming ads)
- [ ] Price: ₹3K–5K/month per store

### Play 2: Telegram Mini Apps (Upsell)

- [ ] React frontend inside Telegram
- [ ] Full catalog + cart + checkout
- [ ] Price: ₹3L–8L per project

### Play 3: SaaS (Endgame)

- [ ] Productize what you keep rebuilding
- [ ] Example: "RTO Shield" — plug into Shopify, auto-block risky COD orders
- [ ] Pricing: ₹2,999/month freemium
- [ ] 100 customers = ₹3L/month recurring
- [ ] **Don't start this until you have 3+ clients** from Play 1/2

---

## 📅 Weekly Rhythm

| Day | Activity |
|-----|----------|
| Mon–Thu | **Build** — work on current project, 4–6 hrs |
| Fri | **Learn** — read docs, watch 1 tutorial, experiment |
| Sat | **Ship** — deploy, push to GitHub, write README |
| Sun | **Sell** — 2 hrs outreach (Upwork bids, cold DMs, LinkedIn posts) |

---

## 🧠 Rules That Keep You On Track

1. **Build > Watch.** For every hour of tutorial, spend 3 hours building.
2. **Ship ugly.** A deployed bot with bugs beats a perfect bot on your laptop.
3. **One stack.** Python + FastAPI + LangChain + Chroma + `python-telegram-bot`. Don't switch.
4. **Free tier first.** Groq for LLM, Chroma for vector DB, Hetzner for VPS. Spend money only when a client pays.
5. **Document everything.** GitHub README + short Loom video per project. This IS your portfolio.
6. **Post what you build.** LinkedIn, Twitter/X, Telegram groups. "I built X, here's how it works" gets you clients.
7. **No new tech until current project is shipped.**

---

## ❌ What NOT To Do

- Don't learn 5 languages
- Don't do ML research (PyTorch, papers, math)
- Don't build a SaaS before you have clients
- Don't compete on price — compete on **AI + Telegram** niche
- Don't ignore deployment — a bot on your laptop earns ₹0
- Don't take "exposure" or "portfolio project" work for free

---

## 📁 File Structure (keep in one repo)

```
my-roadmap/
├── python-core/          # Phase 1 exercises
├── ai-stack/             # Phase 2 projects (RAG, FastAPI)
├── telegram-bots/        # Phase 3 (3 portfolio bots)
├── client-work/          # Phase 4 (freelance projects)
├── saas/                 # Phase 5 (endgame)
└── README.md             # This file
```

---

## ✅ Milestone Checklist

- [ ] Week 4: Can write async Python, call an API, store in SQLite
- [ ] Week 8: Have a working RAG endpoint on FastAPI
- [ ] Week 12: 3 Telegram bots deployed on VPS, recorded as Loom demos
- [ ] Week 16: **First paying client** (₹20K+)
- [ ] Month 5: 3+ clients, ₹1L+ cumulative revenue
- [ ] Month 6: Start Play 1 or 3 (automation tool or SaaS)

---

> **One sentence to remember:**
> *Build AI Telegram bots, deploy them on a $5 VPS, and sell them to Indian businesses who are still copy-pasting orders into spreadsheets.*
