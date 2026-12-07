# Random-entry baseline

Generated 2026-12-07T18:31:22+00:00. 27 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-1.122 | $-1.92 | 29.6 | 22.2 |
| Random: A_same_symbol_day | $-0.117 (5-95%: -2.091 to 1.915) | $-0.916 | 38.0 | 23.7 |
| Random: B_within_15_min | $1.263 (5-95%: -0.882 to 3.501) | $0.465 | 46.6 | 36.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.791
- B_within_15_min: p = 0.968

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 27 | $-1.122 | $-1.92 | 29.6 | 22.2 | - |
| +1 min | 27 | $-2.032 | $-2.83 | 25.9 | 14.8 | -0.909 (+/- 1.375) |
| +2 min | 25 | $-2.54 | $-3.331 | 20.0 | 12.0 | -1.283 (+/- 1.634) |
| +3 min | 24 | $-2.039 | $-2.83 | 25.0 | 16.7 | -0.396 (+/- 1.789) |
| +5 min | 23 | $-3.291 | $-4.105 | 13.0 | 13.0 | -1.133 (+/- 1.856) |
| +10 min | 21 | $-1.13 | $-1.936 | 23.8 | 23.8 | +0.704 (+/- 2.018) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

27 trades: avg gross $2.182, avg net $1.384, win 59.3%, target 33.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
