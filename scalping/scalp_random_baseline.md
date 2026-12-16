# Random-entry baseline

Generated 2026-12-16T17:31:29+00:00. 37 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.497 | $0.711 | 51.4 | 37.8 |
| Random: A_same_symbol_day | $-0.261 (5-95%: -2.011 to 1.626) | $-1.049 | 37.2 | 23.1 |
| Random: B_within_15_min | $1.914 (5-95%: 0.095 to 3.692) | $1.127 | 49.8 | 43.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.061
- B_within_15_min: p = 0.628

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 37 | $1.497 | $0.711 | 51.4 | 37.8 | - |
| +1 min | 37 | $-0.063 | $-0.849 | 40.5 | 27.0 | -1.56 (+/- 0.969) |
| +2 min | 35 | $-0.43 | $-1.24 | 37.1 | 28.6 | -1.593 (+/- 1.179) |
| +3 min | 35 | $-0.976 | $-1.786 | 34.3 | 22.9 | -2.138 (+/- 1.359) |
| +5 min | 32 | $-0.937 | $-1.749 | 31.2 | 25.0 | -1.233 (+/- 1.686) |
| +10 min | 32 | $-0.225 | $-1.038 | 37.5 | 25.0 | -0.521 (+/- 1.664) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

37 trades: avg gross $-0.914, avg net $-1.7, win 29.7%, target 29.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
