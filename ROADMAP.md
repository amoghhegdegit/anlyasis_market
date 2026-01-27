# Product Roadmap: AI-Powered Local Indian Stock Analysis System

This project follows a **branch-based development strategy** to build a professional, offline-first stock analysis terminal for the Indian market (NSE/BSE).

## 🌳 Branch Strategy

### ✅ Branch 1: `core-foundation` (Current Status: Active)
**Goal:** Stable base system
- [x] Local FastAPI backend
- [x] Local Next.js frontend
- [x] SQLite database storage
- [x] Ollama AI integration
- [x] Basic technical indicators
- [x] Manual stock search
- [ ] **Refinement:** NSE/BSE symbol normalization (e.g., auto-append `.NS`)
- [ ] **Refinement:** INR currency formatting

### 🚀 Branch 2: `india-market-intelligence`
**Goal:** India-specific depth
- [ ] Symbol normalization (NSE/BSE)
- [ ] Sector classification (Nifty IT, Bank Nifty, etc.)
- [ ] Corporate actions (Dividends, Splits)
- [ ] FII/DII activity tracking
- [ ] India-tuned AI prompts

### 📈 Branch 3: `advanced-analytics`
**Goal:** Smarter predictions
- [ ] Advanced indicators (RSI, MACD, Bollinger)
- [ ] ARIMA / Prophet forecasting
- [ ] Backtesting engine
- [ ] Confidence scoring

### 🧠 Branch 4: `ai-reasoning-engine`
**Goal:** Human-like insights
- [ ] "Why this stock?" reasoning
- [ ] Bull/Bear case generation
- [ ] Scenario analysis (Rate hikes, Inflation)
- [ ] Natural Language Q&A

### 🎨 Branch 5: `professional-ui-ux`
**Goal:** Premium user experience
- [ ] TradingView-style charts
- [ ] Dark/Light mode
- [ ] Keyboard shortcuts
- [ ] Comparison mode

### 🔔 Branch 6: `automation-alerts`
**Goal:** Proactive intelligence
- [ ] Local alerts engine
- [ ] Watchlist monitoring
- [ ] Volatility warnings

### 💾 Branch 7: `offline-first-optimization`
**Goal:** Robust offline usage
- [ ] Smart caching
- [ ] Data integrity checks
- [ ] Incremental updates

### 🕷️ Branch 8: `web-scraping-ingestion`
**Goal:** On-demand local scraping for Indian market data
- [x] Modular scraping architecture
- [x] Source-specific scrapers (NSE/BSE public pages)
- [x] Data normalization & caching
- [x] User-controlled execution
- [x] Rate limiting & politeness

### � Branch 9: `online-mode-integration`
**Goal:** Optional online mode with API providers
- [ ] Online provider architecture
- [ ] Secure API key storage
- [ ] API abstraction layer
- [ ] Mode-switching logic
- [ ] UI indicators & controls
- [ ] Fallback mechanisms

### 🌍 Branch 10: `future-expansion`

---
**Core Constraints:**
- Localhost only
- No external tracking/telemetry
- Offline-first architecture
