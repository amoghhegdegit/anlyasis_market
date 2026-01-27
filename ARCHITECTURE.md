# AI Stock Analysis & Reporting Platform

## Overview
- Frontend: Next.js + Tailwind CSS (dashboard, stock pages, report trigger)
- Backend: FastAPI (Python) with analysis, forecasting, recommendation, risk, scenario simulation
- AI: Ollama local LLM for offline narratives; optional API LLMs for online mode
- Storage: SQLite (cache, watchlist, alerts); can upgrade to PostgreSQL

## Data Flow
1. Client requests `/stocks/{ticker}/analysis`
2. Backend auto-detects mode (online via yfinance / offline via cache)
3. Modules compute technical, fundamental, sentiment
4. Forecast engine produces horizon predictions
5. LLM engine generates analyst narrative (offline via Ollama)
6. Report generator builds HTML; endpoint returns or serves file

## Modules
- app/data: ingestion.py (auto-fallback), storage.py (SQLite + tables)
- app/analysis: technical.py, fundamental.py, sentiment.py, recommendation.py, risk.py, scenario.py
- app/models: forecasting.py (ARIMA+LR), llm.py (Ollama)
- app/reporting: generator.py (Jinja2 HTML)
- api.py: FastAPI endpoints

## Endpoints
- `GET /health`
- `GET /mode`
- `GET /stocks/{ticker}/data` → OHLCV series
- `GET /stocks/{ticker}/analysis` → indicators, fundamentals, sentiment
- `GET /stocks/{ticker}/forecast?horizon_days=30`
- `POST /reports/{ticker}/generate` → path + recommendation + risks
- `GET /api/report/{ticker}` → serve HTML report
- `GET/POST/DELETE /watchlist` and `/watchlist/{ticker}`
- `GET/POST /alerts` and `/alerts/{ticker}`
- `POST /stocks/{ticker}/scenario` → hypotheticals

## Database Schema (SQLite)
- Tables:
  - `stock_{TICKER}`: Cached OHLCV (Date index, Open, High, Low, Close, Volume)
  - `watchlist(id, ticker UNIQUE, created_at)`
  - `alerts(id, ticker, type, threshold, active, created_at)`

## Offline/Online
- Connectivity check gates API retrieval; offline loads from SQLite cache
- LLM engine checks Ollama availability; if unavailable, returns plaintext fallback

## Deployment
- Backend: Uvicorn/Gunicorn + FastAPI; Docker-ready
- Frontend: Next.js build; serve via Vercel/nginx; connect to backend

## Extensibility
- Add Prophet/LSTM; add sector/macro ingestion; add institutional/insider feeds
- Swap DB to Postgres via SQLAlchemy URI
