# LocalLift AI

**LocalLift AI** is an AI-powered business growth assistant built for local businesses, creators, freelancers, and small teams using **Python**, **Streamlit**, and the official **Google Gen AI SDK (`google-genai`)** powered by the **Google Gemini API**.

---

## Problem & Solution

**Problem:** Small businesses struggle to write engaging marketing campaigns, promote seasonal offers, keep up a consistent weekly social calendar, and respond professionally to customer enquiries due to limited time and marketing resources.

**Solution:** LocalLift AI centralizes a business's brand context once and powers three practical AI workflows:
1. **Business Profile** — Capture business name, category, description, target audience, location, preferred language, and brand tone (with one-click demo businesses for fast evaluation).
2. **AI Marketing Studio** — Generate Instagram captions, WhatsApp promotional messages, Google Business Profile posts, relevant hashtags, and CTA suggestions for any product or offer.
3. **AI Customer Reply Assistant** — Draft polite, context-aware responses for enquiries, complaints, product questions, and order questions with strict grounding rules (never inventing business policies or order details) plus a verification checklist.
4. **Seven-Day Content Planner** — Generate a full Monday–Sunday content calendar with daily topics, content formats, editable captions, CTAs, and CSV/Markdown downloads.

Every generated output is **editable in-place** and includes a **one-click Copy button**.

---

## Architecture & File Structure

```text
locallift-ai/
├── app.py                     # Streamlit entry point, session init & sidebar navigation
├── config.py                  # Env var readers (GEMINI_API_KEY, GEMINI_MODEL) & constants
├── models.py                  # Pydantic schemas for requests and structured Gemini outputs
├── requirements.txt           # Python runtime dependencies
├── Dockerfile                 # Google Cloud Run container (0.0.0.0:$PORT)
├── README.md                  # Setup, testing, GitHub & Cloud Run deployment guide
├── .env.example               # Template for local environment variables
├── .gitignore                 # Excludes .env, caches, and virtual environments
├── .dockerignore              # Keeps Cloud Run container builds lean
├── .streamlit/
│   └── config.toml            # Light theme & headless server configuration
├── data/
│   ├── __init__.py
│   └── sample_data.py         # Realistic demo businesses and presets
├── services/
│   ├── __init__.py
│   └── gemini_service.py      # Official Google Gen AI SDK client, prompts & error handling
├── ui/
│   ├── __init__.py
│   ├── styles.py              # Light SaaS dashboard styling (blue/purple palette)
│   ├── components.py          # Editable copy-ready cards, KPI cards, hero banners
│   └── pages.py               # Dashboard, Profile, Marketing, Replies & Planner views
└── tests/
    └── test_app.py            # Automated unit + Streamlit AppTest suite
```

---

## Environment Variables

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `GEMINI_API_KEY` | Yes | — | Your Google Gemini Developer API key from Google AI Studio |
| `GEMINI_MODEL` | No | `gemini-2.5-flash` | Gemini model ID used for structured content generation |

> **Security:** Never hardcode API keys or commit `.env` to version control.

---

## Local Execution

### 1. Clone & Create a Virtual Environment

**Windows (PowerShell):**
```powershell
git clone https://github.com/<your-username>/locallift-ai.git
cd locallift-ai
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**
```bash
git clone https://github.com/<your-username>/locallift-ai.git
cd locallift-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and add your real key:

```powershell
Copy-Item .env.example .env
```

Or export them directly in your shell:

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="your-gemini-api-key"
$env:GEMINI_MODEL="gemini-2.5-flash"
```

**macOS / Linux:**
```bash
export GEMINI_API_KEY="your-gemini-api-key"
export GEMINI_MODEL="gemini-2.5-flash"
```

### 3. Run the Application

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

### 4. Run Automated Tests

```bash
pip install pytest
pytest -v
```

---

## GitHub Publishing

Initialize Git and push to a new GitHub repository:

```bash
git init
git add .
git commit -m "feat: build LocalLift AI hackathon MVP"
git branch -M main
git remote add origin https://github.com/<your-username>/locallift-ai.git
git push -u origin main
```

*(Double-check `git status` beforehand to ensure `.env` is ignored and not staged.)*

---

## Google Cloud Run Deployment

### Prerequisites
- [Google Cloud CLI (`gcloud`)](https://cloud.google.com/sdk/docs/install) installed and authenticated
- A Google Cloud project with billing enabled

### Exact Deployment Commands

```bash
# 1. Authenticate and select your Google Cloud project
gcloud auth login
gcloud config set project YOUR_GCP_PROJECT_ID

# 2. Enable required Cloud Run & Cloud Build APIs
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com

# 3. Build and deploy directly from source using the Dockerfile
gcloud run deploy locallift-ai \
  --source . \
  --region us-central1 \
  --platform managed \
  --allow-unauthenticated \
  --port 8080 \
  --memory 1Gi \
  --set-env-vars "GEMINI_MODEL=gemini-2.5-flash,GEMINI_API_KEY=YOUR_GEMINI_API_KEY"
```

> **Production Tip:** For production workloads, store `GEMINI_API_KEY` in Google Secret Manager and pass `--set-secrets="GEMINI_API_KEY=gemini-api-key:latest"` instead of `--set-env-vars`.

Once deployment finishes, `gcloud` prints the public `https://locallift-ai-....run.app` service URL ready for live judging and public access.
