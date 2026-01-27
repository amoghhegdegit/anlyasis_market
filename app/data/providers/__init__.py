from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import yfinance as yf
import requests
from datetime import datetime, timedelta
from app.config import Config
from app.security.key_manager import key_manager

class DataProvider(ABC):
    """Abstract base class for all data providers."""
    
    def __init__(self, name: str):
        self.name = name
        self.enabled = True
        self.last_error = None
    
    @abstractmethod
    def get_stock_data(self, ticker: str, period: str = "6mo") -> Optional[Dict[str, Any]]:
        """Get historical stock data."""
        pass
    
    @abstractmethod
    def get_fundamentals(self, ticker: str) -> Optional[Dict[str, Any]]:
        """Get fundamental data."""
        pass
    
    @abstractmethod
    def get_news(self, ticker: str) -> Optional[list]:
        """Get news headlines."""
        pass
    
    def test_connection(self) -> bool:
        """Test if provider is accessible."""
        try:
            self.get_stock_data("RELIANCE.NS", "5d")
            return True
        except Exception as e:
            self.last_error = str(e)
            return False

class YahooFinanceProvider(DataProvider):
    """Yahoo Finance provider - works offline with cache, enhanced online."""
    
    def __init__(self):
        super().__init__("YahooFinance")
        self.priority = 1  # Highest priority
    
    def get_stock_data(self, ticker: str, period: str = "6mo") -> Optional[Dict[str, Any]]:
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period=period)
            
            if hist.empty:
                return None
            
            return {
                "index": [str(i.date()) for i in hist.index],
                "open": hist["Open"].round(2).tolist(),
                "close": hist["Close"].round(2).tolist(),
                "high": hist["High"].round(2).tolist(),
                "low": hist["Low"].round(2).tolist(),
                "volume": [int(v) for v in hist["Volume"].fillna(0).tolist()],
                "source": "YahooFinance",
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            self.last_error = str(e)
            return None
    
    def get_fundamentals(self, ticker: str) -> Optional[Dict[str, Any]]:
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            
            # Add India-specific formatting
            if "marketCap" in info:
                info["marketCapFormatted"] = self._format_market_cap(info["marketCap"])
            
            info["source"] = "YahooFinance"
            info["timestamp"] = datetime.now().isoformat()
            
            return info
        except Exception as e:
            self.last_error = str(e)
            return None
    
    def get_news(self, ticker: str) -> Optional[list]:
        # Yahoo Finance news is handled by web scraper
        return None
    
    def _format_market_cap(self, market_cap: float) -> str:
        """Format market cap in Indian format."""
        if market_cap >= 1e12:
            return f"₹{market_cap/1e12:.2f}T"
        elif market_cap >= 1e9:
            return f"₹{market_cap/1e9:.2f}B"
        elif market_cap >= 1e6:
            return f"₹{market_cap/1e6:.2f}M"
        else:
            return f"₹{market_cap:,.0f}"

class AlphaVantageProvider(DataProvider):
    """Alpha Vantage provider - requires API key, enhanced data."""
    
    def __init__(self):
        super().__init__("AlphaVantage")
        self.priority = 2
        self.base_url = "https://www.alphavantage.co/query"
        self.api_key = key_manager.get_key("AlphaVantage", "api_key")
        if not self.api_key:
            self.enabled = False
    
    def get_stock_data(self, ticker: str, period: str = "6mo") -> Optional[Dict[str, Any]]:
        if not self.enabled or not self.api_key:
            return None
        
        try:
            # Convert period to Alpha Vantage format
            outputsize = "full" if period in ["1y", "2y"] else "compact"
            
            params = {
                "function": "TIME_SERIES_DAILY",
                "symbol": ticker,
                "outputsize": outputsize,
                "apikey": self.api_key
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            if "Time Series (Daily)" not in data:
                return None
            
            time_series = data["Time Series (Daily)"]
            
            # Convert to our format
            dates = sorted(time_series.keys(), reverse=True)
            
            return {
                "index": dates,
                "open": [float(time_series[date]["1. open"]) for date in dates],
                "close": [float(time_series[date]["4. close"]) for date in dates],
                "high": [float(time_series[date]["2. high"]) for date in dates],
                "low": [float(time_series[date]["3. low"]) for date in dates],
                "volume": [int(time_series[date]["5. volume"]) for date in dates],
                "source": "AlphaVantage",
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            self.last_error = str(e)
            return None
    
    def get_fundamentals(self, ticker: str) -> Optional[Dict[str, Any]]:
        if not self.enabled or not self.api_key:
            return None
        
        try:
            params = {
                "function": "OVERVIEW",
                "symbol": ticker,
                "apikey": self.api_key
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            if not data or "Symbol" not in data:
                return None
            
            # Add source and timestamp
            data["source"] = "AlphaVantage"
            data["timestamp"] = datetime.now().isoformat()
            
            return data
        except Exception as e:
            self.last_error = str(e)
            return None
    
    def get_news(self, ticker: str) -> Optional[list]:
        # Alpha Vantage news requires different endpoint
        return None

class ProviderManager:
    """Manages multiple data providers with fallback logic."""
    
    def __init__(self):
        self.providers = [
            YahooFinanceProvider(),
            AlphaVantageProvider()
        ]
        self.mode = "offline"  # offline, scraping, online
    
    def set_mode(self, mode: str):
        """Set the operating mode."""
        self.mode = mode
        
        # Enable/disable providers based on mode
        for provider in self.providers:
            if mode == "offline":
                provider.enabled = False
            elif mode == "scraping":
                # Only enable Yahoo Finance (works with cache)
                provider.enabled = (provider.name == "YahooFinance")
            elif mode == "online":
                # Enable all providers
                provider.enabled = True
    
    def get_stock_data(self, ticker: str, period: str = "6mo") -> Optional[Dict[str, Any]]:
        """Get stock data with provider fallback."""
        for provider in sorted(self.providers, key=lambda p: p.priority):
            if not provider.enabled:
                continue
            
            data = provider.get_stock_data(ticker, period)
            if data:
                data["provider"] = provider.name
                return data
        
        return None
    
    def get_fundamentals(self, ticker: str) -> Optional[Dict[str, Any]]:
        """Get fundamentals with provider fallback."""
        for provider in sorted(self.providers, key=lambda p: p.priority):
            if not provider.enabled:
                continue
            
            data = provider.get_fundamentals(ticker)
            if data:
                data["provider"] = provider.name
                return data
        
        return None
    
    def get_provider_status(self) -> Dict[str, Any]:
        """Get status of all providers."""
        return {
            "mode": self.mode,
            "providers": [
                {
                    "name": p.name,
                    "enabled": p.enabled,
                    "priority": p.priority,
                    "last_error": p.last_error
                }
                for p in self.providers
            ]
        }

# Global instance
provider_manager = ProviderManager()