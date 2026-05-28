import pandas as pd

from api.binance_client import get_ohlcv

from indicators.momentum import (
    calculate_rsi,
    calculate_macd
)

def analyze_momentum():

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

    df["close"] = df["close"].astype(float)

    # RSI
    df["rsi"] = calculate_rsi(df)

    # MACD
    (
        df["macd"],
        df["macd_signal"],
        df["macd_hist"]
    ) = calculate_macd(df)

    latest = df.iloc[-1]

    rsi = latest["rsi"]
    macd_hist = latest["macd_hist"]

    # STRONG LONG
    if rsi > 55 and macd_hist > 0:
        return {
            "signal": "STRONG LONG",
            "rsi": round(rsi, 2),
            "macd_hist": round(macd_hist, 2)
        }

    # STRONG SHORT
    elif rsi < 45 and macd_hist < 0:
        return {
            "signal": "STRONG SHORT",
            "rsi": round(rsi, 2),
            "macd_hist": round(macd_hist, 2)
        }

    return {
        "signal": "HOLD",
        "rsi": round(rsi, 2),
        "macd_hist": round(macd_hist, 2)
    }