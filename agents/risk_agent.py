import pandas as pd

from api.binance_client import get_ohlcv

from indicators.volatility import calculate_atr
from indicators.vwap import calculate_vwap

def analyze_risk():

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

    # ATR
    df["atr"] = calculate_atr(df)

    # VWAP
    df["vwap"] = calculate_vwap(df)

    latest = df.iloc[-1]

    atr = latest["atr"]
    close = latest["close"]
    vwap = latest["vwap"]

    risk = "MEDIUM"

    # HIGH RISK
    if atr > 250:

        risk = "HIGH"

    # LOW RISK
    elif atr < 80:

        risk = "LOW"

    market_position = "ABOVE VWAP"

    if close < vwap:

        market_position = "BELOW VWAP"

    return {

        "risk": risk,

        "atr": round(atr, 2),

        "vwap": round(vwap, 2),

        "market_position": market_position
    }