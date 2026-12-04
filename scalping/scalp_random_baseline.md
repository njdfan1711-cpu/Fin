# Random-entry baseline

Generated 2026-12-04T16:31:28+00:00. 24 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.688 | $-1.5 | 33.3 | 25.0 |
| Random: A_same_symbol_day | $0.042 (5-95%: -2.214 to 2.415) | $-0.77 | 39.5 | 23.6 |
| Random: B_within_15_min | $1.612 (5-95%: -0.549 to 3.771) | $0.801 | 48.5 | 39.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.695
- B_within_15_min: p = 0.959

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 24 | $-0.688 | $-1.5 | 33.3 | 25.0 | - |
| +1 min | 24 | $-1.235 | $-2.046 | 33.3 | 20.8 | -0.546 (+/- 1.387) |
| +2 min | 23 | $-1.906 | $-2.729 | 21.7 | 17.4 | -0.953 (+/- 1.253) |
| +3 min | 22 | $-1.384 | $-2.207 | 27.3 | 22.7 | -0.024 (+/- 1.418) |
| +5 min | 22 | $-2.594 | $-3.417 | 18.2 | 18.2 | -1.234 (+/- 1.635) |
| +10 min | 20 | $0.291 | $-0.524 | 35.0 | 35.0 | +1.232 (+/- 1.942) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

24 trades: avg gross $1.285, avg net $0.474, win 50.0%, target 33.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
