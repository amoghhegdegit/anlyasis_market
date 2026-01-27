from .base import BaseScraper
from bs4 import BeautifulSoup

class YahooFinanceScraper(BaseScraper):
    """
    Scraper for Yahoo Finance News (Public headlines)
    """
    def __init__(self):
        super().__init__("YahooNews")
        self.base_url = "https://finance.yahoo.com/quote"

    def scrape_news(self, ticker):
        # Ticker should have suffix for Yahoo (e.g., RELIANCE.NS)
        url = f"{self.base_url}/{ticker}/news"
        html = self.fetch_page(url)
        if not html:
            return []
            
        return self.parse_news(html)

    def parse_news(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        headlines = []
        
        # This selector is fragile and might need updates as Yahoo changes UI
        # Searching for common news containers
        for item in soup.find_all('h3'):
            text = item.text.strip()
            if len(text) > 20: # Filter out short garbage
                headlines.append(text)
                
        return headlines[:10] # Return top 10
