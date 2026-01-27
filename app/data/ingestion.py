import yfinance as yf
import pandas as pd
from app.data.storage import DataStorage
from app.config import Config
import requests
from app.data.scrapers import scraping_manager
from app.data.providers import provider_manager

class DataIngestion:
    def __init__(self):
        self.storage = DataStorage()
        self.scraping_manager = scraping_manager
        self.provider_manager = provider_manager
        self.current_mode = "offline"  # offline, scraping, online
    
    def set_mode(self, mode: str):
        """Set the operating mode."""
        self.current_mode = mode
        self.provider_manager.set_mode(mode)
        print(f"Data ingestion mode set to: {mode}")
    
    def get_mode(self) -> str:
        """Get current operating mode."""
        return self.current_mode
    
    def check_internet(self):
        """Check internet connectivity based on current mode."""
        if self.current_mode == "offline":
            return False
        
        # Check settings first
        online_mode = self.storage.get_setting("online_mode")
        if online_mode and online_mode.lower() != 'true':
            return False

        try:
            requests.get("https://www.google.com", timeout=3)
            return True
        except requests.ConnectionError:
            return False

    def normalize_ticker(self, ticker):
        """
        Normalize ticker symbol for Indian markets.
        If no suffix is provided, default to NSE (.NS).
        """
        ticker = ticker.upper().strip()
        if "." in ticker:
            return ticker
        return f"{ticker}{Config.DEFAULT_MARKET_SUFFIX}"

    def get_stock_data(self, ticker):
        """
        Fetch stock data with mode-aware strategy.
        
        Strategy:
        1. Normalize ticker (e.g., RELIANCE -> RELIANCE.NS)
        2. Check current mode and internet
        3. If online: use provider manager with fallback
        4. If scraping: use Yahoo Finance with cache
        5. If offline: load from cache only
        """
        ticker = self.normalize_ticker(ticker)
        print(f"Fetching data for {ticker} in {self.current_mode} mode...")
        
        if self.current_mode == "online":
            # Try online providers first
            data = self.provider_manager.get_stock_data(ticker)
            if data:
                # Convert to pandas DataFrame for consistency
                df = pd.DataFrame(data)
                df.index = pd.to_datetime(data["index"])
                df = df[["open", "high", "low", "close", "volume"]]
                
                # Cache the data
                self.storage.save_stock_data(ticker, df)
                return df
            else:
                # Fallback to cache
                print("Online providers failed, falling back to cache...")
                return self.storage.load_stock_data(ticker)
        
        elif self.current_mode == "scraping":
            # Use Yahoo Finance with scraping
            if self.check_internet():
                try:
                    stock = yf.Ticker(ticker)
                    df = stock.history(period=Config.HISTORY_PERIOD)
                    
                    if not df.empty:
                        self.storage.save_stock_data(ticker, df)
                        return df
                except Exception as e:
                    print(f"Scraping failed: {e}, falling back to cache...")
            
            return self.storage.load_stock_data(ticker)
        
        else:  # offline
            print("Offline mode: Loading from cache only...")
            return self.storage.load_stock_data(ticker)

    def get_fundamentals(self, ticker):
        """Fetch fundamental info with mode-aware strategy."""
        ticker = self.normalize_ticker(ticker)
        
        if self.current_mode == "online":
            # Try online providers first
            data = self.provider_manager.get_fundamentals(ticker)
            if data:
                # Augment with scraping data
                if self.check_internet():
                    scraping_data = self.scraping_manager.scrape_company_data(ticker)
                    data.update(scraping_data)
                return data
            else:
                # Fallback to scraping only
                if self.check_internet():
                    return self.scraping_manager.scrape_company_data(ticker)
                return {}
        
        elif self.current_mode == "scraping":
            # Use scraping only
            if self.check_internet():
                return self.scraping_manager.scrape_company_data(ticker)
            return {}
        
        else:  # offline
            print("Offline mode: Fundamentals not available")
            return {}

    def get_news(self, ticker):
        """Fetch news with mode-aware strategy."""
        ticker = self.normalize_ticker(ticker)
        
        if self.current_mode in ["online", "scraping"]:
            if self.check_internet():
                return self.scraping_manager.scrape_company_data(ticker).get("news", [])
        
        return []
    
    def get_provider_status(self):
        """Get status of all data providers."""
        return self.provider_manager.get_provider_status()
    
    def get_scraping_status(self):
        """Get status of scraping sources."""
        return {
            "enabled_sources": self.scraping_manager.get_enabled_sources(),
            "current_mode": self.current_mode
        }