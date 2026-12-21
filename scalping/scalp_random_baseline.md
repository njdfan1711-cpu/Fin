# Random-entry baseline

Generated 2026-12-21T18:31:36+00:00. 34 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.596 | $-0.149 | 47.1 | 29.4 |
| Random: A_same_symbol_day | $-0.029 (5-95%: -1.772 to 1.73) | $-0.774 | 40.7 | 18.8 |
| Random: B_within_15_min | $2.247 (5-95%: 0.471 to 4.066) | $1.503 | 53.8 | 40.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.274
- B_within_15_min: p = 0.932

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 34 | $0.596 | $-0.149 | 47.1 | 29.4 | - |
| +1 min | 34 | $-0.212 | $-0.957 | 38.2 | 23.5 | -0.808 (+/- 0.731) |
| +2 min | 34 | $0.619 | $-0.126 | 47.1 | 29.4 | +0.023 (+/- 1.304) |
| +3 min | 34 | $0.743 | $-0.001 | 44.1 | 32.4 | +0.148 (+/- 1.33) |
| +5 min | 32 | $-1.971 | $-2.72 | 28.1 | 12.5 | -2.453 (+/- 1.502) |
| +10 min | 32 | $-0.054 | $-0.803 | 40.6 | 21.9 | -0.536 (+/- 1.622) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

34 trades: avg gross $0.296, avg net $-0.449, win 38.2%, target 32.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
