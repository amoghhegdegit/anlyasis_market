from .base import BaseScraper
from bs4 import BeautifulSoup

class MoneyControlScraper(BaseScraper):
    """
    Scraper for MoneyControl.com (Indian financial news)
    """
    def __init__(self):
        super().__init__("MoneyControl")
        self.base_url = "https://www.moneycontrol.com"

    def scrape_company_news(self, ticker):
        # MoneyControl uses company names in URLs, we'll try with ticker first
        url = f"{self.base_url}/india/stockpricequote/computers-software/tataconsultancyservices/TCS"
        
        # For now, we'll use a generic search approach
        search_url = f"{self.base_url}/news/tags/{ticker}.html"
        html = self.fetch_page(search_url)
        
        if not html:
            return []
            
        return self.parse_news(html)

    def parse_news(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        headlines = []
        
        # Look for news article links
        for link in soup.find_all('a', href=True):
            href = link.get('href', '')
            text = link.text.strip()
            
            if ('news' in href and len(text) > 20 and 
                not text.startswith('http') and 
                'moneycontrol' not in text.lower()):
                headlines.append(text)
                
        return headlines[:5]  # Return top 5
