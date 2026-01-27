import requests
from bs4 import BeautifulSoup
import time
import random
import logging
from app.config import Config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BaseScraper:
    def __init__(self, source_name):
        self.source_name = source_name
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        }
    
    def fetch_page(self, url, retries=3):
        """
        Fetch a page with retries and exponential backoff.
        """
        for i in range(retries):
            try:
                # Add random delay to be polite
                time.sleep(random.uniform(1, 3))
                
                response = requests.get(url, headers=self.headers, timeout=10)
                response.raise_for_status()
                return response.text
            except requests.RequestException as e:
                logger.warning(f"Attempt {i+1} failed for {url}: {e}")
                time.sleep(2 ** i)  # Exponential backoff
        
        logger.error(f"Failed to fetch {url} after {retries} attempts")
        return None

    def parse(self, html_content):
        """
        Override this method to parse specific data.
        """
        raise NotImplementedError("Parse method must be implemented by subclasses")

    def normalize_data(self, data):
        """
        Normalize scraped data into internal schema.
        """
        return data
