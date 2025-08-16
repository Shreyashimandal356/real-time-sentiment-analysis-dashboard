# Real-Time Sentiment Analysis Dashboard (Flask + WebSockets + Transformers)

A live dashboard that ingests messages and streams real‑time sentiment using a **Hugging Face Transformers** pipeline. The backend is **Flask** with **Socket.IO**; the frontend is a lightweight **Chart.js** dashboard.

## Features
- **Live streaming:** WebSocket updates for each message processed
- **Model:** `distilbert-base-uncased-finetuned-sst-2-english`
- **Ingestion options:**
  1. **Demo generator** (reads `data/sample_messages.txt` on a loop)
  2. **HTTP ingest**: `POST /ingest { "text": "your message" }`
- **Metrics:** rolling sentiment scores, counts, per-minute trend
- **Quality:** `.editorconfig`, `black`, `ruff`, `pytest`

## Quick Start

### 1) Setup
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

### 2) Run the server (demo generator on by default)
```bash
make run
# or: python -m app.server
# Open http://localhost:5000
```

### 3) Send your own messages
```bash
curl -X POST http://localhost:5000/ingest -H "Content-Type: application/json" -d '{"text":"Hello World!"}'
```

### 4) Tests
```bash
pytest -q
```

## Configuration
Set environment variables via `.env`:
- `MODEL_NAME=distilbert-base-uncased-finetuned-sst-2-english`
- `DEMO_MODE=true` (set `false` to disable the demo generator)
- `DEMO_FILE=data/sample_messages.txt`
- `HOST=0.0.0.0`
- `PORT=5000`
