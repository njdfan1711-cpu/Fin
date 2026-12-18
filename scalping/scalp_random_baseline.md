# Random-entry baseline

Generated 2026-12-18T14:31:33+00:00. 32 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.59 | $-0.159 | 46.9 | 31.2 |
| Random: A_same_symbol_day | $-0.224 (5-95%: -2.026 to 1.638) | $-0.975 | 37.5 | 22.3 |
| Random: B_within_15_min | $1.212 (5-95%: -0.814 to 2.992) | $0.463 | 45.0 | 39.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.241
- B_within_15_min: p = 0.706

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 32 | $0.59 | $-0.159 | 46.9 | 31.2 | - |
| +1 min | 32 | $-0.872 | $-1.621 | 34.4 | 21.9 | -1.462 (+/- 0.871) |
| +2 min | 32 | $-0.942 | $-1.691 | 31.2 | 25.0 | -1.532 (+/- 1.293) |
| +3 min | 32 | $-1.321 | $-2.07 | 28.1 | 25.0 | -1.911 (+/- 1.471) |
| +5 min | 30 | $-2.802 | $-3.566 | 20.0 | 13.3 | -2.989 (+/- 1.505) |
| +10 min | 30 | $-0.668 | $-1.432 | 36.7 | 23.3 | -0.855 (+/- 1.527) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

32 trades: avg gross $0.602, avg net $-0.147, win 40.6%, target 37.5%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
