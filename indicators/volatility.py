import ta

def calculate_atr(df):

    atr = ta.volatility.AverageTrueRange(
        high=df["high"],
        low=df["low"],
        close=df["close"],
        window=14
    )

    return atr.average_true_range()