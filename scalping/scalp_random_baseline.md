# Random-entry baseline

Generated 2026-12-03T19:31:40+00:00. 30 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-1.098 | $-1.844 | 33.3 | 20.0 |
| Random: A_same_symbol_day | $0.121 (5-95%: -1.729 to 2.006) | $-0.625 | 40.2 | 23.9 |
| Random: B_within_15_min | $2.357 (5-95%: 0.365 to 4.441) | $1.611 | 54.3 | 42.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.847
- B_within_15_min: p = 0.998

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 30 | $-1.098 | $-1.844 | 33.3 | 20.0 | - |
| +1 min | 30 | $-0.688 | $-1.435 | 33.3 | 23.3 | +0.409 (+/- 0.966) |
| +2 min | 29 | $-1.028 | $-1.784 | 31.0 | 20.7 | +0.138 (+/- 0.813) |
| +3 min | 29 | $-0.083 | $-0.838 | 41.4 | 20.7 | +1.083 (+/- 1.13) |
| +5 min | 27 | $0.446 | $-0.327 | 40.7 | 29.6 | +2.445 (+/- 1.565) |
| +10 min | 25 | $0.258 | $-0.504 | 36.0 | 32.0 | +1.988 (+/- 1.391) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

30 trades: avg gross $0.655, avg net $-0.092, win 43.3%, target 30.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
