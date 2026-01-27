# AI Stock Analysis Platform - Local-First, Offline-First

A fully local, offline-first AI-powered stock analysis platform designed specifically for Indian markets (NSE & BSE). This application runs entirely on your personal computer with no cloud hosting, no background network activity, and all data processing happening locally.

## 🚀 Key Features

### Core Philosophy
- **Local-First**: All processing happens on your machine
- **Offline-First**: Works without internet connection
- **Privacy-First**: No data leaves your computer
- **India-Focused**: Optimized for NSE & BSE markets

### Operating Modes
1. **Offline Mode**: Uses only cached data, no network access
2. **Scraping Mode**: Local scraping of public websites (Screener.in, Yahoo Finance)
3. **Online Mode**: Optional API providers (Yahoo Finance, Alpha Vantage) with user-provided API keys

### Technical Stack
- **Backend**: FastAPI (Python)
- **Frontend**: Next.js (React + TypeScript)
- **Database**: SQLite
- **AI Engine**: Ollama (local LLM)
- **Data Sources**: Yahoo Finance, Screener.in, Alpha Vantage (optional)

## 📋 Prerequisites

- Python 3.8+
- Node.js 18+
- Ollama installed locally
- Git

## 🛠️ Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/ai-stock-analysis-platform.git
cd ai-stock-analysis-platform
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Install Node.js dependencies**
```bash
cd web
npm install
cd ..
```

4. **Install Ollama**
Download and install Ollama from [ollama.ai](https://ollama.ai)

5. **Pull a local AI model**
```bash
ollama pull llama3
```

## 🚀 Quick Start

1. **Start the application**
```bash
python start_local.py
```

2. **Open your browser**
Navigate to `http://localhost:3000`

3. **Analyze stocks**
- Search for Indian stocks (e.g., "RELIANCE", "TCS", "INFY")
- The system automatically normalizes tickers for NSE (.NS suffix)
- View technical analysis, AI insights, and forecasts

## 🔧 Configuration

### Settings
- **Operating Mode**: Choose between Offline, Scraping, or Online modes
- **AI Model**: Configure your preferred Ollama model
- **API Keys**: Add API keys for online providers (optional)

### Environment Variables
Create a `.env` file in the root directory:
```
# Optional: Configure default settings
DEFAULT_MARKET_SUFFIX=.NS
CURRENCY=INR
TIMEZONE=Asia/Kolkata
```

## 📊 Features

### Technical Analysis
- RSI (Relative Strength Index)
- MACD (Moving Average Convergence Divergence)
- Bollinger Bands
- Moving Averages

### AI-Powered Insights
- Bull/Bear case generation
- Scenario analysis
- Risk assessment
- Natural language Q&A

### Data Sources
- **Offline**: Cached historical data
- **Scraping**: Screener.in fundamentals, Yahoo Finance news
- **Online**: Yahoo Finance API, Alpha Vantage (with API key)

### Visualization
- Interactive charts with TradingView-style interface
- Sentiment analysis gauges
- Forecast predictions
- Technical indicators overlay

## 🔒 Privacy & Security

- **Local Processing**: All AI analysis happens locally using Ollama
- **Encrypted Storage**: API keys are encrypted using Fernet encryption
- **No Telemetry**: No usage tracking or data collection
- **User Control**: All network activity requires explicit user approval

## 🌟 Branch-Based Development

This project follows a branch-based development strategy:

1. **core-foundation**: Basic local analysis system ✅
2. **india-market-intelligence**: NSE/BSE specific features
3. **advanced-analytics**: Enhanced technical indicators
4. **ai-reasoning-engine**: Advanced AI insights
5. **professional-ui-ux**: TradingView-style interface
6. **automation-alerts**: Local alert system
7. **offline-first-optimization**: Enhanced caching
8. **web-scraping-ingestion**: Local scraping capabilities ✅
9. **online-mode-integration**: Optional API providers ✅
10. **future-expansion**: Paper trading and strategy builder

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This software is for educational and research purposes only. Always consult with qualified financial advisors before making investment decisions. Past performance does not guarantee future results.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) for local AI capabilities
- [Screener.in](https://screener.in) for Indian market data
- [Yahoo Finance](https://finance.yahoo.com) for market data
- [Alpha Vantage](https://www.alphavantage.co) for API services