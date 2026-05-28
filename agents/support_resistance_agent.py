import pandas as pd

from api.binance_client import get_ohlcv


def analyze_support_resistance():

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

    # SUPPORT
    support = df["low"].tail(50).min()

    # RESISTANCE
    resistance = df["high"].tail(50).max()

    current_price = df.iloc[-1]["close"]

    position = "MIDDLE"

    # NEAR SUPPORT
    if current_price <= support * 1.002:

        position = "NEAR_SUPPORT"

    # NEAR RESISTANCE
    elif current_price >= resistance * 0.998:

        position = "NEAR_RESISTANCE"

    return {

        "support": round(float(support), 2),

        "resistance": round(float(resistance), 2),

        "market_position": position
    }