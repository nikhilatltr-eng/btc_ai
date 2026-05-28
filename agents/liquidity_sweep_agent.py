import pandas as pd

from api.binance_client import get_ohlcv


def analyze_liquidity_sweep():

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

    previous_high = df["high"].tail(20).max()

    previous_low = df["low"].tail(20).min()

    sweep = "NONE"

    # BUY SIDE LIQUIDITY SWEEP
    if (
        latest["high"] > previous_high
        and latest["close"] < previous_high
    ):

        sweep = "BUY_SIDE_SWEEP"

    # SELL SIDE LIQUIDITY SWEEP
    elif (
        latest["low"] < previous_low
        and latest["close"] > previous_low
    ):

        sweep = "SELL_SIDE_SWEEP"

    return {

        "liquidity_sweep": sweep,

        "previous_high": round(float(previous_high), 2),

        "previous_low": round(float(previous_low), 2)
    }