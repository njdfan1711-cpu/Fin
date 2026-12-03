# Random-entry baseline

Generated 2026-12-03T17:31:09+00:00. 26 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.482 | $-1.272 | 34.6 | 26.9 |
| Random: A_same_symbol_day | $0.08 (5-95%: -2.024 to 2.341) | $-0.711 | 39.5 | 24.9 |
| Random: B_within_15_min | $2.079 (5-95%: -0.047 to 4.18) | $1.289 | 51.5 | 41.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.651
- B_within_15_min: p = 0.974

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 26 | $-0.482 | $-1.272 | 34.6 | 26.9 | - |
| +1 min | 26 | $-1.452 | $-2.242 | 30.8 | 19.2 | -0.97 (+/- 1.425) |
| +2 min | 26 | $-1.27 | $-2.06 | 26.9 | 19.2 | -0.787 (+/- 1.148) |
| +3 min | 26 | $-0.832 | $-1.62 | 34.6 | 23.1 | -0.349 (+/- 1.332) |
| +5 min | 26 | $-1.704 | $-2.493 | 26.9 | 19.2 | -1.222 (+/- 1.702) |
| +10 min | 23 | $0.329 | $-0.446 | 34.8 | 34.8 | +0.135 (+/- 1.955) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

26 trades: avg gross $1.351, avg net $0.562, win 50.0%, target 34.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
