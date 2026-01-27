import os

class Config:
    # General Config
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(BASE_DIR, 'data_store')
    
    # Create data directory if it doesn't exist
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    # Database for caching
    DB_PATH = f"sqlite:///{os.path.join(DATA_DIR, 'market_data.db')}"

    # OLLAMA Config
    OLLAMA_BASE_URL = "http://localhost:11434"
    OLLAMA_MODEL = "llama3"  # or mistral, gemma, etc.

    # Data Source Config
    USE_API = True  # Default to True, can be toggled
    
    # Simulation/Backtest
    HISTORY_PERIOD = "2y"  # Fetch 2 years of history by default

    # Market Config (India First)
    DEFAULT_MARKET_SUFFIX = ".NS"  # Default to NSE
    CURRENCY = "INR"
    TIMEZONE = "Asia/Kolkata"
