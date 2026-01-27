from .base import BaseScraper
from bs4 import BeautifulSoup
import json

class ScreenerScraper(BaseScraper):
    """
    Scraper for Screener.in (Excellent source for Indian fundamentals)
    Note: We only scrape public HTML data, no login required.
    """
    def __init__(self):
        super().__init__("Screener")
        self.base_url = "https://www.screener.in/company"

    def scrape_company(self, ticker):
        # Normalize ticker (remove .NS if present)
        clean_ticker = ticker.replace(".NS", "").replace(".BO", "")
        url = f"{self.base_url}/{clean_ticker}/"
        
        html = self.fetch_page(url)
        if not html:
            return None
            
        return self.parse(html)

    def parse(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        data = {}
        
        # 1. Company Name
        try:
            data['name'] = soup.find('h1').text.strip()
        except:
            data['name'] = "Unknown"

        # 2. About / Description
        try:
            about_section = soup.find('div', class_='about')
            if about_section:
                data['summary'] = about_section.find('p').text.strip()
        except:
            data['summary'] = ""

        # 3. Key Metrics (Market Cap, PE, etc.)
        try:
            ratios = soup.find('div', class_='company-ratios')
            if ratios:
                for item in ratios.find_all('li'):
                    name = item.find('span', class_='name').text.strip()
                    value = item.find('span', class_='number').text.strip()
                    data[name] = value
        except:
            pass

        # 4. Pros & Cons
        try:
            pros = soup.find('div', class_='pros')
            cons = soup.find('div', class_='cons')
            data['strengths'] = [li.text.strip() for li in pros.find_all('li')] if pros else []
            data['weaknesses'] = [li.text.strip() for li in cons.find_all('li')] if cons else []
        except:
            pass
            
        return data
