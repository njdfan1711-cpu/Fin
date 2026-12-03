# Random-entry baseline

Generated 2026-12-03T14:31:23+00:00. 23 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.514 | $-1.302 | 34.8 | 26.1 |
| Random: A_same_symbol_day | $0.001 (5-95%: -2.268 to 2.259) | $-0.787 | 39.0 | 24.1 |
| Random: B_within_15_min | $2.125 (5-95%: -0.172 to 4.396) | $1.337 | 52.1 | 40.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.647
- B_within_15_min: p = 0.977

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 23 | $-0.514 | $-1.302 | 34.8 | 26.1 | - |
| +1 min | 23 | $-1.611 | $-2.399 | 30.4 | 17.4 | -1.096 (+/- 1.613) |
| +2 min | 23 | $-0.703 | $-1.49 | 30.4 | 21.7 | -0.188 (+/- 1.099) |
| +3 min | 23 | $-0.81 | $-1.596 | 34.8 | 21.7 | -0.296 (+/- 1.177) |
| +5 min | 23 | $-1.797 | $-2.583 | 26.1 | 17.4 | -1.282 (+/- 1.682) |
| +10 min | 20 | $0.525 | $-0.245 | 35.0 | 35.0 | +0.266 (+/- 1.973) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

23 trades: avg gross $1.551, avg net $0.764, win 52.2%, target 34.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
