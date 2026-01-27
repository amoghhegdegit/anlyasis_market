import pandas as pd
from sqlalchemy import create_engine, text
from app.config import Config
import os

class DataStorage:
    def __init__(self):
        self.engine = create_engine(Config.DB_PATH)
        self._init_tables()

    def save_stock_data(self, ticker, df):
        """Save dataframe to SQLite."""
        try:
            # Add ticker column if not exists, though usually we store by table name
            df.to_sql(f"stock_{ticker}", self.engine, if_exists='replace', index=True)
            print(f"Data for {ticker} saved to cache.")
        except Exception as e:
            print(f"Error saving data for {ticker}: {e}")

    def load_stock_data(self, ticker):
        """Load dataframe from SQLite."""
        try:
            query = f"SELECT * FROM stock_{ticker}"
            df = pd.read_sql(query, self.engine, index_col='Date')
            df.index = pd.to_datetime(df.index)
            print(f"Data for {ticker} loaded from cache.")
            return df
        except Exception:
            # Table might not exist
            return None

    def save_metadata(self, ticker, data):
        """Save metadata (fundamentals) as a separate table or JSON."""
        # For simplicity, using a simple key-value store table or similar
        # Here just a placeholder or simple file save
        pass

    # --- Watchlist & Alerts ---
    def _init_tables(self):
        with self.engine.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS watchlist (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticker TEXT UNIQUE NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                );
            """))
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticker TEXT NOT NULL,
                    type TEXT NOT NULL, -- e.g., 'trend_reversal','sentiment_shift'
                    threshold REAL,
                    active INTEGER DEFAULT 1,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                );
            """))
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT
                );
            """))
            # Default settings if not exist
            conn.execute(text("INSERT OR IGNORE INTO settings (key, value) VALUES ('online_mode', 'false')"))
            conn.execute(text("INSERT OR IGNORE INTO settings (key, value) VALUES ('ollama_model', 'llama3')"))

    def get_setting(self, key):
        with self.engine.connect() as conn:
            result = conn.execute(text("SELECT value FROM settings WHERE key = :k"), {"k": key}).fetchone()
            return result[0] if result else None

    def set_setting(self, key, value):
        with self.engine.begin() as conn:
            conn.execute(text("INSERT OR REPLACE INTO settings (key, value) VALUES (:k, :v)"), {"k": key, "v": str(value)})

    def add_to_watchlist(self, ticker):
        with self.engine.begin() as conn:
            conn.execute(text("INSERT OR IGNORE INTO watchlist (ticker) VALUES (:t)"), {"t": ticker.upper()})

    def remove_from_watchlist(self, ticker):
        with self.engine.begin() as conn:
            conn.execute(text("DELETE FROM watchlist WHERE ticker = :t"), {"t": ticker.upper()})

    def get_watchlist(self):
        return pd.read_sql("SELECT ticker, created_at FROM watchlist ORDER BY created_at DESC", self.engine).to_dict("records")

    def add_alert(self, ticker, type_, threshold=None):
        with self.engine.begin() as conn:
            conn.execute(
                text("INSERT INTO alerts (ticker, type, threshold, active) VALUES (:t,:tp,:th,1)"),
                {"t": ticker.upper(), "tp": type_, "th": threshold}
            )

    def get_alerts(self, ticker=None):
        if ticker:
            return pd.read_sql("SELECT * FROM alerts WHERE ticker = ?", self.engine, params=[ticker.upper()]).to_dict("records")
        return pd.read_sql("SELECT * FROM alerts", self.engine).to_dict("records")
