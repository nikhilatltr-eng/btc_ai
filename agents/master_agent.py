from agents.trend_agent import analyze_trend
from agents.risk_agent import analyze_risk
from agents.liquidity_agent import analyze_liquidity
from agents.sentiment_agent import analyze_sentiment
from agents.orderflow_agent import analyze_orderflow
from agents.divergence_agent import analyze_divergence
from agents.support_resistance_agent import analyze_support_resistance
from agents.liquidity_sweep_agent import analyze_liquidity_sweep
from agents.candlestick_agent import analyze_candles
from agents.regime_agent import analyze_market_regime
from agents.breakout_agent import analyze_breakout
from agents.execution_agent import calculate_trade_levels


def master_decision():

    trend_data = analyze_trend()

    risk = analyze_risk()

    liquidity = analyze_liquidity()

    sentiment = analyze_sentiment()

    orderflow = analyze_orderflow()

    divergence = analyze_divergence()

    support_resistance = analyze_support_resistance()

    breakout = analyze_breakout()

    candles = analyze_candles()
    regime = analyze_market_regime()
    liquidity_sweep = analyze_liquidity_sweep()
    # LIQUIDITY SWEEP ANALYSIS
    if liquidity_sweep["liquidity_sweep"] == "SELL_SIDE_SWEEP":

     score += 15

    elif liquidity_sweep["liquidity_sweep"] == "BUY_SIDE_SWEEP":

        score -= 15
    # MARKET REGIME ANALYSIS
    if regime["market_regime"] == "TRENDING":

        score += 10

    elif regime["market_regime"] == "CHOPPY":

     score -= 10

    # BASE SCORE
    score = 50

    # TREND ANALYSIS
    if trend_data["trend"] == "BULLISH":

        score += 25

    elif trend_data["trend"] == "BEARISH":

        score -= 25

    # MOMENTUM ANALYSIS
    if trend_data["momentum"] == "STRONG LONG":

        score += 20

    elif trend_data["momentum"] == "STRONG SHORT":

        score -= 20

    # RSI ANALYSIS
    if trend_data["rsi"] > 55:

        score += 10

    elif trend_data["rsi"] < 45:

        score -= 10

    # MACD ANALYSIS
    if trend_data["macd_hist"] > 0:

        score += 15

    else:

        score -= 15

    # LIQUIDITY ANALYSIS
    if liquidity["liquidity"] == "STRONG":

        score += 10

    elif liquidity["liquidity"] == "WEAK":

        score -= 10

    # SENTIMENT ANALYSIS
    if sentiment["sentiment"] == "BULLISH":

        score += 10

    elif sentiment["sentiment"] == "BEARISH":

        score -= 10

    # ORDERFLOW ANALYSIS
    if orderflow["pressure"] == "BULLISH":

        score += 15

    elif orderflow["pressure"] == "BEARISH":

        score -= 15

    # DIVERGENCE ANALYSIS
    if divergence["divergence"] == "BULLISH":

        score += 15

    elif divergence["divergence"] == "BEARISH":

        score -= 15

    # SUPPORT / RESISTANCE ANALYSIS
    if support_resistance["market_position"] == "NEAR_SUPPORT":

        score += 10

    elif support_resistance["market_position"] == "NEAR_RESISTANCE":

        score -= 10

    # BREAKOUT ANALYSIS
    if breakout["breakout"] == "BULLISH_BREAKOUT":

        score += 15

    elif breakout["breakout"] == "BEARISH_BREAKDOWN":

        score -= 15

    # CANDLESTICK ANALYSIS
    if candles["pattern"] == "BULLISH_ENGULFING":

        score += 10

    elif candles["pattern"] == "BEARISH_ENGULFING":

        score -= 10

    # RISK ANALYSIS
    if risk["risk"] == "LOW":

        score += 5

    elif risk["risk"] == "HIGH":

        score -= 5

    # LIMIT SCORE
    if score > 85:

        score = 85

    if score < 0:

        score = 0

    # FINAL SIGNAL
    final_signal = "HOLD"

    if score >= 70:

        final_signal = "BUY"

    elif score <= 30:

        final_signal = "SELL"

    trade_levels = calculate_trade_levels(final_signal)

    return {

        "signal": final_signal,

        "confidence": score,

        "trend": trend_data["trend"],

        "momentum": trend_data["momentum"],

        "rsi": round(trend_data["rsi"], 2),

        "macd_hist": round(trend_data["macd_hist"], 2),

        "risk": risk["risk"],

        "atr": round(risk["atr"], 2),

        "vwap": round(risk["vwap"], 2),

        "liquidity": liquidity["liquidity"],

        "volume_ratio": round(liquidity["volume_ratio"], 2),

        "sentiment": sentiment["sentiment"],

        "sentiment_score": sentiment["sentiment_score"],

        "orderflow": orderflow["pressure"],

        "imbalance": orderflow["imbalance"],

        "divergence": divergence["divergence"],

        "support": support_resistance["support"],

        "resistance": support_resistance["resistance"],

        "market_position": support_resistance["market_position"],

        "breakout": breakout["breakout"],

        "candlestick_pattern": candles["pattern"],
        "market_regime": regime["market_regime"],
        "liquidity_sweep": liquidity_sweep["liquidity_sweep"],

"previous_high": liquidity_sweep["previous_high"],

"previous_low": liquidity_sweep["previous_low"],

"ema_distance": regime["ema_distance"],

        "entry": trade_levels["entry"],

        "stop_loss": trade_levels["stop_loss"],

        "take_profit": trade_levels["take_profit"],

        "ai_score": score
    }