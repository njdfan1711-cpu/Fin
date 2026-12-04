# Random-entry baseline

Generated 2026-12-04T19:31:15+00:00. 27 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-1.154 | $-1.974 | 29.6 | 22.2 |
| Random: A_same_symbol_day | $0.103 (5-95%: -1.967 to 2.1) | $-0.717 | 39.6 | 23.9 |
| Random: B_within_15_min | $1.675 (5-95%: -0.386 to 3.77) | $0.856 | 49.5 | 38.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.85
- B_within_15_min: p = 0.99

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 27 | $-1.154 | $-1.974 | 29.6 | 22.2 | - |
| +1 min | 27 | $-1.583 | $-2.402 | 29.6 | 18.5 | -0.429 (+/- 1.244) |
| +2 min | 26 | $-2.048 | $-2.878 | 23.1 | 15.4 | -0.642 (+/- 1.157) |
| +3 min | 24 | $-1.741 | $-2.558 | 25.0 | 20.8 | -0.124 (+/- 1.301) |
| +5 min | 24 | $-2.85 | $-3.667 | 16.7 | 16.7 | -1.233 (+/- 1.498) |
| +10 min | 22 | $-0.073 | $-0.882 | 31.8 | 31.8 | +1.186 (+/- 1.762) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

27 trades: avg gross $1.815, avg net $0.995, win 55.6%, target 33.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
