import pandas as pd

from api.binance_client import get_ohlcv

from indicators.trend import calculate_ema


def analyze_market_regime():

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

    # EMA
    df["ema20"] = calculate_ema(df, 20)

    df["ema50"] = calculate_ema(df, 50)

    latest = df.iloc[-1]

    ema_distance = abs(
        latest["ema20"] - latest["ema50"]
    )

    regime = "RANGING"

    # TRENDING MARKET
    if ema_distance > 150:

        regime = "TRENDING"

    # CHOPPY MARKET
    elif ema_distance < 50:

        regime = "CHOPPY"

    return {

        "market_regime": regime,

        "ema_distance": round(float(ema_distance), 2)
    }