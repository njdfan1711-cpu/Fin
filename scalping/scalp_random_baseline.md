# Random-entry baseline

Generated 2026-12-04T14:31:26+00:00. 26 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.351 | $-1.148 | 38.5 | 26.9 |
| Random: A_same_symbol_day | $0.213 (5-95%: -1.697 to 2.369) | $-0.585 | 41.0 | 23.4 |
| Random: B_within_15_min | $2.211 (5-95%: 0.018 to 4.399) | $1.414 | 52.9 | 42.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.659
- B_within_15_min: p = 0.975

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 26 | $-0.351 | $-1.148 | 38.5 | 26.9 | - |
| +1 min | 26 | $0.133 | $-0.664 | 38.5 | 30.8 | +0.484 (+/- 1.115) |
| +2 min | 25 | $-0.428 | $-1.239 | 36.0 | 24.0 | -0.028 (+/- 0.96) |
| +3 min | 25 | $0.523 | $-0.286 | 44.0 | 24.0 | +0.923 (+/- 1.33) |
| +5 min | 22 | $-0.381 | $-1.225 | 31.8 | 27.3 | +1.426 (+/- 1.763) |
| +10 min | 21 | $0.482 | $-0.337 | 38.1 | 33.3 | +2.128 (+/- 1.64) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

26 trades: avg gross $0.725, avg net $-0.072, win 42.3%, target 30.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
