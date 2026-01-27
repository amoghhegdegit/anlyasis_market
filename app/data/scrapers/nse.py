from .base import BaseScraper
from bs4 import BeautifulSoup

class NSEScraper(BaseScraper):
    """
    Scraper for NSE India public pages
    """
    def __init__(self):
        super().__init__("NSE")
        self.base_url = "https://www.nseindia.com"

    def scrape_company_info(self, ticker):
        # NSE uses symbol in URL format
        symbol = ticker.replace(".NS", "")
        url = f"{self.base_url}/get-quotes/equity?symbol={symbol}"
        
        html = self.fetch_page(url)
        if not html:
            return None
            
        return self.parse_company_info(html)

    def parse_company_info(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        data = {}
        
        try:
            # Basic company info
            info_section = soup.find('div', {'id': 'companyInfo'})
            if info_section:
                # Extract sector, industry, etc.
                for row in info_section.find_all('tr'):
                    cells = row.find_all('td')
                    if len(cells) == 2:
                        key = cells[0].text.strip()
                        value = cells[1].text.strip()
                        data[key] = value
        except Exception as e:
            print(f"Error parsing NSE data: {e}")
            
        return data
