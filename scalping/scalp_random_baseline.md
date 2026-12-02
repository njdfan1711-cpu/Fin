# Random-entry baseline

Generated 2026-12-02T16:31:04+00:00. 27 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.235 | $-0.501 | 40.7 | 29.6 |
| Random: A_same_symbol_day | $-0.05 (5-95%: -2.164 to 2.105) | $-0.787 | 38.6 | 25.7 |
| Random: B_within_15_min | $1.757 (5-95%: -0.327 to 3.863) | $1.021 | 50.1 | 39.0 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.42
- B_within_15_min: p = 0.879

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 27 | $0.235 | $-0.501 | 40.7 | 29.6 | - |
| +1 min | 27 | $-1.083 | $-1.82 | 33.3 | 22.2 | -1.318 (+/- 1.455) |
| +2 min | 27 | $-0.817 | $-1.554 | 33.3 | 22.2 | -1.052 (+/- 1.184) |
| +3 min | 27 | $-0.725 | $-1.46 | 37.0 | 22.2 | -0.96 (+/- 1.192) |
| +5 min | 27 | $-1.576 | $-2.312 | 29.6 | 18.5 | -1.811 (+/- 1.528) |
| +10 min | 24 | $0.221 | $-0.496 | 37.5 | 29.2 | -0.753 (+/- 1.802) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

27 trades: avg gross $1.099, avg net $0.362, win 48.1%, target 33.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
