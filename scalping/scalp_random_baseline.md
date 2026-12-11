# Random-entry baseline

Generated 2026-12-11T14:31:26+00:00. 28 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.477 | $1.71 | 53.6 | 39.3 |
| Random: A_same_symbol_day | $-0.017 (5-95%: -2.05 to 2.093) | $-0.787 | 38.6 | 25.2 |
| Random: B_within_15_min | $2.88 (5-95%: 0.823 to 4.925) | $2.107 | 56.8 | 46.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.024
- B_within_15_min: p = 0.634

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 28 | $2.477 | $1.71 | 53.6 | 39.3 | - |
| +1 min | 27 | $0.24 | $-0.547 | 40.7 | 22.2 | -1.952 (+/- 0.944) |
| +2 min | 23 | $-0.249 | $-1.063 | 34.8 | 26.1 | -2.132 (+/- 1.527) |
| +3 min | 22 | $-0.648 | $-1.464 | 36.4 | 18.2 | -2.253 (+/- 1.755) |
| +5 min | 18 | $0.792 | $0.011 | 50.0 | 27.8 | +1.045 (+/- 2.179) |
| +10 min | 17 | $-0.043 | $-0.823 | 35.3 | 23.5 | +0.362 (+/- 2.458) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

28 trades: avg gross $-1.479, avg net $-2.247, win 32.1%, target 17.9%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
