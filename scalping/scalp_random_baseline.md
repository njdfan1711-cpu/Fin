# Random-entry baseline

Generated 2026-12-11T20:31:17+00:00. 27 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.539 | $-0.177 | 40.7 | 33.3 |
| Random: A_same_symbol_day | $-0.176 (5-95%: -2.185 to 2.031) | $-0.894 | 38.4 | 21.9 |
| Random: B_within_15_min | $3.113 (5-95%: 1.173 to 4.985) | $2.396 | 57.7 | 49.3 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.294
- B_within_15_min: p = 0.992

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 27 | $0.539 | $-0.177 | 40.7 | 33.3 | - |
| +1 min | 27 | $-0.481 | $-1.197 | 37.0 | 22.2 | -1.02 (+/- 1.108) |
| +2 min | 24 | $-1.079 | $-1.843 | 29.2 | 20.8 | -1.316 (+/- 1.323) |
| +3 min | 24 | $-0.411 | $-1.174 | 41.7 | 20.8 | -0.648 (+/- 1.782) |
| +5 min | 21 | $0.958 | $0.204 | 42.9 | 33.3 | +2.132 (+/- 2.297) |
| +10 min | 19 | $1.173 | $0.388 | 42.1 | 31.6 | +2.753 (+/- 2.226) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

27 trades: avg gross $-0.412, avg net $-1.128, win 37.0%, target 22.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
