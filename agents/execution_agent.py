from api.binance_client import get_btc_price


def calculate_trade_levels(signal):

    price = get_btc_price()

    if signal == "BUY":

        entry = price

        stop_loss = price - 300

        take_profit = price + 600

    elif signal == "SELL":

        entry = price

        stop_loss = price + 300

        take_profit = price - 600

    else:

        entry = price

        stop_loss = 0

        take_profit = 0

    return {

        "entry": round(entry, 2),

        "stop_loss": round(stop_loss, 2),

        "take_profit": round(take_profit, 2)
    }