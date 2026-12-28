# Random-entry baseline

Generated 2026-12-28T20:31:16+00:00. 20 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.078 | $-0.804 | 40.0 | 25.0 |
| Random: A_same_symbol_day | $0.326 (5-95%: -1.514 to 2.191) | $-0.409 | 44.9 | 12.3 |
| Random: B_within_15_min | $2.071 (5-95%: 0.11 to 4.017) | $1.341 | 54.5 | 28.3 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.618
- B_within_15_min: p = 0.967

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 20 | $-0.078 | $-0.804 | 40.0 | 25.0 | - |
| +1 min | 19 | $-0.43 | $-1.127 | 36.8 | 21.1 | -0.38 (+/- 0.912) |
| +2 min | 19 | $-0.682 | $-1.38 | 36.8 | 15.8 | -0.633 (+/- 1.205) |
| +3 min | 17 | $-0.607 | $-1.261 | 29.4 | 17.6 | +0.458 (+/- 0.631) |
| +5 min | 15 | $-1.027 | $-1.685 | 40.0 | 6.7 | -0.123 (+/- 1.558) |
| +10 min | 12 | $0.559 | $0.006 | 41.7 | 16.7 | +2.814 (+/- 1.585) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

20 trades: avg gross $0.857, avg net $0.131, win 45.0%, target 15.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
