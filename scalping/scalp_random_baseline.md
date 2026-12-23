# Random-entry baseline

Generated 2026-12-23T19:31:24+00:00. 35 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.546 | $0.764 | 54.3 | 34.3 |
| Random: A_same_symbol_day | $0.12 (5-95%: -1.656 to 1.981) | $-0.67 | 41.1 | 19.7 |
| Random: B_within_15_min | $1.925 (5-95%: 0.163 to 3.641) | $1.141 | 50.9 | 36.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.099
- B_within_15_min: p = 0.652

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 35 | $1.546 | $0.764 | 54.3 | 34.3 | - |
| +1 min | 35 | $0.307 | $-0.476 | 42.9 | 25.7 | -1.239 (+/- 0.809) |
| +2 min | 35 | $0.35 | $-0.433 | 40.0 | 28.6 | -1.196 (+/- 0.932) |
| +3 min | 33 | $-0.208 | $-0.974 | 33.3 | 27.3 | -1.327 (+/- 0.947) |
| +5 min | 30 | $-1.953 | $-2.737 | 30.0 | 10.0 | -3.244 (+/- 1.467) |
| +10 min | 28 | $-0.397 | $-1.165 | 35.7 | 17.9 | -1.086 (+/- 1.57) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

35 trades: avg gross $-0.016, avg net $-0.798, win 37.1%, target 25.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
