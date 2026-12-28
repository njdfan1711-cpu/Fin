# Random-entry baseline

Generated 2026-12-28T14:31:39+00:00. 19 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.231 | $-0.47 | 42.1 | 26.3 |
| Random: A_same_symbol_day | $0.3 (5-95%: -1.663 to 2.305) | $-0.41 | 44.9 | 11.9 |
| Random: B_within_15_min | $2.088 (5-95%: 0.068 to 4.106) | $1.383 | 54.1 | 28.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.523
- B_within_15_min: p = 0.934

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 19 | $0.231 | $-0.47 | 42.1 | 26.3 | - |
| +1 min | 18 | $-0.123 | $-0.792 | 38.9 | 22.2 | -0.401 (+/- 0.964) |
| +2 min | 18 | $-0.39 | $-1.059 | 38.9 | 16.7 | -0.668 (+/- 1.274) |
| +3 min | 16 | $-0.274 | $-0.893 | 31.2 | 18.8 | +0.487 (+/- 0.671) |
| +5 min | 14 | $-0.677 | $-1.296 | 42.9 | 7.1 | -0.132 (+/- 1.673) |
| +10 min | 12 | $0.559 | $0.006 | 41.7 | 16.7 | +2.814 (+/- 1.585) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

19 trades: avg gross $0.354, avg net $-0.347, win 42.1%, target 10.5%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
