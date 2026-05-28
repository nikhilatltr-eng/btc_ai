import pandas as pd

from api.binance_client import get_ohlcv

from indicators.trend import calculate_ema
from indicators.momentum import calculate_rsi
from indicators.momentum import calculate_macd

def analyze_sentiment():

    candles = get_ohlcv()

    df = pd.DataFrame(
        candles,
        columns=[
            "timestamp",
            "open",
            "high",
            "low",
            "close",
            "volume"
        ]
    )

    numeric_columns = [
        "open",
        "high",
        "low",
        "close",
        "volume"
    ]

    for col in numeric_columns:
        df[col] = df[col].astype(float)

    # EMA20
    df["ema20"] = calculate_ema(df, 20)

    # EMA50
    df["ema50"] = calculate_ema(df, 50)

    # RSI
    df["rsi"] = calculate_rsi(df)

    # MACD
    macd, signal, hist = calculate_macd(df)

    df["macd_hist"] = hist

    latest = df.iloc[-1]

    score = 0

    # EMA TREND
    if latest["ema20"] > latest["ema50"]:

        score += 30

    else:

        score -= 30

    # RSI BIAS
    if latest["rsi"] > 55:

        score += 25

    elif latest["rsi"] < 45:

        score -= 25

    # MACD PRESSURE
    if latest["macd_hist"] > 0:

        score += 25

    else:

        score -= 25

    # CANDLE PRESSURE
    if latest["close"] > latest["open"]:

        score += 20

    else:

        score -= 20

    sentiment = "NEUTRAL"

    if score >= 40:

        sentiment = "BULLISH"

    elif score <= -40:

        sentiment = "BEARISH"

    return {

        "sentiment": sentiment,

        "sentiment_score": score
    }