# Random-entry baseline

Generated 2026-12-07T15:31:10+00:00. 25 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-1.393 | $-2.218 | 28.0 | 20.0 |
| Random: A_same_symbol_day | $-0.181 (5-95%: -2.314 to 1.908) | $-1.007 | 37.8 | 22.6 |
| Random: B_within_15_min | $1.183 (5-95%: -0.938 to 3.248) | $0.358 | 46.2 | 35.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.833
- B_within_15_min: p = 0.98

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 25 | $-1.393 | $-2.218 | 28.0 | 20.0 | - |
| +1 min | 25 | $-1.742 | $-2.567 | 28.0 | 16.0 | -0.349 (+/- 1.351) |
| +2 min | 23 | $-2.932 | $-3.751 | 17.4 | 8.7 | -1.368 (+/- 1.485) |
| +3 min | 22 | $-2.403 | $-3.224 | 22.7 | 13.6 | -0.405 (+/- 1.667) |
| +5 min | 21 | $-3.791 | $-4.639 | 9.5 | 9.5 | -1.213 (+/- 1.731) |
| +10 min | 19 | $-1.456 | $-2.298 | 21.1 | 21.1 | +0.809 (+/- 1.893) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

25 trades: avg gross $2.197, avg net $1.372, win 60.0%, target 32.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
