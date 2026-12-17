# Random-entry baseline

Generated 2026-12-17T18:31:21+00:00. 38 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.544 | $0.788 | 52.6 | 36.8 |
| Random: A_same_symbol_day | $-0.146 (5-95%: -1.889 to 1.681) | $-0.906 | 38.1 | 23.1 |
| Random: B_within_15_min | $1.982 (5-95%: 0.309 to 3.816) | $1.224 | 50.1 | 44.5 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.067
- B_within_15_min: p = 0.649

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
