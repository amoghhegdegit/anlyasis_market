def score_and_recommend(context):
    """
    Produce BUY/SHORT/HOLD/AVOID with confidence and risk.
    context keys:
      - tech_signal
      - fundamentals (dict with PEG_Ratio, PE_Ratio, Profit_Margin)
      - sentiment (Score)
      - prediction_trend (string with %)
    """
    tech = context.get("tech_signal", "NEUTRAL")
    fundamentals = context.get("fundamentals", {})
    sentiment = context.get("sentiment", {})
    trend = context.get("prediction_trend", "Neutral (0%)")

    score = 50  # base
    risk = "Medium"

    if tech == "BUY":
        score += 10
    elif tech == "SELL":
        score -= 10

    peg = fundamentals.get("PEG_Ratio")
    pe = fundamentals.get("PE_Ratio")
    pm = fundamentals.get("Profit_Margin")
    if peg and peg < 1:
        score += 8
    if pe and pe < 15:
        score += 5
    if pm and pm > 0.2:
        score += 5

    sent_score = sentiment.get("Score", 0)
    score += max(min(int(sent_score * 10), 5), -5)

    if "Bullish" in trend:
        score += 8
    elif "Bearish" in trend:
        score -= 8

    # Determine recommendation
    if score >= 70:
        rec = "BUY"
        confidence = score
        risk = "Low" if score >= 80 else "Medium"
    elif score <= 35:
        rec = "SHORT"
        confidence = 100 - score
        risk = "High"
    elif 35 < score < 55:
        rec = "HOLD"
        confidence = 55
    else:
        rec = "AVOID"
        confidence = 50
    return {"recommendation": rec, "confidence": int(confidence), "risk": risk, "score": int(score)}
