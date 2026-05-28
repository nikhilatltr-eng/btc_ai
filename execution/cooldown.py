import time

last_trade_time = 0

COOLDOWN_SECONDS = 300

def can_take_trade():

    global last_trade_time

    current_time = time.time()

    if current_time - last_trade_time >= COOLDOWN_SECONDS:

        last_trade_time = current_time

        return True

    return False