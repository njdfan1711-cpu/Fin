# Random-entry baseline

Generated 2026-12-16T15:31:36+00:00. 36 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.405 | $0.643 | 50.0 | 36.1 |
| Random: A_same_symbol_day | $-0.113 (5-95%: -1.817 to 1.634) | $-0.878 | 38.9 | 22.4 |
| Random: B_within_15_min | $2.569 (5-95%: 0.736 to 4.315) | $1.802 | 54.3 | 45.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.075
- B_within_15_min: p = 0.864

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 36 | $1.405 | $0.643 | 50.0 | 36.1 | - |
| +1 min | 35 | $-0.138 | $-0.914 | 37.1 | 25.7 | -1.291 (+/- 0.64) |
| +2 min | 33 | $0.531 | $-0.27 | 42.4 | 30.3 | -0.246 (+/- 1.297) |
| +3 min | 33 | $0.701 | $-0.101 | 45.5 | 27.3 | -0.077 (+/- 1.33) |
| +5 min | 29 | $-0.587 | $-1.356 | 37.9 | 24.1 | -0.087 (+/- 1.547) |
| +10 min | 28 | $-0.239 | $-1.006 | 35.7 | 21.4 | +0.363 (+/- 1.647) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

36 trades: avg gross $-0.514, avg net $-1.276, win 33.3%, target 30.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
