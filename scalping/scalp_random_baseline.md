# Random-entry baseline

Generated 2026-12-16T16:31:15+00:00. 37 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.279 | $0.524 | 48.6 | 35.1 |
| Random: A_same_symbol_day | $-0.249 (5-95%: -1.976 to 1.542) | $-1.007 | 37.8 | 21.7 |
| Random: B_within_15_min | $2.475 (5-95%: 0.733 to 4.135) | $1.716 | 53.7 | 45.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.079
- B_within_15_min: p = 0.876

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 37 | $1.279 | $0.524 | 48.6 | 35.1 | - |
| +1 min | 36 | $-0.298 | $-1.067 | 36.1 | 25.0 | -1.329 (+/- 0.624) |
| +2 min | 34 | $0.342 | $-0.451 | 41.2 | 29.4 | -0.317 (+/- 1.26) |
| +3 min | 34 | $0.506 | $-0.286 | 44.1 | 26.5 | -0.153 (+/- 1.292) |
| +5 min | 30 | $-0.764 | $-1.524 | 36.7 | 23.3 | -0.172 (+/- 1.497) |
| +10 min | 29 | $0.125 | $-0.633 | 37.9 | 24.1 | +0.818 (+/- 1.653) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

37 trades: avg gross $-0.66, avg net $-1.415, win 32.4%, target 29.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
