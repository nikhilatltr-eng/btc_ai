import sqlite3
from datetime import datetime

DB_NAME = "database/trades.db"

def initialize_database():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS trades (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            btc_price REAL,

            signal TEXT,

            confidence INTEGER,

            trend TEXT,

            risk TEXT,

            liquidity TEXT,

            sentiment TEXT

        )

    """)

    conn.commit()

    conn.close()

def log_trade(data):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO trades (

            timestamp,
            btc_price,
            signal,
            confidence,
            trend,
            risk,
            liquidity,
            sentiment

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        data["btc_price"],

        data["signal"],

        data["confidence"],

        data["trend"],

        data["risk"],

        data["liquidity"],

        data["sentiment"]

    ))

    conn.commit()

    conn.close()