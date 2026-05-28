import ta

def calculate_vwap(df):

    vwap = ta.volume.VolumeWeightedAveragePrice(
        high=df["high"],
        low=df["low"],
        close=df["close"],
        volume=df["volume"]
    )

    return vwap.volume_weighted_average_price()