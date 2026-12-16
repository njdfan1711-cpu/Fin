# Random-entry baseline

Generated 2026-12-16T14:31:36+00:00. 35 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.146 | $0.381 | 48.6 | 34.3 |
| Random: A_same_symbol_day | $-0.318 (5-95%: -2.095 to 1.491) | $-1.086 | 37.5 | 21.0 |
| Random: B_within_15_min | $2.442 (5-95%: 0.611 to 4.18) | $1.673 | 53.5 | 45.0 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.091
- B_within_15_min: p = 0.884

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 35 | $1.146 | $0.381 | 48.6 | 34.3 | - |
| +1 min | 34 | $-0.45 | $-1.23 | 35.3 | 23.5 | -1.33 (+/- 0.658) |
| +2 min | 32 | $0.735 | $-0.07 | 43.8 | 31.2 | +0.261 (+/- 1.231) |
| +3 min | 32 | $0.395 | $-0.41 | 43.8 | 25.0 | -0.079 (+/- 1.372) |
| +5 min | 28 | $-0.982 | $-1.754 | 35.7 | 21.4 | -0.089 (+/- 1.603) |
| +10 min | 27 | $-0.636 | $-1.406 | 33.3 | 18.5 | +0.376 (+/- 1.709) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

35 trades: avg gross $-0.358, avg net $-1.122, win 34.3%, target 31.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
