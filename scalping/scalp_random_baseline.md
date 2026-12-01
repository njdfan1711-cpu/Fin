# Random-entry baseline

Generated 2026-12-01T20:31:20+00:00. 30 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.266 | $-1.007 | 36.7 | 26.7 |
| Random: A_same_symbol_day | $0.096 (5-95%: -1.919 to 2.237) | $-0.646 | 39.2 | 26.8 |
| Random: B_within_15_min | $1.913 (5-95%: 0.086 to 3.646) | $1.172 | 51.5 | 39.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.609
- B_within_15_min: p = 0.97

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 30 | $-0.266 | $-1.007 | 36.7 | 26.7 | - |
| +1 min | 30 | $-0.84 | $-1.582 | 33.3 | 20.0 | -0.575 (+/- 0.94) |
| +2 min | 30 | $-0.353 | $-1.095 | 36.7 | 23.3 | -0.088 (+/- 0.825) |
| +3 min | 30 | $-0.56 | $-1.3 | 40.0 | 16.7 | -0.295 (+/- 1.156) |
| +5 min | 28 | $0.404 | $-0.351 | 42.9 | 28.6 | +1.41 (+/- 1.622) |
| +10 min | 26 | $0.441 | $-0.303 | 38.5 | 30.8 | +1.111 (+/- 1.556) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

30 trades: avg gross $0.5, avg net $-0.241, win 43.3%, target 33.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
