import sqlite3

DB_NAME = "trades.db"


def initialize_trade_history():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS trade_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        signal TEXT,
        entry REAL,
        stop_loss REAL,
        take_profit REAL,
        confidence REAL,
        status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()

    conn.close()


def save_trade(trade):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO trade_history (
        signal,
        entry,
        stop_loss,
        take_profit,
        confidence,
        status
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        trade["signal"],
        trade["entry"],
        trade["stop_loss"],
        trade["take_profit"],
        trade["confidence"],
        trade["status"]
    ))

    conn.commit()

    conn.close()