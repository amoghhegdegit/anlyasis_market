import pandas as pd
import numpy as np

class TechnicalAnalysis:
    @staticmethod
    def add_indicators(df):
        """
        Add technical indicators to the dataframe.
        - SMA_50, SMA_200
        - RSI
        - MACD
        """
        if df is None or df.empty:
            return df

        df = df.copy()

        # Moving Averages
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['SMA_200'] = df['Close'].rolling(window=200).mean()

        # RSI
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))

        # MACD
        exp1 = df['Close'].ewm(span=12, adjust=False).mean()
        exp2 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = exp1 - exp2
        df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()

        # Volatility (Standard Deviation)
        df['Volatility'] = df['Close'].rolling(window=20).std()

        return df

    @staticmethod
    def get_signal(df):
        """
        Generate a simple technical signal based on the latest data.
        Returns: 'BUY', 'SELL', 'NEUTRAL'
        """
        if df is None or df.empty:
            return "NO DATA"
        
        latest = df.iloc[-1]
        
        score = 0
        
        # Simple Logic
        if latest['Close'] > latest['SMA_50']:
            score += 1
        else:
            score -= 1
            
        if latest['RSI'] < 30:
            score += 1 # Oversold -> Buy
        elif latest['RSI'] > 70:
            score -= 1 # Overbought -> Sell
            
        if latest['MACD'] > latest['MACD_Signal']:
            score += 1
        else:
            score -= 1
            
        if score >= 1:
            return "BUY"
        elif score <= -1:
            return "SELL"
        else:
            return "NEUTRAL"
