# Random-entry baseline

Generated 2026-12-08T17:31:17+00:00. 25 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.891 | $-1.653 | 36.0 | 20.0 |
| Random: A_same_symbol_day | $-0.297 (5-95%: -2.337 to 1.825) | $-1.059 | 37.8 | 20.6 |
| Random: B_within_15_min | $2.453 (5-95%: 0.288 to 4.579) | $1.692 | 55.1 | 41.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.665
- B_within_15_min: p = 0.997

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 25 | $-0.891 | $-1.653 | 36.0 | 20.0 | - |
| +1 min | 25 | $0.202 | $-0.56 | 40.0 | 24.0 | +1.093 (+/- 1.375) |
| +2 min | 23 | $-1.073 | $-1.869 | 30.4 | 17.4 | -0.32 (+/- 1.166) |
| +3 min | 23 | $-0.317 | $-1.113 | 39.1 | 21.7 | +0.435 (+/- 1.469) |
| +5 min | 22 | $0.259 | $-0.543 | 36.4 | 22.7 | +1.482 (+/- 1.909) |
| +10 min | 19 | $-1.508 | $-2.316 | 26.3 | 10.5 | -0.083 (+/- 1.472) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

25 trades: avg gross $0.684, avg net $-0.078, win 44.0%, target 24.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
