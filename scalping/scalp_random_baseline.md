# Random-entry baseline

Generated 2026-12-22T14:31:37+00:00. 29 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.299 | $0.501 | 51.7 | 34.5 |
| Random: A_same_symbol_day | $0.005 (5-95%: -1.912 to 1.946) | $-0.802 | 39.8 | 21.0 |
| Random: B_within_15_min | $1.265 (5-95%: -0.773 to 3.35) | $0.464 | 46.1 | 37.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.138
- B_within_15_min: p = 0.495

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 29 | $1.299 | $0.501 | 51.7 | 34.5 | - |
| +1 min | 29 | $0.162 | $-0.637 | 41.4 | 27.6 | -1.137 (+/- 0.814) |
| +2 min | 29 | $-0.276 | $-1.075 | 34.5 | 27.6 | -1.575 (+/- 1.092) |
| +3 min | 27 | $-1.003 | $-1.782 | 29.6 | 25.9 | -1.762 (+/- 1.105) |
| +5 min | 26 | $-2.688 | $-3.478 | 23.1 | 7.7 | -3.37 (+/- 1.557) |
| +10 min | 25 | $-1.384 | $-2.185 | 32.0 | 16.0 | -1.712 (+/- 1.689) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

29 trades: avg gross $0.213, avg net $-0.585, win 37.9%, target 31.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
