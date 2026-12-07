# Random-entry baseline

Generated 2026-12-07T17:31:20+00:00. 26 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-1.543 | $-2.282 | 30.8 | 19.2 |
| Random: A_same_symbol_day | $-0.052 (5-95%: -2.005 to 2.037) | $-0.79 | 39.7 | 20.9 |
| Random: B_within_15_min | $2.129 (5-95%: 0.122 to 4.079) | $1.39 | 53.2 | 39.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.894
- B_within_15_min: p = 0.999

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 26 | $-1.543 | $-2.282 | 30.8 | 19.2 | - |
| +1 min | 26 | $-0.892 | $-1.631 | 30.8 | 23.1 | +0.651 (+/- 1.125) |
| +2 min | 24 | $-1.265 | $-2.035 | 29.2 | 16.7 | +0.2 (+/- 1.018) |
| +3 min | 24 | $-0.663 | $-1.433 | 37.5 | 12.5 | +0.801 (+/- 1.262) |
| +5 min | 21 | $-1.143 | $-1.942 | 28.6 | 19.0 | +1.949 (+/- 1.856) |
| +10 min | 19 | $-0.678 | $-1.453 | 31.6 | 21.1 | +2.219 (+/- 1.725) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

26 trades: avg gross $2.015, avg net $1.277, win 53.8%, target 34.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
