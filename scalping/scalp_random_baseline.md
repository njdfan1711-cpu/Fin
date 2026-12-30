# Random-entry baseline

Generated 2026-12-30T16:31:20+00:00. 18 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.284 | $-0.444 | 44.4 | 22.2 |
| Random: A_same_symbol_day | $0.021 (5-95%: -1.864 to 2.092) | $-0.716 | 42.6 | 11.6 |
| Random: B_within_15_min | $1.481 (5-95%: -0.556 to 3.531) | $0.749 | 49.5 | 24.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.412
- B_within_15_min: p = 0.833

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 18 | $0.284 | $-0.444 | 44.4 | 22.2 | - |
| +1 min | 17 | $0.445 | $-0.251 | 47.1 | 23.5 | +0.108 (+/- 1.409) |
| +2 min | 17 | $-0.313 | $-1.009 | 41.2 | 17.6 | -0.65 (+/- 1.782) |
| +3 min | 15 | $0.121 | $-0.526 | 33.3 | 20.0 | +0.884 (+/- 1.523) |
| +5 min | 13 | $-0.293 | $-0.943 | 38.5 | 15.4 | +0.238 (+/- 2.085) |
| +10 min | 12 | $-0.426 | $-1.005 | 33.3 | 8.3 | +0.974 (+/- 1.291) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

18 trades: avg gross $-0.359, avg net $-1.086, win 33.3%, target 11.1%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
