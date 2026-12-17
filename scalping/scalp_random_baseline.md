# Random-entry baseline

Generated 2026-12-17T14:31:16+00:00. 37 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.747 | $0.983 | 54.1 | 37.8 |
| Random: A_same_symbol_day | $-0.003 (5-95%: -1.818 to 1.79) | $-0.77 | 38.8 | 24.3 |
| Random: B_within_15_min | $2.007 (5-95%: 0.21 to 3.84) | $1.243 | 50.2 | 44.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.056
- B_within_15_min: p = 0.585

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 37 | $1.747 | $0.983 | 54.1 | 37.8 | - |
| +1 min | 37 | $-0.303 | $-1.067 | 40.5 | 24.3 | -2.05 (+/- 0.835) |
| +2 min | 35 | $-0.324 | $-1.11 | 37.1 | 28.6 | -1.75 (+/- 1.184) |
| +3 min | 35 | $-0.959 | $-1.745 | 34.3 | 22.9 | -2.385 (+/- 1.371) |
| +5 min | 31 | $-1.806 | $-2.6 | 25.8 | 19.4 | -2.32 (+/- 1.705) |
| +10 min | 31 | $0.296 | $-0.499 | 41.9 | 29.0 | -0.218 (+/- 1.69) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

37 trades: avg gross $-0.925, avg net $-1.688, win 29.7%, target 29.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
