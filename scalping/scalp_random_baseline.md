# Random-entry baseline

Generated 2026-12-15T17:31:26+00:00. 35 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.375 | $0.605 | 48.6 | 34.3 |
| Random: A_same_symbol_day | $-0.438 (5-95%: -2.206 to 1.432) | $-1.211 | 36.4 | 22.4 |
| Random: B_within_15_min | $2.546 (5-95%: 0.764 to 4.332) | $1.771 | 54.7 | 45.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.055
- B_within_15_min: p = 0.857

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 35 | $1.375 | $0.605 | 48.6 | 34.3 | - |
| +1 min | 34 | $-0.562 | $-1.347 | 35.3 | 20.6 | -1.678 (+/- 0.785) |
| +2 min | 32 | $1.225 | $0.413 | 46.9 | 34.4 | +0.499 (+/- 1.398) |
| +3 min | 32 | $0.89 | $0.078 | 46.9 | 28.1 | +0.164 (+/- 1.525) |
| +5 min | 28 | $-0.158 | $-0.937 | 42.9 | 25.0 | +0.448 (+/- 1.734) |
| +10 min | 27 | $0.234 | $-0.544 | 40.7 | 22.2 | +0.948 (+/- 1.826) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

35 trades: avg gross $-0.374, avg net $-1.144, win 34.3%, target 31.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
