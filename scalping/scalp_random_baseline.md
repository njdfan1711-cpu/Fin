# Random-entry baseline

Generated 2026-11-30T20:31:16+00:00. 26 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.077 | $-0.736 | 38.5 | 26.9 |
| Random: A_same_symbol_day | $0.246 (5-95%: -1.825 to 2.524) | $-0.414 | 40.6 | 26.6 |
| Random: B_within_15_min | $1.767 (5-95%: -0.214 to 3.652) | $1.108 | 51.2 | 37.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.574
- B_within_15_min: p = 0.938

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 26 | $-0.077 | $-0.736 | 38.5 | 26.9 | - |
| +1 min | 26 | $-0.739 | $-1.398 | 34.6 | 19.2 | -0.662 (+/- 0.609) |
| +2 min | 26 | $-0.802 | $-1.461 | 34.6 | 19.2 | -0.725 (+/- 0.698) |
| +3 min | 26 | $-1.04 | $-1.698 | 38.5 | 11.5 | -0.963 (+/- 1.163) |
| +5 min | 24 | $0.719 | $0.05 | 45.8 | 29.2 | +1.644 (+/- 1.623) |
| +10 min | 23 | $0.532 | $-0.147 | 39.1 | 30.4 | +1.256 (+/- 1.761) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

26 trades: avg gross $0.33, avg net $-0.329, win 42.3%, target 30.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
