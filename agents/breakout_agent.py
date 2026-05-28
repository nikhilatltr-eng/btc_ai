import pandas as pd

from api.binance_client import get_ohlcv


def analyze_breakout():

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

    latest = df.iloc[-1]

    resistance = df["high"].tail(20).max()

    support = df["low"].tail(20).min()

    breakout = "NONE"

    # BULLISH BREAKOUT
    if latest["close"] > resistance * 0.999:

        breakout = "BULLISH_BREAKOUT"

    # BEARISH BREAKDOWN
    elif latest["close"] < support * 1.001:

        breakout = "BEARISH_BREAKDOWN"

    return {

        "breakout": breakout,

        "support": round(float(support), 2),

        "resistance": round(float(resistance), 2)
    }
