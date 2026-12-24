# Random-entry baseline

Generated 2026-12-24T17:31:34+00:00. 26 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.187 | $1.465 | 61.5 | 34.6 |
| Random: A_same_symbol_day | $0.542 (5-95%: -1.234 to 2.358) | $-0.187 | 45.8 | 16.4 |
| Random: B_within_15_min | $2.995 (5-95%: 0.929 to 4.912) | $2.271 | 60.5 | 36.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.068
- B_within_15_min: p = 0.764

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 26 | $2.187 | $1.465 | 61.5 | 34.6 | - |
| +1 min | 26 | $1.283 | $0.561 | 53.8 | 26.9 | -0.903 (+/- 0.964) |
| +2 min | 26 | $0.683 | $-0.039 | 46.2 | 23.1 | -1.504 (+/- 1.161) |
| +3 min | 24 | $0.509 | $-0.184 | 33.3 | 25.0 | -1.144 (+/- 0.912) |
| +5 min | 20 | $-0.92 | $-1.645 | 40.0 | 10.0 | -3.216 (+/- 1.692) |
| +10 min | 19 | $1.422 | $0.737 | 57.9 | 26.3 | -0.473 (+/- 2.005) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

26 trades: avg gross $-1.738, avg net $-2.459, win 26.9%, target 7.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
