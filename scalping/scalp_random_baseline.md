# Random-entry baseline

Generated 2026-12-16T20:31:03+00:00. 44 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.839 | $1.073 | 54.5 | 36.4 |
| Random: A_same_symbol_day | $0.039 (5-95%: -1.544 to 1.755) | $-0.729 | 40.2 | 22.4 |
| Random: B_within_15_min | $2.724 (5-95%: 1.149 to 4.227) | $1.955 | 55.7 | 46.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.047
- B_within_15_min: p = 0.826

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 44 | $1.839 | $1.073 | 54.5 | 36.4 | - |
| +1 min | 43 | $0.262 | $-0.515 | 41.9 | 25.6 | -1.382 (+/- 0.642) |
| +2 min | 41 | $0.937 | $0.139 | 46.3 | 31.7 | -0.429 (+/- 1.054) |
| +3 min | 41 | $0.611 | $-0.186 | 43.9 | 26.8 | -0.755 (+/- 1.155) |
| +5 min | 37 | $-1.171 | $-1.942 | 35.1 | 18.9 | -1.598 (+/- 1.424) |
| +10 min | 36 | $0.082 | $-0.688 | 41.7 | 22.2 | -0.293 (+/- 1.48) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

44 trades: avg gross $-1.025, avg net $-1.79, win 29.5%, target 27.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
