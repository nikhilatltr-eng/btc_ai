import pandas as pd

from api.binance_client import get_ohlcv


def analyze_candles():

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

    previous = df.iloc[-2]

    pattern = "NONE"

    # BULLISH ENGULFING
    if (
        previous["close"] < previous["open"]
        and latest["close"] > latest["open"]
        and latest["close"] > previous["open"]
        and latest["open"] < previous["close"]
    ):

        pattern = "BULLISH_ENGULFING"

    # BEARISH ENGULFING
    elif (
        previous["close"] > previous["open"]
        and latest["close"] < latest["open"]
        and latest["open"] > previous["close"]
        and latest["close"] < previous["open"]
    ):

        pattern = "BEARISH_ENGULFING"

    return {

        "pattern": pattern
    }