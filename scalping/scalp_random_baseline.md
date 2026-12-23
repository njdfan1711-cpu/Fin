# Random-entry baseline

Generated 2026-12-23T15:31:13+00:00. 32 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.02 | $1.206 | 59.4 | 37.5 |
| Random: A_same_symbol_day | $0.165 (5-95%: -1.591 to 1.937) | $-0.656 | 41.7 | 18.3 |
| Random: B_within_15_min | $2.402 (5-95%: 0.546 to 4.212) | $1.585 | 54.7 | 39.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.046
- B_within_15_min: p = 0.645

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 32 | $2.02 | $1.206 | 59.4 | 37.5 | - |
| +1 min | 32 | $0.664 | $-0.15 | 46.9 | 28.1 | -1.356 (+/- 0.912) |
| +2 min | 32 | $0.708 | $-0.107 | 43.8 | 28.1 | -1.311 (+/- 1.198) |
| +3 min | 30 | $0.604 | $-0.194 | 40.0 | 30.0 | -0.978 (+/- 1.054) |
| +5 min | 26 | $-1.698 | $-2.536 | 30.8 | 11.5 | -3.763 (+/- 1.636) |
| +10 min | 25 | $0.273 | $-0.54 | 44.0 | 24.0 | -1.479 (+/- 1.709) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

32 trades: avg gross $-0.229, avg net $-1.043, win 34.4%, target 25.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
