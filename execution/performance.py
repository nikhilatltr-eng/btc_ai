from execution.paper_trader import get_closed_trades


def get_paper_stats():

    closed_trades = get_closed_trades()

    total_closed = len(closed_trades)

    wins = 0

    losses = 0

    total_pnl = 0

    for trade in closed_trades:

        # WIN
        if trade["status"] == "WIN":

            wins += 1

            pnl = abs(
                trade["take_profit"] - trade["entry"]
            )

            total_pnl += pnl

        # LOSS
        elif trade["status"] == "LOSS":

            losses += 1

            pnl = abs(
                trade["stop_loss"] - trade["entry"]
            )

            total_pnl -= pnl

    win_rate = 0

    if total_closed > 0:

        win_rate = round(
            (wins / total_closed) * 100,
            2
        )

    return {

        "total_paper_trades": total_closed,

        "wins": wins,

        "losses": losses,

        "win_rate": win_rate,

        "total_pnl": round(total_pnl, 2)
    }