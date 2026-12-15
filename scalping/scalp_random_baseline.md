# Random-entry baseline

Generated 2026-12-15T15:31:30+00:00. 26 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.722 | $-0.083 | 42.3 | 34.6 |
| Random: A_same_symbol_day | $-0.727 (5-95%: -2.694 to 1.37) | $-1.536 | 34.1 | 21.9 |
| Random: B_within_15_min | $1.99 (5-95%: 0.043 to 4.051) | $1.182 | 49.9 | 44.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.127
- B_within_15_min: p = 0.847

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 26 | $0.722 | $-0.083 | 42.3 | 34.6 | - |
| +1 min | 26 | $-0.513 | $-1.318 | 38.5 | 23.1 | -1.234 (+/- 1.13) |
| +2 min | 24 | $-1.213 | $-2.055 | 29.2 | 25.0 | -1.382 (+/- 1.633) |
| +3 min | 23 | $-1.88 | $-2.724 | 30.4 | 17.4 | -2.29 (+/- 1.795) |
| +5 min | 20 | $-0.007 | $-0.86 | 35.0 | 30.0 | +1.083 (+/- 2.006) |
| +10 min | 19 | $0.482 | $-0.403 | 36.8 | 31.6 | +2.159 (+/- 1.833) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

26 trades: avg gross $-0.254, avg net $-1.059, win 34.6%, target 30.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
