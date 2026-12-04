# Random-entry baseline

Generated 2026-12-04T18:31:10+00:00. 26 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.977 | $-1.783 | 30.8 | 23.1 |
| Random: A_same_symbol_day | $0.013 (5-95%: -2.159 to 2.096) | $-0.794 | 39.1 | 23.6 |
| Random: B_within_15_min | $1.472 (5-95%: -0.63 to 3.606) | $0.666 | 47.9 | 38.0 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.768
- B_within_15_min: p = 0.974

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 26 | $-0.977 | $-1.783 | 30.8 | 23.1 | - |
| +1 min | 26 | $-1.576 | $-2.382 | 30.8 | 19.2 | -0.599 (+/- 1.28) |
| +2 min | 25 | $-2.207 | $-3.024 | 20.0 | 16.0 | -0.975 (+/- 1.153) |
| +3 min | 24 | $-1.741 | $-2.558 | 25.0 | 20.8 | -0.124 (+/- 1.301) |
| +5 min | 24 | $-2.85 | $-3.667 | 16.7 | 16.7 | -1.233 (+/- 1.498) |
| +10 min | 22 | $-0.073 | $-0.882 | 31.8 | 31.8 | +1.186 (+/- 1.762) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

26 trades: avg gross $1.694, avg net $0.888, win 53.8%, target 34.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
