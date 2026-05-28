import ccxt

exchange = ccxt.binance({
    "enableRateLimit": True,
    "options": {
        "defaultType": "future"
    }
})

def get_btc_price():
    ticker = exchange.fetch_ticker("BTC/USDT")
    return ticker["last"]

def get_ohlcv(timeframe="5m"):

    candles = exchange.fetch_ohlcv(
        "BTC/USDT",
        timeframe=timeframe,
        limit=200
    )

    return candles