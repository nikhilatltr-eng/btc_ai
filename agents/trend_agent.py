import pandas as pd

from api.binance_client import get_ohlcv

from indicators.trend import calculate_ema

from indicators.momentum import calculate_rsi

from indicators.momentum import calculate_macd


def analyze_trend():

    # 5 MINUTE DATA
    candles_5m = get_ohlcv("5m")

    # 15 MINUTE DATA
    candles_15m = get_ohlcv("15m")

    df_5m = pd.DataFrame(
        candles_5m,
        columns=[
            "timestamp",
            "open",
            "high",
            "low",
            "close",
            "volume"
        ]
    )

    df_15m = pd.DataFrame(
        candles_15m,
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

        df_5m[col] = pd.to_numeric(df_5m[col])

        df_15m[col] = pd.to_numeric(df_15m[col])

    # EMA
    df_5m["ema20"] = calculate_ema(df_5m, 20)

    df_5m["ema50"] = calculate_ema(df_5m, 50)

    df_15m["ema20"] = calculate_ema(df_15m, 20)

    df_15m["ema50"] = calculate_ema(df_15m, 50)

    # RSI
    df_5m["rsi"] = calculate_rsi(df_5m)

    # MACD
    macd, signal, hist = calculate_macd(df_5m)

    df_5m["macd_hist"] = hist

    latest_5m = df_5m.iloc[-1]

    latest_15m = df_15m.iloc[-1]

    trend = "SIDEWAYS"

    # MULTI TIMEFRAME CONFIRMATION
    if (
        latest_5m["ema20"] > latest_5m["ema50"]
        and latest_15m["ema20"] > latest_15m["ema50"]
    ):

        trend = "BULLISH"

    elif (
        latest_5m["ema20"] < latest_5m["ema50"]
        and latest_15m["ema20"] < latest_15m["ema50"]
    ):

        trend = "BEARISH"

    momentum = "NEUTRAL"

    if (
        latest_5m["rsi"] > 55
        and latest_5m["macd_hist"] > 0
    ):

        momentum = "STRONG LONG"

    elif (
        latest_5m["rsi"] < 45
        and latest_5m["macd_hist"] < 0
    ):

        momentum = "STRONG SHORT"

    return {

        "trend": trend,

        "momentum": momentum,

        "rsi": round(float(latest_5m["rsi"]), 2),

        "macd_hist": round(float(latest_5m["macd_hist"]), 2)
    }