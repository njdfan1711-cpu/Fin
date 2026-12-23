# Random-entry baseline

Generated 2026-12-23T16:31:11+00:00. 33 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.892 | $1.088 | 57.6 | 36.4 |
| Random: A_same_symbol_day | $0.186 (5-95%: -1.464 to 1.974) | $-0.625 | 41.9 | 18.3 |
| Random: B_within_15_min | $2.384 (5-95%: 0.663 to 4.11) | $1.577 | 54.5 | 39.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.059
- B_within_15_min: p = 0.664

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 33 | $1.892 | $1.088 | 57.6 | 36.4 | - |
| +1 min | 33 | $0.644 | $-0.161 | 45.5 | 27.3 | -1.248 (+/- 0.89) |
| +2 min | 33 | $0.505 | $-0.3 | 42.4 | 27.3 | -1.386 (+/- 1.164) |
| +3 min | 31 | $0.391 | $-0.396 | 38.7 | 29.0 | -1.068 (+/- 1.023) |
| +5 min | 27 | $-1.857 | $-2.682 | 29.6 | 11.1 | -3.764 (+/- 1.574) |
| +10 min | 26 | $0.032 | $-0.768 | 42.3 | 23.1 | -1.567 (+/- 1.644) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

33 trades: avg gross $-0.404, avg net $-1.207, win 33.3%, target 24.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
