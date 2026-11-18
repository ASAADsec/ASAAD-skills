---
name: trading-signal-backtest
description: Use when backtesting a trading signal or indicator.
category: backtesting
---

# Judge a signal setting by robustness across windows, net of costs

A setting is only worth keeping if it stays profitable after costs across independent time windows and neighboring timeframes. One good row in one window is noise.

- Simulate the rule as it would have fired live: enter at the signal bar close, reverse on the opposite signal. A signal that a filter blocks still closes the open trade.
- Subtract a round-trip spread-plus-slippage cost from every trade, in price units per symbol. Small timeframes with many trades can lose entirely to cost, so report trades per day next to the result.
- A higher-timeframe filter may use only higher-timeframe bars that have already closed. Add a unit test for this look-ahead rule.
- Skip warmup bars until the indicator is stable.
- Run at least two windows (for example 90 and 180 days). If a setting wins one window and loses the other, reject it and say why.
- Report per row: trades, win %, profit factor, total %, points, max drawdown %, and max losing streak. Total return alone hides ruin risk.
- If you swept N variants, state N. The best row is selected in-sample, so prefer a setting that is consistently positive across neighbors over the single top row. Warn the user about this bias.
- Give a verdict per symbol. A setting can work on gold and fail on BTC, or the reverse.
- Name the data source and its rate limits, and say if a host is blocked from the local machine.
- If the local machine cannot reach the data host, run the same script from a host that can (for example the deployed server), and state where it ran.
- Fix the "robust" pass rule before running: minimum trades, minimum profit factor, and a positive total in every window. Apply it mechanically to every row, not by eye.
- Close with the caveat that past results do not guarantee future results, and recommend a demo account before real money.
