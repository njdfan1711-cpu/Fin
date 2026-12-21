# Random-entry baseline

Generated 2026-12-21T15:31:36+00:00. 31 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.279 | $0.534 | 51.6 | 35.5 |
| Random: A_same_symbol_day | $0.008 (5-95%: -1.854 to 2.023) | $-0.74 | 39.4 | 22.3 |
| Random: B_within_15_min | $1.858 (5-95%: -0.243 to 3.916) | $1.113 | 50.0 | 41.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.142
- B_within_15_min: p = 0.684

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 31 | $1.279 | $0.534 | 51.6 | 35.5 | - |
| +1 min | 31 | $-0.23 | $-0.975 | 38.7 | 25.8 | -1.509 (+/- 0.899) |
| +2 min | 31 | $-0.302 | $-1.048 | 35.5 | 29.0 | -1.582 (+/- 1.334) |
| +3 min | 31 | $-0.694 | $-1.439 | 32.3 | 29.0 | -1.973 (+/- 1.518) |
| +5 min | 29 | $-2.046 | $-2.806 | 27.6 | 13.8 | -2.957 (+/- 1.623) |
| +10 min | 28 | $0.268 | $-0.501 | 42.9 | 28.6 | -0.335 (+/- 1.749) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

31 trades: avg gross $0.084, avg net $-0.661, win 38.7%, target 32.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
