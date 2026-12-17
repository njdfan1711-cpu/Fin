# Random-entry baseline

Generated 2026-12-17T15:31:21+00:00. 42 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.685 | $0.921 | 54.8 | 35.7 |
| Random: A_same_symbol_day | $-0.05 (5-95%: -1.675 to 1.618) | $-0.816 | 39.5 | 22.0 |
| Random: B_within_15_min | $2.691 (5-95%: 1.057 to 4.343) | $1.923 | 55.6 | 45.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.041
- B_within_15_min: p = 0.849

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 42 | $1.685 | $0.921 | 54.8 | 35.7 | - |
| +1 min | 41 | $0.018 | $-0.757 | 41.5 | 24.4 | -1.458 (+/- 0.671) |
| +2 min | 39 | $0.796 | $-0.001 | 46.2 | 30.8 | -0.379 (+/- 1.107) |
| +3 min | 39 | $0.53 | $-0.267 | 43.6 | 25.6 | -0.645 (+/- 1.208) |
| +5 min | 35 | $-1.55 | $-2.319 | 31.4 | 17.1 | -1.712 (+/- 1.504) |
| +10 min | 34 | $0.247 | $-0.521 | 44.1 | 23.5 | +0.149 (+/- 1.531) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

42 trades: avg gross $-0.814, avg net $-1.577, win 31.0%, target 28.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
