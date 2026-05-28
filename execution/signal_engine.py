import time
from bot_alerts.notifier import send_telegram_message
from agents.master_agent import master_decision

def run_signal_loop():

    while True:

        try:

            signal = master_decision()

            print("\n==============================")
            print(" BTC AI SIGNAL ENGINE ")
            print("==============================")

            print(f"Signal      : {signal['signal']}")
            print(f"Confidence  : {signal['confidence']}%")
            print(f"Trend       : {signal['trend']}")
            print(f"Momentum    : {signal['momentum']}")
            print(f"RSI         : {signal['rsi']}")
            print(f"MACD HIST   : {signal['macd_hist']}")

            print("==============================")

            time.sleep(5)

        except Exception as e:

            print("ERROR:", e)

            time.sleep(5)