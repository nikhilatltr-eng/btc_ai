from agents.master_agent import master_decision

from execution.performance import get_paper_stats

from api.binance_client import get_btc_price

from execution.paper_trader import (
    get_paper_trades,
    execute_paper_trade,
    check_open_trades,
    get_closed_trades
)

from execution.cooldown import can_take_trade

from bot_alerts.notifier import send_telegram_message

from database.trade_logger import log_trade

from database.analytics import get_trade_stats


def get_dashboard_data():

    signal = master_decision()

    btc_price = get_btc_price()

    # CHECK OPEN TRADES
    check_open_trades(btc_price)

    # EXECUTE NEW TRADE WITH COOLDOWN
    if (
        signal["signal"] in ["BUY", "SELL"]
        and can_take_trade()
    ):

        execute_paper_trade(signal)

        message = f"""
🚨 BTC TRADE EXECUTED 🚨

Signal: {signal['signal']}

Confidence: {signal['confidence']}

Entry: {signal['entry']}

Stop Loss: {signal['stop_loss']}

Take Profit: {signal['take_profit']}
"""

        send_telegram_message(message)

    dashboard_data = {

        "btc_price": btc_price,

        "signal": signal["signal"],

        "confidence": signal["confidence"],

        "trend": signal["trend"],

        "momentum": signal["momentum"],

        "rsi": signal["rsi"],

        "macd_hist": signal["macd_hist"],

        "risk": signal["risk"],

        "liquidity": signal["liquidity"],

        "sentiment": signal["sentiment"],

        "orderflow": signal["orderflow"],

        "imbalance": signal["imbalance"],

        "divergence": signal["divergence"],

        "entry": signal["entry"],

        "stop_loss": signal["stop_loss"],

        "take_profit": signal["take_profit"],

        "status": "RUNNING",

        "pair": "BTCUSDT",

        "timeframe": "5m"
    }

    log_trade(dashboard_data)

    stats = get_trade_stats()

    paper_stats = get_paper_stats()

    dashboard_data["analytics"] = stats

    dashboard_data["paper_trading"] = paper_stats

    dashboard_data["open_trades"] = get_paper_trades()

    dashboard_data["closed_trades"] = get_closed_trades()

    return dashboard_data