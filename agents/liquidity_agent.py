import pandas as pd

from api.binance_client import get_ohlcv

from indicators.vwap import calculate_vwap

def analyze_liquidity():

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

    # VWAP
    df["vwap"] = calculate_vwap(df)

    latest = df.iloc[-1]

    current_volume = latest["volume"]

    average_volume = df["volume"].tail(50).mean()

    volume_ratio = current_volume / average_volume

    liquidity = "MODERATE"

    # STRONG LIQUIDITY
    if volume_ratio > 1.5:

        liquidity = "STRONG"

    # WEAK LIQUIDITY
    elif volume_ratio < 0.7:

        liquidity = "WEAK"

    market_position = "ABOVE VWAP"

    if latest["close"] < latest["vwap"]:

        market_position = "BELOW VWAP"

    return {

        "liquidity": liquidity,

        "volume_ratio": round(volume_ratio, 2),

        "current_volume": round(current_volume, 2),

        "average_volume": round(average_volume, 2),

        "market_position": market_position
    }