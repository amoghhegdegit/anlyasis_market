from fastapi import FastAPI, Query, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import pandas as pd
import shutil
import os
from app.config import Config

from app.data.ingestion import DataIngestion
from app.analysis.technical import TechnicalAnalysis
from app.analysis.fundamental import FundamentalAnalysis
from app.analysis.sentiment import SentimentAnalysis
from app.models.forecasting import ForecastEngine
from app.models.llm import LLMEngine
from app.reporting.generator import ReportGenerator
from app.analysis.recommendation import score_and_recommend
from app.analysis.risk import risk_disclosure
from app.analysis.scenario import simulate
from app.data.storage import DataStorage
from app.api.routes.mode import router as mode_router

app = FastAPI(title="AI Stock Analysis Platform", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include mode management routes
app.include_router(mode_router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/mode")
def mode():
    ingestion = DataIngestion()
    online = ingestion.check_internet()
    return {"online": bool(online)}

@app.get("/stocks/{ticker}/data")
def get_stock_data(ticker: str, period: str = "6mo"):
    ingestion = DataIngestion()
    # temporarily override history period for endpoint
    df = ingestion.get_stock_data(ticker)
    if df is None or df.empty:
        return {"error": "no_data"}
    df = df.tail(180) if period == "6mo" else df
    return {
        "index": [str(i.date()) for i in df.index],
        "open": df["Open"].round(2).tolist(),
        "close": df["Close"].round(2).tolist(),
        "high": df["High"].round(2).tolist(),
        "low": df["Low"].round(2).tolist(),
        "volume": [int(v) for v in df["Volume"].fillna(0).tolist()],
    }

@app.get("/stocks/{ticker}/analysis")
def analyze_stock(ticker: str):
    ingestion = DataIngestion()
    df = ingestion.get_stock_data(ticker)
    fundamentals = ingestion.get_fundamentals(ticker)
    online = ingestion.check_internet()
    if df is None or df.empty:
        return {"error": "no_data"}
    df = TechnicalAnalysis.add_indicators(df)
    tech_signal = TechnicalAnalysis.get_signal(df)
    latest = df.iloc[-1]
    sentiment = SentimentAnalysis.get_news_sentiment(ticker)
    return {
        "ticker": ticker.upper(),
        "mode": "online" if online else "offline",
        "current_price": round(latest["Close"], 2),
        "tech_signal": tech_signal,
        "rsi": None if pd.isna(latest["RSI"]) else round(latest["RSI"], 2),
        "macd": None if pd.isna(latest["MACD"]) else round(latest["MACD"], 2),
        "fundamentals": FundamentalAnalysis.analyze(fundamentals),
        "sentiment": sentiment,
    }

@app.get("/stocks/{ticker}/forecast")
def forecast_stock(ticker: str, horizon_days: int = Query(default=30, ge=7, le=365)):
    ingestion = DataIngestion()
    df = ingestion.get_stock_data(ticker)
    if df is None or df.empty:
        return {"error": "no_data"}
    df = TechnicalAnalysis.add_indicators(df)
    forecaster = ForecastEngine(df)
    ensemble = forecaster.get_ensemble_prediction(steps=horizon_days)
    trend = "Neutral"
    if ensemble:
        start_p, end_p = ensemble[0], ensemble[-1]
        change = ((end_p - start_p) / start_p) * 100
        if change > 5:
            trend = f"Bullish (+{change:.2f}%)"
        elif change < -5:
            trend = f"Bearish ({change:.2f}%)"
        else:
            trend = f"Neutral ({change:.2f}%)"
    return {"horizon_days": horizon_days, "predictions": ensemble, "trend": trend}

@app.post("/reports/{ticker}/generate")
def generate_report(ticker: str):
    ingestion = DataIngestion()
    df = ingestion.get_stock_data(ticker)
    fundamentals = ingestion.get_fundamentals(ticker)
    if df is None or df.empty:
        return {"error": "no_data"}
    df = TechnicalAnalysis.add_indicators(df)
    tech_signal = TechnicalAnalysis.get_signal(df)
    latest = df.iloc[-1]
    sentiment = SentimentAnalysis.get_news_sentiment(ticker)
    forecaster = ForecastEngine(df)
    predictions = forecaster.get_ensemble_prediction(steps=30)
    pred_trend = "Neutral"
    if predictions:
        start_p, end_p = predictions[0], predictions[-1]
        change = ((end_p - start_p) / start_p) * 100
        if change > 5:
            pred_trend = f"Bullish (+{change:.2f}%)"
        elif change < -5:
            pred_trend = f"Bearish ({change:.2f}%)"
        else:
            pred_trend = f"Neutral ({change:.2f}%)"
    context_data = {
        "current_price": round(latest["Close"], 2),
        "tech_signal": tech_signal,
        "rsi": None if pd.isna(latest["RSI"]) else round(latest["RSI"], 2),
        "macd": None if pd.isna(latest["MACD"]) else round(latest["MACD"], 2),
        "fundamentals": FundamentalAnalysis.analyze(fundamentals),
        "sentiment": sentiment,
        "prediction_trend": pred_trend,
    }
    llm = LLMEngine()
    llm_analysis = llm.generate_report(ticker, context_data)
    generator = ReportGenerator()
    path = generator.generate_html_report(ticker, context_data, llm_analysis)
    rec = score_and_recommend(context_data)
    risks = risk_disclosure(context_data)
    return {"path": path, "recommendation": rec, "risks": risks}
 
@app.get("/api/report/{ticker}")
def open_report(ticker: str):
    res = generate_report(ticker)
    path = res.get("path")
    if path:
        return FileResponse(path, media_type="text/html")
    return {"error": "report_failed"}

@app.post("/stocks/{ticker}/scenario")
def scenario_test(ticker: str, interest_rate_delta: int = 0, earnings_surprise: float = 0.0):
    ingestion = DataIngestion()
    df = ingestion.get_stock_data(ticker)
    fundamentals = ingestion.get_fundamentals(ticker)
    df = TechnicalAnalysis.add_indicators(df) if df is not None else df
    tech_signal = TechnicalAnalysis.get_signal(df) if df is not None else "NEUTRAL"
    latest = df.iloc[-1] if df is not None else None
    forecaster = ForecastEngine(df) if df is not None else None
    predictions = forecaster.get_ensemble_prediction(steps=30) if forecaster else []
    trend = "Neutral"
    if predictions:
        start_p, end_p = predictions[0], predictions[-1]
        change = ((end_p - start_p) / start_p) * 100
        if change > 5: trend = f"Bullish (+{change:.2f}%)"
        elif change < -5: trend = f"Bearish ({change:.2f}%)"
        else: trend = f"Neutral ({change:.2f}%)"
    context = {
        "tech_signal": tech_signal,
        "fundamentals": FundamentalAnalysis.analyze(fundamentals),
        "sentiment": SentimentAnalysis.get_news_sentiment(ticker),
        "prediction_trend": trend,
    }
    scenario = {"interest_rate_delta": interest_rate_delta, "earnings_surprise": earnings_surprise}
    return simulate(context, scenario)

@app.get("/watchlist")
def list_watchlist():
    storage = DataStorage()
    return {"items": storage.get_watchlist()}

@app.post("/watchlist/{ticker}")
def add_watchlist(ticker: str):
    storage = DataStorage()
    storage.add_to_watchlist(ticker)
    return {"ok": True}

@app.delete("/watchlist/{ticker}")
def remove_watchlist(ticker: str):
    storage = DataStorage()
    storage.remove_from_watchlist(ticker)
    return {"ok": True}

@app.get("/alerts")
def list_alerts(ticker: Optional[str] = None):
    storage = DataStorage()
    return {"items": storage.get_alerts(ticker)}

@app.post("/alerts/{ticker}")
def add_alert(ticker: str, type: str, threshold: Optional[float] = None):
    storage = DataStorage()
    storage.add_alert(ticker, type, threshold)
    return {"ok": True}

# --- Settings & Import ---

@app.get("/settings")
def get_settings():
    storage = DataStorage()
    return {
        "online_mode": storage.get_setting("online_mode") == 'true',
        "ollama_model": storage.get_setting("ollama_model") or "llama3"
    }

@app.post("/settings")
def update_settings(online_mode: bool, ollama_model: str):
    storage = DataStorage()
    storage.set_setting("online_mode", str(online_mode).lower())
    storage.set_setting("ollama_model", ollama_model)
    return {"ok": True}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), ticker: str = Query(...)):
    """
    Upload a CSV file for a specific ticker. 
    Format expected: Date,Open,High,Low,Close,Volume
    """
    file_path = os.path.join(Config.DATA_DIR, f"{ticker}_uploaded.csv")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Process and save to DB
    try:
        df = pd.read_csv(file_path)
        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'])
            df.set_index('Date', inplace=True)
        
        storage = DataStorage()
        storage.save_stock_data(ticker.upper(), df)
        return {"status": "success", "message": f"Data for {ticker} imported."}
    except Exception as e:
        return {"status": "error", "message": str(e)}