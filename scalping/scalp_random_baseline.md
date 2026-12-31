# Random-entry baseline

Generated 2026-12-31T20:31:00+00:00. 19 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.438 | $-1.172 | 42.1 | 15.8 |
| Random: A_same_symbol_day | $-0.061 (5-95%: -2.113 to 1.985) | $-0.794 | 41.4 | 12.7 |
| Random: B_within_15_min | $3.123 (5-95%: 1.063 to 5.204) | $2.389 | 61.1 | 35.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.627
- B_within_15_min: p = 0.999

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 19 | $-0.438 | $-1.172 | 42.1 | 15.8 | - |
| +1 min | 19 | $-0.099 | $-0.835 | 42.1 | 15.8 | +0.338 (+/- 1.287) |
| +2 min | 19 | $0.992 | $0.257 | 47.4 | 21.1 | +1.43 (+/- 1.25) |
| +3 min | 19 | $0.708 | $-0.027 | 36.8 | 21.1 | +1.146 (+/- 1.216) |
| +5 min | 17 | $1.061 | $0.313 | 47.1 | 29.4 | +1.283 (+/- 1.838) |
| +10 min | 16 | $1.299 | $0.598 | 50.0 | 25.0 | +2.154 (+/- 1.42) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

19 trades: avg gross $-1.216, avg net $-1.951, win 36.8%, target 5.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
