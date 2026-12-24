# Random-entry baseline

Generated 2026-12-24T14:31:36+00:00. 24 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.825 | $2.083 | 66.7 | 37.5 |
| Random: A_same_symbol_day | $0.517 (5-95%: -1.537 to 2.492) | $-0.232 | 45.2 | 17.6 |
| Random: B_within_15_min | $3.389 (5-95%: 1.475 to 5.292) | $2.644 | 62.9 | 40.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.032
- B_within_15_min: p = 0.686

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 24 | $2.825 | $2.083 | 66.7 | 37.5 | - |
| +1 min | 24 | $1.882 | $1.14 | 58.3 | 29.2 | -0.943 (+/- 1.045) |
| +2 min | 24 | $0.886 | $0.143 | 45.8 | 25.0 | -1.939 (+/- 1.185) |
| +3 min | 22 | $0.802 | $0.089 | 36.4 | 27.3 | -1.499 (+/- 0.93) |
| +5 min | 18 | $-0.708 | $-1.46 | 44.4 | 11.1 | -3.867 (+/- 1.796) |
| +10 min | 17 | $1.879 | $1.17 | 58.8 | 29.4 | -0.883 (+/- 2.201) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

24 trades: avg gross $-2.218, avg net $-2.959, win 20.8%, target 8.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
