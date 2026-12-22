# Random-entry baseline

Generated 2026-12-22T18:31:37+00:00. 30 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.478 | $0.691 | 53.3 | 36.7 |
| Random: A_same_symbol_day | $0.028 (5-95%: -1.735 to 1.95) | $-0.766 | 40.7 | 19.4 |
| Random: B_within_15_min | $1.698 (5-95%: -0.197 to 3.613) | $0.909 | 49.6 | 38.3 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.112
- B_within_15_min: p = 0.563

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 30 | $1.478 | $0.691 | 53.3 | 36.7 | - |
| +1 min | 30 | $0.554 | $-0.234 | 46.7 | 30.0 | -0.924 (+/- 0.825) |
| +2 min | 30 | $-0.041 | $-0.829 | 40.0 | 26.7 | -1.519 (+/- 1.256) |
| +3 min | 28 | $-0.299 | $-1.067 | 35.7 | 28.6 | -1.269 (+/- 1.088) |
| +5 min | 26 | $-2.697 | $-3.49 | 23.1 | 7.7 | -3.807 (+/- 1.635) |
| +10 min | 26 | $-0.984 | $-1.778 | 34.6 | 19.2 | -2.093 (+/- 1.726) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

30 trades: avg gross $0.229, avg net $-0.558, win 36.7%, target 33.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
