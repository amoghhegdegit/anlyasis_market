from .base import BaseScraper
from .screener import ScreenerScraper
from .yahoo import YahooFinanceScraper
from .moneycontrol import MoneyControlScraper
from .nse import NSEScraper

class ScrapingManager:
    """Manages all scraping sources with fallback logic."""
    
    def __init__(self):
        self.scrapers = {
            "screener": ScreenerScraper(),
            "yahoo": YahooFinanceScraper(),
            "moneycontrol": MoneyControlScraper(),
            "nse": NSEScraper()
        }
        self.enabled_sources = ["screener", "yahoo"]  # Default enabled
    
    def scrape_company_data(self, ticker: str) -> dict:
        """
        Scrape company data from multiple sources with fallback.
        Returns combined data from all successful scrapes.
        """
        combined_data = {}
        
        for source in self.enabled_sources:
            if source not in self.scrapers:
                continue
                
            scraper = self.scrapers[source]
            try:
                if source == "screener":
                    data = scraper.scrape_company(ticker)
                elif source == "yahoo":
                    data = {"news": scraper.scrape_news(ticker)}
                elif source == "moneycontrol":
                    data = {"news": scraper.scrape_company_news(ticker)}
                elif source == "nse":
                    data = scraper.scrape_company_info(ticker)
                
                if data:
                    # Merge data, with later sources taking precedence
                    combined_data.update(data)
                    combined_data["_sources"] = combined_data.get("_sources", []) + [source]
                    
            except Exception as e:
                print(f"Scraping failed for {source}: {e}")
                continue
        
        return combined_data
    
    def enable_source(self, source: str):
        """Enable a scraping source."""
        if source in self.scrapers and source not in self.enabled_sources:
            self.enabled_sources.append(source)
    
    def disable_source(self, source: str):
        """Disable a scraping source."""
        if source in self.enabled_sources:
            self.enabled_sources.remove(source)
    
    def get_enabled_sources(self) -> list:
        """Get list of enabled scraping sources."""
        return self.enabled_sources.copy()

# Global instance
scraping_manager = ScrapingManager()