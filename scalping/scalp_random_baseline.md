# Random-entry baseline

Generated 2026-12-31T17:31:41+00:00. 24 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-1.683 | $-2.319 | 29.2 | 12.5 |
| Random: A_same_symbol_day | $-0.353 (5-95%: -2.126 to 1.396) | $-0.987 | 39.0 | 10.8 |
| Random: B_within_15_min | $1.858 (5-95%: -0.069 to 3.769) | $1.222 | 51.9 | 29.0 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.884
- B_within_15_min: p = 1.0

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 24 | $-1.683 | $-2.319 | 29.2 | 12.5 | - |
| +1 min | 23 | $-1.309 | $-1.917 | 34.8 | 13.0 | +0.42 (+/- 1.039) |
| +2 min | 23 | $-0.488 | $-1.096 | 39.1 | 17.4 | +1.241 (+/- 1.002) |
| +3 min | 23 | $-0.642 | $-1.25 | 30.4 | 17.4 | +1.087 (+/- 0.991) |
| +5 min | 21 | $-0.266 | $-0.871 | 42.9 | 19.0 | +1.412 (+/- 1.498) |
| +10 min | 18 | $0.469 | $-0.122 | 44.4 | 16.7 | +2.498 (+/- 1.303) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

24 trades: avg gross $1.119, avg net $0.483, win 50.0%, target 20.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
