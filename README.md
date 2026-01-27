# AI-Powered Stock Reporting System

A modular, production-ready Python application for analyzing stocks, generating predictions, and creating detailed investment reports. It supports offline mode using local caching and OLLAMA for AI narratives.

## Features
- **Data Ingestion**: Fetches data from Yahoo Finance; caches to SQLite for offline access.
- **Analysis**: Technical indicators (RSI, MACD, SMA), Fundamentals (P/E, PEG), and News Sentiment.
- **AI Prediction**: Ensemble of ARIMA and Linear Regression for 30-day price forecasting.
- **Generative AI**: Uses local OLLAMA (Llama3/Mistral) to generate executive summaries and SWOT analysis.
- **Reporting**: Generates professional HTML reports.
 - **Backend API**: FastAPI endpoints for data/analysis/forecast/report/watchlist/alerts.
 - **Frontend UI**: Next.js dashboard and stock pages with charts and recommendations.

## Prerequisites
- Python 3.8+
- [OLLAMA](https://ollama.com/) installed and running locally (for AI narratives).
  - Run `ollama run llama3` (or your preferred model) before starting.
- Node.js 18+ (for frontend)

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start backend API (development):
   ```bash
   uvicorn api:app --host 0.0.0.0 --port 8000
   ```
3. Frontend setup:
   ```bash
   cd web
   npm install
   npm run dev
   ```
   Open http://localhost:3000

## Usage
Run the main script with a ticker symbol:

```bash
python main.py AAPL
```

or for other markets:

```bash
python main.py TSLA
python main.py RELIANCE.NS  # NSE India
```

## Configuration
Edit `app/config.py` to change:
- `HISTORY_PERIOD`: Default is '2y'.
- `OLLAMA_MODEL`: Default is 'llama3'.
- `USE_API`: Set to `False` to force offline mode (uses cache).

## Architecture
- `app/data`: Handles fetching and caching (SQLite).
- `app/analysis`: Technical, Fundamental, and Sentiment logic.
- `app/models`: Forecasting algorithms and LLM integration.
- `app/reporting`: Jinja2-based HTML report generator.
- `api.py`: FastAPI endpoints.
- `web/`: Next.js frontend.

## Output
Reports are saved in the `reports/` directory as `TICKER_report.html`.

## Documentation
- Architecture: [ARCHITECTURE.md](file:///c:/Users/vvamo/Downloads/New%20folder/srw/ARCHITECTURE.md)
- API module: [api.py](file:///c:/Users/vvamo/Downloads/New%20folder/srw/api.py)
- Technical indicators: [technical.py](file:///c:/Users/vvamo/Downloads/New%20folder/srw/app/analysis/technical.py)
- Recommendation engine: [recommendation.py](file:///c:/Users/vvamo/Downloads/New%20folder/srw/app/analysis/recommendation.py)
