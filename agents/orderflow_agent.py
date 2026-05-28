from api.binance_client import exchange


def analyze_orderflow():

    orderbook = exchange.fetch_order_book("BTC/USDT", limit=20)

    bids = orderbook["bids"]

    asks = orderbook["asks"]

    total_bids = sum(bid[1] for bid in bids)

    total_asks = sum(ask[1] for ask in asks)

    imbalance = total_bids - total_asks

    pressure = "NEUTRAL"

    if imbalance > 5:

        pressure = "BULLISH"

    elif imbalance < -5:

        pressure = "BEARISH"

    return {

        "pressure": pressure,

        "imbalance": round(imbalance, 2),

        "bids": round(total_bids, 2),

        "asks": round(total_asks, 2)
    }


