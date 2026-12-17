# Random-entry baseline

Generated 2026-12-17T16:31:18+00:00. 38 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.544 | $0.788 | 52.6 | 36.8 |
| Random: A_same_symbol_day | $-0.115 (5-95%: -1.864 to 1.584) | $-0.875 | 38.2 | 23.8 |
| Random: B_within_15_min | $1.992 (5-95%: 0.238 to 3.857) | $1.234 | 50.1 | 44.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.058
- B_within_15_min: p = 0.646

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 38 | $1.544 | $0.788 | 52.6 | 36.8 | - |
| +1 min | 38 | $-0.452 | $-1.208 | 39.5 | 23.7 | -1.996 (+/- 0.814) |
| +2 min | 36 | $-0.48 | $-1.258 | 36.1 | 27.8 | -1.702 (+/- 1.152) |
| +3 min | 36 | $-1.098 | $-1.875 | 33.3 | 22.2 | -2.319 (+/- 1.334) |
| +5 min | 32 | $-1.935 | $-2.72 | 25.0 | 18.8 | -2.247 (+/- 1.653) |
| +10 min | 32 | $0.102 | $-0.684 | 40.6 | 28.1 | -0.211 (+/- 1.637) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

38 trades: avg gross $-0.627, avg net $-1.384, win 31.6%, target 31.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
