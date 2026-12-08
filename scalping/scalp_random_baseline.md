# Random-entry baseline

Generated 2026-12-08T18:31:29+00:00. 25 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.405 | $-0.4 | 40.0 | 28.0 |
| Random: A_same_symbol_day | $-0.185 (5-95%: -2.377 to 2.009) | $-0.991 | 37.6 | 23.1 |
| Random: B_within_15_min | $1.995 (5-95%: -0.341 to 4.23) | $1.191 | 51.3 | 40.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.331
- B_within_15_min: p = 0.871

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 25 | $0.405 | $-0.4 | 40.0 | 28.0 | - |
| +1 min | 25 | $-0.468 | $-1.272 | 36.0 | 20.0 | -0.872 (+/- 1.487) |
| +2 min | 23 | $-1.052 | $-1.848 | 30.4 | 21.7 | -1.442 (+/- 1.773) |
| +3 min | 22 | $-0.469 | $-1.266 | 36.4 | 27.3 | -0.513 (+/- 1.95) |
| +5 min | 21 | $-1.64 | $-2.463 | 23.8 | 19.0 | -1.202 (+/- 2.035) |
| +10 min | 20 | $-0.961 | $-1.756 | 25.0 | 20.0 | -0.761 (+/- 2.005) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

25 trades: avg gross $0.635, avg net $-0.169, win 48.0%, target 28.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
