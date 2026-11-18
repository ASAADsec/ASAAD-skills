MIN_TRADES = 20
MIN_PROFIT_FACTOR = 1.1
TOP_N = 3

def is_robust(full: Stats, recent: Stats) -> bool:
    return (full.total_pct > 0 and recent.total_pct > 0 and full.trades >= MIN_TRADES
            and full.profit_factor >= MIN_PROFIT_FACTOR)