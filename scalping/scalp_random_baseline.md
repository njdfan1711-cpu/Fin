# Random-entry baseline

Generated 2026-12-09T15:31:49+00:00. 20 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.92 | $0.208 | 40.0 | 30.0 |
| Random: A_same_symbol_day | $-0.031 (5-95%: -2.314 to 2.315) | $-0.744 | 39.4 | 22.1 |
| Random: B_within_15_min | $1.877 (5-95%: -0.587 to 4.215) | $1.165 | 50.8 | 38.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.257
- B_within_15_min: p = 0.765

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 20 | $0.92 | $0.208 | 40.0 | 30.0 | - |
| +1 min | 20 | $-0.163 | $-0.876 | 35.0 | 20.0 | -1.083 (+/- 1.448) |
| +2 min | 18 | $-1.932 | $-2.624 | 22.2 | 16.7 | -2.891 (+/- 2.008) |
| +3 min | 17 | $-1.335 | $-2.024 | 29.4 | 23.5 | -1.881 (+/- 2.327) |
| +5 min | 16 | $-1.405 | $-2.12 | 31.2 | 18.8 | -1.348 (+/- 2.242) |
| +10 min | 16 | $-1.959 | $-2.672 | 18.8 | 12.5 | -1.902 (+/- 2.288) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

20 trades: avg gross $-0.023, avg net $-0.736, win 45.0%, target 20.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
