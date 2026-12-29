# Random-entry baseline

Generated 2026-12-29T14:31:37+00:00. 15 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.757 | $-0.001 | 53.3 | 26.7 |
| Random: A_same_symbol_day | $0.369 (5-95%: -1.924 to 2.618) | $-0.401 | 44.8 | 12.0 |
| Random: B_within_15_min | $2.508 (5-95%: 0.377 to 4.713) | $1.744 | 57.8 | 29.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.396
- B_within_15_min: p = 0.918

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 15 | $0.757 | $-0.001 | 53.3 | 26.7 | - |
| +1 min | 15 | $-0.406 | $-1.166 | 40.0 | 20.0 | -1.163 (+/- 1.107) |
| +2 min | 15 | $-0.8 | $-1.56 | 33.3 | 13.3 | -1.558 (+/- 1.499) |
| +3 min | 13 | $-0.373 | $-1.085 | 23.1 | 15.4 | +0.074 (+/- 0.967) |
| +5 min | 10 | $-0.803 | $-1.597 | 40.0 | 10.0 | -0.283 (+/- 2.153) |
| +10 min | 9 | $1.68 | $0.965 | 55.6 | 22.2 | +3.359 (+/- 2.085) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

15 trades: avg gross $-0.484, avg net $-1.243, win 40.0%, target 6.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
