import sqlite3
import pandas as pd

DB_NAME = "database/trades.db"

def get_trade_stats():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM trades",
        conn
    )

    conn.close()

    if len(df) == 0:

        return {
            "total_trades": 0
        }

    buy_count = len(df[df["signal"] == "BUY"])

    sell_count = len(df[df["signal"] == "SELL"])

    hold_count = len(df[df["signal"] == "HOLD"])

    average_confidence = round(
        df["confidence"].mean(),
        2
    )

    return {

        "total_trades": len(df),

        "buy_signals": buy_count,

        "sell_signals": sell_count,

        "hold_signals": hold_count,

        "average_confidence": average_confidence
    }