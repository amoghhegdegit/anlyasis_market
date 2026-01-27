def risk_disclosure(context):
    """
    Generate risk disclosure and warnings based on volatility, sentiment, and fundamentals.
    """
    fundamentals = context.get("fundamentals", {})
    sentiment = context.get("sentiment", {})
    tech_signal = context.get("tech_signal", "NEUTRAL")
    disclosure = []

    if fundamentals.get("Debt_to_Equity") and fundamentals["Debt_to_Equity"] > 100:
        disclosure.append("High leverage risk: Debt-to-Equity above 100% may increase insolvency risk.")
    if fundamentals.get("Revenue_Growth") and fundamentals["Revenue_Growth"] < 0:
        disclosure.append("Negative revenue growth trend raises earnings risk.")
    if sentiment.get("Sentiment") == "NEGATIVE":
        disclosure.append("Negative news sentiment may trigger short-term drawdowns.")
    if "SELL" in tech_signal:
        disclosure.append("Technical indicators suggest downside momentum.")

    disclosure.append("Black-swan risks: macro shocks, regulatory actions, and geopolitics may invalidate forecasts.")
    return disclosure
