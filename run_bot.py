import time

from api.dashboard_api import get_dashboard_data

print("🚀 BTC AI BOT STARTED")

while True:

    try:

        data = get_dashboard_data()

        print(
            f"""
========================

BTC PRICE: {data['btc_price']}

SIGNAL: {data['signal']}

CONFIDENCE: {data['confidence']}

ENTRY: {data['entry']}

STOP LOSS: {data['stop_loss']}

TAKE PROFIT: {data['take_profit']}

========================
"""
        )

        time.sleep(30)

    except Exception as e:

        print("ERROR:", e)

        time.sleep(10)