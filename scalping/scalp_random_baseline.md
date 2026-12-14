# Random-entry baseline

Generated 2026-12-14T15:31:29+00:00. 30 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.668 | $0.957 | 50.0 | 33.3 |
| Random: A_same_symbol_day | $-0.054 (5-95%: -2.036 to 2.005) | $-0.766 | 39.0 | 23.7 |
| Random: B_within_15_min | $3.506 (5-95%: 1.603 to 5.458) | $2.792 | 61.4 | 48.3 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.074
- B_within_15_min: p = 0.947

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 30 | $1.668 | $0.957 | 50.0 | 33.3 | - |
| +1 min | 29 | $0.107 | $-0.619 | 37.9 | 20.7 | -1.267 (+/- 0.799) |
| +2 min | 26 | $1.059 | $0.325 | 46.2 | 30.8 | -0.071 (+/- 1.621) |
| +3 min | 26 | $0.78 | $0.046 | 46.2 | 23.1 | -0.351 (+/- 1.817) |
| +5 min | 21 | $1.146 | $0.449 | 52.4 | 28.6 | +2.145 (+/- 1.709) |
| +10 min | 20 | $1.292 | $0.601 | 45.0 | 25.0 | +2.458 (+/- 2.071) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

30 trades: avg gross $-1.159, avg net $-1.869, win 33.3%, target 20.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
