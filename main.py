from fastapi import FastAPI
from agents.master_agent import master_decision
from agents.momentum_agent import analyze_momentum
from database.trade_logger import initialize_database
from bot_alerts.notifier import send_telegram_message
from bot_alerts.notifier import send_telegram_message
from execution.paper_trader import execute_paper_trade
from database.trades_history import initialize_trade_history

from api.dashboard_api import get_dashboard_data
from api.binance_client import (
    get_btc_price,
    get_ohlcv
)
from fastapi.middleware.cors import CORSMiddleware
from agents.trend_agent import analyze_trend

app = FastAPI()
initialize_database()
initialize_trade_history()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def home():

    return {
        "status": "running",
        "bot": "BTC AI BOT"
    }

@app.get("/btc-price")
async def btc_price():

    price = get_btc_price()

    return {
        "symbol": "BTCUSDT",
        "price": price
    }

@app.get("/candles")
async def candles():

    data = get_ohlcv()

    return {
        "symbol": "BTCUSDT",
        "timeframe": "5m",
        "candles": data
    }

@app.get("/trend")
async def trend():

    result = analyze_trend()

    return {
        "trend": result
    }
@app.get("/momentum")
async def momentum():

    result = analyze_momentum()

    return result
@app.get("/signal")
async def signal():

    result = master_decision()

    execute_paper_trade(result)

    return result
@app.get("/paper-trades")
async def paper_trades():

    from execution.paper_trader import get_paper_trades

    return get_paper_trades()
@app.get("/dashboard")
async def dashboard():

    data = get_dashboard_data()

    return data
@app.get("/signal")
async def signal():

    result = master_decision()

    if result["signal"] != "HOLD":

        message = f"""
🚨 BTC SIGNAL ALERT 🚨

Signal: {result['signal']}

Confidence: {result['confidence']}

Trend: {result['trend']}

RSI: {result['rsi']}

Entry: {result['entry']}

Stop Loss: {result['stop_loss']}

Take Profit: {result['take_profit']}
"""

        send_telegram_message(message)

    return result