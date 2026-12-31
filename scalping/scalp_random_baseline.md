# Random-entry baseline

Generated 2026-12-31T14:31:09+00:00. 15 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.284 | $-0.449 | 46.7 | 20.0 |
| Random: A_same_symbol_day | $0.155 (5-95%: -2.114 to 2.428) | $-0.576 | 43.2 | 11.7 |
| Random: B_within_15_min | $3.281 (5-95%: 0.938 to 5.483) | $2.547 | 61.6 | 35.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.449
- B_within_15_min: p = 0.987

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 15 | $0.284 | $-0.449 | 46.7 | 20.0 | - |
| +1 min | 15 | $0.452 | $-0.282 | 46.7 | 20.0 | +0.168 (+/- 1.633) |
| +2 min | 15 | $1.496 | $0.762 | 53.3 | 26.7 | +1.212 (+/- 1.559) |
| +3 min | 15 | $1.368 | $0.635 | 40.0 | 26.7 | +1.085 (+/- 1.539) |
| +5 min | 13 | $0.679 | $-0.071 | 46.2 | 23.1 | +0.002 (+/- 2.041) |
| +10 min | 12 | $0.963 | $0.277 | 50.0 | 16.7 | +1.056 (+/- 1.369) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

15 trades: avg gross $-0.796, avg net $-1.529, win 40.0%, target 6.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
