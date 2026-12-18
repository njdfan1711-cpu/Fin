# Random-entry baseline

Generated 2026-12-18T18:31:13+00:00. 36 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.24 | $-0.508 | 44.4 | 27.8 |
| Random: A_same_symbol_day | $-0.089 (5-95%: -1.749 to 1.693) | $-0.839 | 40.0 | 18.9 |
| Random: B_within_15_min | $2.041 (5-95%: 0.245 to 3.823) | $1.293 | 52.1 | 39.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.369
- B_within_15_min: p = 0.951

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 36 | $0.24 | $-0.508 | 44.4 | 27.8 | - |
| +1 min | 36 | $-0.522 | $-1.271 | 36.1 | 22.2 | -0.763 (+/- 0.691) |
| +2 min | 36 | $0.263 | $-0.486 | 44.4 | 27.8 | +0.023 (+/- 1.231) |
| +3 min | 36 | $0.381 | $-0.368 | 41.7 | 30.6 | +0.14 (+/- 1.255) |
| +5 min | 34 | $-2.196 | $-2.949 | 26.5 | 11.8 | -2.307 (+/- 1.416) |
| +10 min | 34 | $-0.392 | $-1.145 | 38.2 | 20.6 | -0.503 (+/- 1.525) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

36 trades: avg gross $0.843, avg net $0.095, win 41.7%, target 36.1%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
