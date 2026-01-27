def simulate(context, scenario: dict):
    """
    Run simple scenario adjustments on prediction trend.
    scenario keys:
      - interest_rate_delta (bps)
      - earnings_surprise (pct)
    """
    base_score = 0
    trend = context.get("prediction_trend", "Neutral (0%)")
    if "Bullish" in trend:
        base_score = 10
    elif "Bearish" in trend:
        base_score = -10

    ir = scenario.get("interest_rate_delta", 0)
    surprise = scenario.get("earnings_surprise", 0)

    # Penalize higher rates
    adj = base_score - (ir / 25)  # every +25bps subtract ~1
    # Reward positive earnings surprise
    adj += surprise / 2

    if adj >= 8:
        result = "Bullish"
    elif adj <= -8:
        result = "Bearish"
    else:
        result = "Neutral"
    return {"score": round(adj, 2), "scenario_result": result}
