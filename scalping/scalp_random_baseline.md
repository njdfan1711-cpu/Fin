# Random-entry baseline

Generated 2026-12-17T20:31:13+00:00. 44 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.707 | $0.959 | 54.5 | 36.4 |
| Random: A_same_symbol_day | $-0.041 (5-95%: -1.615 to 1.554) | $-0.792 | 39.9 | 21.7 |
| Random: B_within_15_min | $2.805 (5-95%: 1.233 to 4.351) | $2.053 | 56.3 | 46.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.038
- B_within_15_min: p = 0.875

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 44 | $1.707 | $0.959 | 54.5 | 36.4 | - |
| +1 min | 43 | $0.119 | $-0.641 | 41.9 | 25.6 | -1.391 (+/- 0.642) |
| +2 min | 41 | $0.864 | $0.085 | 46.3 | 31.7 | -0.361 (+/- 1.052) |
| +3 min | 41 | $0.611 | $-0.168 | 43.9 | 26.8 | -0.614 (+/- 1.148) |
| +5 min | 37 | $-1.479 | $-2.229 | 32.4 | 16.2 | -1.75 (+/- 1.425) |
| +10 min | 36 | $-0.095 | $-0.844 | 41.7 | 22.2 | -0.309 (+/- 1.515) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

44 trades: avg gross $-0.674, avg net $-1.422, win 31.8%, target 29.5%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
