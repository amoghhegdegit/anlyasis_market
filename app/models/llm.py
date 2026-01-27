import requests
import json
from app.config import Config

class LLMEngine:
    def __init__(self):
        self.base_url = Config.OLLAMA_BASE_URL
        self.model = Config.OLLAMA_MODEL

    def is_available(self):
        try:
            requests.get(self.base_url)
            return True
        except:
            return False

    def generate_report(self, ticker, context_data):
        """
        Generate a text report using OLLAMA.
        context_data: Dictionary containing tech indicators, fundamentals, etc.
        """
        if not self.is_available():
            return "OLLAMA is not running or unavailable. Skipping AI narrative generation."

        prompt = f"""
        You are a senior financial analyst. Analyze the following data for {ticker} and provide a structured report.
        
        Data:
        - Current Price: {context_data.get('current_price')}
        - Technical Signal: {context_data.get('tech_signal')}
        - RSI: {context_data.get('rsi')}
        - MACD: {context_data.get('macd')}
        - Fundamentals: {context_data.get('fundamentals')}
        - News Sentiment: {context_data.get('sentiment')}
        - Prediction (30 days): {context_data.get('prediction_trend')}

        Please provide:
        1. Executive Summary
        2. SWOT Analysis (Strengths, Weaknesses, Opportunities, Threats)
        3. Investment Recommendation (BUY/SELL/HOLD) with Confidence Score (Low/Medium/High)
        4. Risk Analysis

        Keep it professional and concise.
        """

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:
            response = requests.post(f"{self.base_url}/api/generate", json=payload)
            if response.status_code == 200:
                return response.json().get('response', 'No response from model.')
            else:
                return f"Error from OLLAMA: {response.status_code}"
        except Exception as e:
            return f"Error calling OLLAMA: {e}"
