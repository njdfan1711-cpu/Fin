# Random-entry baseline

Generated 2026-12-15T18:31:08+00:00. 38 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.412 | $0.65 | 50.0 | 34.2 |
| Random: A_same_symbol_day | $-0.394 (5-95%: -2.107 to 1.395) | $-1.159 | 36.8 | 21.9 |
| Random: B_within_15_min | $2.589 (5-95%: 0.918 to 4.294) | $1.823 | 54.6 | 45.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.048
- B_within_15_min: p = 0.866

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 38 | $1.412 | $0.65 | 50.0 | 34.2 | - |
| +1 min | 37 | $-0.458 | $-1.234 | 35.1 | 21.6 | -1.632 (+/- 0.725) |
| +2 min | 35 | $1.084 | $0.284 | 45.7 | 34.3 | +0.263 (+/- 1.293) |
| +3 min | 35 | $0.773 | $-0.027 | 45.7 | 28.6 | -0.048 (+/- 1.406) |
| +5 min | 31 | $-0.511 | $-1.279 | 38.7 | 22.6 | -0.142 (+/- 1.616) |
| +10 min | 30 | $-0.161 | $-0.928 | 36.7 | 20.0 | +0.298 (+/- 1.707) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

38 trades: avg gross $-0.383, avg net $-1.145, win 34.2%, target 31.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
