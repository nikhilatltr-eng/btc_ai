from database.trades_history import save_trade

from bot_alerts.notifier import send_telegram_message

open_trades = []

closed_trades = []


def execute_paper_trade(signal):

    trade = {

        "signal": signal["signal"],

        "entry": signal["entry"],

        "stop_loss": signal["stop_loss"],

        "take_profit": signal["take_profit"],

        "confidence": signal["confidence"],

        "status": "OPEN"
    }

    open_trades.append(trade)

    save_trade(trade)

    return trade


def check_open_trades(current_price):

    global open_trades

    for trade in open_trades[:]:

        # BUY TRADE
        if trade["signal"] == "BUY":

            # TAKE PROFIT
            if current_price >= trade["take_profit"]:

                trade["status"] = "WIN"

                message = f"""
✅ TAKE PROFIT HIT

Signal: {trade['signal']}

Entry: {trade['entry']}

Take Profit: {trade['take_profit']}
"""

                send_telegram_message(message)

                closed_trades.append(trade)

                open_trades.remove(trade)

            # STOP LOSS
            elif current_price <= trade["stop_loss"]:

                trade["status"] = "LOSS"

                message = f"""
❌ STOP LOSS HIT

Signal: {trade['signal']}

Entry: {trade['entry']}

Stop Loss: {trade['stop_loss']}
"""

                send_telegram_message(message)

                closed_trades.append(trade)

                open_trades.remove(trade)

        # SELL TRADE
        elif trade["signal"] == "SELL":

            # TAKE PROFIT
            if current_price <= trade["take_profit"]:

                trade["status"] = "WIN"

                message = f"""
✅ TAKE PROFIT HIT

Signal: {trade['signal']}

Entry: {trade['entry']}

Take Profit: {trade['take_profit']}
"""

                send_telegram_message(message)

                closed_trades.append(trade)

                open_trades.remove(trade)

            # STOP LOSS
            elif current_price >= trade["stop_loss"]:

                trade["status"] = "LOSS"

                message = f"""
❌ STOP LOSS HIT

Signal: {trade['signal']}

Entry: {trade['entry']}

Stop Loss: {trade['stop_loss']}
"""

                send_telegram_message(message)

                closed_trades.append(trade)

                open_trades.remove(trade)


def get_paper_trades():

    return open_trades


def get_closed_trades():

    return closed_trades