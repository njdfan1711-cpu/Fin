# Random-entry baseline

Generated 2026-12-09T19:31:07+00:00. 20 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.995 | $-1.655 | 35.0 | 20.0 |
| Random: A_same_symbol_day | $-0.163 (5-95%: -2.402 to 2.16) | $-0.823 | 40.1 | 17.8 |
| Random: B_within_15_min | $2.463 (5-95%: 0.039 to 4.755) | $1.803 | 55.7 | 40.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.718
- B_within_15_min: p = 0.99

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 20 | $-0.995 | $-1.655 | 35.0 | 20.0 | - |
| +1 min | 20 | $0.361 | $-0.299 | 40.0 | 25.0 | +1.356 (+/- 1.257) |
| +2 min | 18 | $-2.132 | $-2.825 | 22.2 | 11.1 | -1.302 (+/- 1.139) |
| +3 min | 18 | $-1.101 | $-1.794 | 33.3 | 16.7 | -0.272 (+/- 1.648) |
| +5 min | 17 | $0.645 | $-0.05 | 41.2 | 23.5 | +2.088 (+/- 2.031) |
| +10 min | 15 | $-1.722 | $-2.447 | 26.7 | 6.7 | +0.271 (+/- 1.837) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

20 trades: avg gross $0.786, avg net $0.126, win 45.0%, target 20.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
