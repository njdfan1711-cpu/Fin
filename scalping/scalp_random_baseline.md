# Random-entry baseline

Generated 2026-12-11T15:31:25+00:00. 29 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.186 | $1.422 | 51.7 | 37.9 |
| Random: A_same_symbol_day | $0.106 (5-95%: -1.921 to 2.187) | $-0.661 | 39.4 | 26.4 |
| Random: B_within_15_min | $3.106 (5-95%: 1.111 to 5.093) | $2.338 | 58.2 | 48.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.052
- B_within_15_min: p = 0.778

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 29 | $2.186 | $1.422 | 51.7 | 37.9 | - |
| +1 min | 28 | $0.017 | $-0.764 | 39.3 | 21.4 | -1.882 (+/- 0.913) |
| +2 min | 24 | $0.198 | $-0.61 | 37.5 | 29.2 | -1.358 (+/- 1.655) |
| +3 min | 23 | $-0.165 | $-0.974 | 39.1 | 21.7 | -1.44 (+/- 1.864) |
| +5 min | 19 | $1.302 | $0.527 | 52.6 | 31.6 | +1.856 (+/- 2.215) |
| +10 min | 18 | $0.534 | $-0.239 | 38.9 | 27.8 | +1.249 (+/- 2.481) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

29 trades: avg gross $-1.635, avg net $-2.398, win 31.0%, target 17.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
