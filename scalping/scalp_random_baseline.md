# Random-entry baseline

Generated 2026-12-29T16:31:18+00:00. 19 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.768 | $0.043 | 47.4 | 26.3 |
| Random: A_same_symbol_day | $0.161 (5-95%: -1.781 to 2.114) | $-0.572 | 43.6 | 11.7 |
| Random: B_within_15_min | $1.765 (5-95%: -0.166 to 3.687) | $1.037 | 52.0 | 25.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.292
- B_within_15_min: p = 0.804

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 19 | $0.768 | $0.043 | 47.4 | 26.3 | - |
| +1 min | 18 | $0.037 | $-0.657 | 44.4 | 22.2 | -0.808 (+/- 0.921) |
| +2 min | 18 | $-0.678 | $-1.372 | 38.9 | 16.7 | -1.523 (+/- 1.355) |
| +3 min | 16 | $-0.317 | $-0.965 | 31.2 | 18.8 | -0.194 (+/- 0.979) |
| +5 min | 14 | $-0.479 | $-1.131 | 42.9 | 7.1 | -0.664 (+/- 1.753) |
| +10 min | 12 | $0.93 | $0.34 | 41.7 | 16.7 | +2.335 (+/- 1.809) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

19 trades: avg gross $-0.132, avg net $-0.857, win 36.8%, target 10.5%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
