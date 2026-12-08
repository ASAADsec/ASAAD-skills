---
name: trading-bot-live-review
description: Use when checking a live trading bot or MT5 EA on a VPS.
category: ops-verification
---

# Judge a live trading bot by its downstream heartbeat, not its service status

A `systemctl ... active` line proves only that the process runs. Confirm the bot does its job before calling it healthy.

- Heartbeat: count client requests (for example `/ea/events`) in the web access log, including rotated files (`zgrep -c`). Zero hits across all logs means no poll since the last hit. Report that date.
- Broker link: read the terminal's own log for login or authorization lines. An EA that fails with "symbol synchronization timeout" or is "removed" is not trading, even while the terminal process runs.
- Errors: count ERROR and Traceback lines in the service journal for 24h, then read the distinct messages before calling it healthy.
- SSH: "Host key verification failed" on a hostname usually means that exact string has no known_hosts entry. Check known_hosts for the string used before retargeting to an IP, and confirm the IP entry is the same host.
- Results: list the record's keys before summing. A missing `r` field makes every sum 0 without an error. Derive R = side x (exit_price - entry) / |entry - initial_stop| and say that spread and fees are not subtracted.
- Scope: read-only. Do not restart services, edit `.env`, or enable a live account without an explicit yes. End with what you did not check.
