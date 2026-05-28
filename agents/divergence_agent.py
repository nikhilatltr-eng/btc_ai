import pandas as pd

from api.binance_client import get_ohlcv

from indicators.momentum import calculate_rsi


def analyze_divergence():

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

        df[col] = pd.to_numeric(df[col])

    # RSI
    df["rsi"] = calculate_rsi(df)

    # LAST 2 SWING LOWS
    low1 = df["low"].iloc[-5]

    low2 = df["low"].iloc[-1]

    rsi1 = df["rsi"].iloc[-5]

    rsi2 = df["rsi"].iloc[-1]

    bullish_divergence = False

    bearish_divergence = False

    # BULLISH DIVERGENCE
    if low2 < low1 and rsi2 > rsi1:

        bullish_divergence = True

    # LAST 2 SWING HIGHS
    high1 = df["high"].iloc[-5]

    high2 = df["high"].iloc[-1]

    # BEARISH DIVERGENCE
    if high2 > high1 and rsi2 < rsi1:

        bearish_divergence = True

    signal = "NONE"

    if bullish_divergence:

        signal = "BULLISH"

    elif bearish_divergence:

        signal = "BEARISH"

    return {

        "divergence": signal,

        "bullish_divergence": bullish_divergence,

        "bearish_divergence": bearish_divergence,

        "rsi": round(float(rsi2), 2)
    }