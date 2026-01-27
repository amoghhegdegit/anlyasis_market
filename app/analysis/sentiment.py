from textblob import TextBlob
import requests
from bs4 import BeautifulSoup

class SentimentAnalysis:
    @staticmethod
    def get_news_sentiment(ticker):
        """
        Scrape recent news headlines for the ticker and calculate sentiment.
        Note: This is a basic scraper and might break if site structure changes.
        """
        url = f"https://finance.yahoo.com/quote/{ticker}/news"
        headers = {'User-Agent': 'Mozilla/5.0'}
        
        try:
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # This selector is hypothetical and changes often on Yahoo Finance
            # Searching for standard headline classes
            headlines = []
            for item in soup.find_all('h3'):
                headlines.append(item.get_text())
            
            if not headlines:
                return {"Score": 0, "Summary": "No news found or scraping blocked."}

            polarity_sum = 0
            count = 0
            
            for h in headlines:
                blob = TextBlob(h)
                polarity_sum += blob.sentiment.polarity
                count += 1
            
            avg_polarity = polarity_sum / count if count > 0 else 0
            
            sentiment = "NEUTRAL"
            if avg_polarity > 0.1:
                sentiment = "POSITIVE"
            elif avg_polarity < -0.1:
                sentiment = "NEGATIVE"
                
            return {
                "Score": round(avg_polarity, 2),
                "Sentiment": sentiment,
                "Headline_Count": count,
                "Sample_Headlines": headlines[:3]
            }
            
        except Exception as e:
            return {"Score": 0, "Error": str(e)}
