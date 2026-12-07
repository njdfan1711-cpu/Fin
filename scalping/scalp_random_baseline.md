# Random-entry baseline

Generated 2026-12-07T19:36:07+00:00. 28 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.76 | $-1.575 | 32.1 | 21.4 |
| Random: A_same_symbol_day | $-0.126 (5-95%: -2.204 to 1.991) | $-0.942 | 37.9 | 23.5 |
| Random: B_within_15_min | $1.528 (5-95%: -0.548 to 3.523) | $0.712 | 48.3 | 36.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.689
- B_within_15_min: p = 0.971

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 28 | $-0.76 | $-1.575 | 32.1 | 21.4 | - |
| +1 min | 28 | $-1.614 | $-2.429 | 28.6 | 14.3 | -0.854 (+/- 1.326) |
| +2 min | 26 | $-2.039 | $-2.849 | 23.1 | 15.4 | -1.177 (+/- 1.573) |
| +3 min | 25 | $-1.538 | $-2.35 | 28.0 | 20.0 | -0.322 (+/- 1.718) |
| +5 min | 24 | $-2.831 | $-3.665 | 16.7 | 12.5 | -1.14 (+/- 1.777) |
| +10 min | 22 | $-0.697 | $-1.524 | 27.3 | 22.7 | +0.643 (+/- 1.925) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

28 trades: avg gross $1.89, avg net $1.074, win 57.1%, target 32.1%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
