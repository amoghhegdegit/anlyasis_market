import argparse
import sys
from app.data.ingestion import DataIngestion
from app.analysis.technical import TechnicalAnalysis
from app.analysis.fundamental import FundamentalAnalysis
from app.analysis.sentiment import SentimentAnalysis
from app.models.forecasting import ForecastEngine
from app.models.llm import LLMEngine
from app.reporting.generator import ReportGenerator

def main():
    parser = argparse.ArgumentParser(description="AI Stock Reporting System")
    parser.add_argument("ticker", help="Stock Ticker Symbol (e.g., AAPL, TSLA)")
    args = parser.parse_args()
    
    ticker = args.ticker.upper()
    print(f"Starting analysis for {ticker}...")

    # 1. Data Ingestion
    ingestion = DataIngestion()
    df = ingestion.get_stock_data(ticker)
    
    if df is None or df.empty:
        print("Error: Could not fetch data. Exiting.")
        sys.exit(1)

    fundamentals = ingestion.get_fundamentals(ticker)

    # 2. Technical Analysis
    print("Running technical analysis...")
    df = TechnicalAnalysis.add_indicators(df)
    tech_signal = TechnicalAnalysis.get_signal(df)
    
    latest = df.iloc[-1]
    
    # 3. Sentiment Analysis
    print("Running sentiment analysis...")
    sentiment = SentimentAnalysis.get_news_sentiment(ticker)
    
    # 4. Forecasting
    print("Running predictive models...")
    forecaster = ForecastEngine(df)
    predictions = forecaster.get_ensemble_prediction(steps=30)
    
    # Calculate simple trend from prediction
    pred_trend = "Stable"
    if predictions:
        start_p = predictions[0]
        end_p = predictions[-1]
        change = ((end_p - start_p) / start_p) * 100
        if change > 5:
            pred_trend = f"Bullish (+{change:.2f}%)"
        elif change < -5:
            pred_trend = f"Bearish ({change:.2f}%)"
        else:
            pred_trend = f"Neutral ({change:.2f}%)"

    # Prepare Context for LLM
    context_data = {
        "current_price": round(latest['Close'], 2),
        "tech_signal": tech_signal,
        "rsi": round(latest['RSI'], 2) if not pd.isna(latest['RSI']) else "N/A",
        "macd": round(latest['MACD'], 2) if not pd.isna(latest['MACD']) else "N/A",
        "fundamentals": FundamentalAnalysis.analyze(fundamentals),
        "sentiment": sentiment,
        "prediction_trend": pred_trend
    }

    # 5. LLM Narrative Generation
    print("Generating AI narrative (this may take a moment if OLLAMA is loading)...")
    llm = LLMEngine()
    llm_analysis = llm.generate_report(ticker, context_data)
    
    # 6. Report Generation
    print("Generating final report...")
    generator = ReportGenerator()
    report_path = generator.generate_html_report(ticker, context_data, llm_analysis)
    
    print(f"\nSUCCESS! Report generated at: {report_path}")
    print(f"Summary Recommendation: {tech_signal}")
    print(f"AI Trend Prediction: {pred_trend}")

if __name__ == "__main__":
    main()
