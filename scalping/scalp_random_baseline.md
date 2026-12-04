# Random-entry baseline

Generated 2026-12-04T20:31:28+00:00. 29 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.886 | $-1.669 | 34.5 | 24.1 |
| Random: A_same_symbol_day | $0.207 (5-95%: -1.635 to 2.133) | $-0.576 | 41.3 | 22.9 |
| Random: B_within_15_min | $2.165 (5-95%: 0.219 to 4.065) | $1.383 | 53.5 | 40.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.813
- B_within_15_min: p = 0.994

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 29 | $-0.886 | $-1.669 | 34.5 | 24.1 | - |
| +1 min | 29 | $-0.458 | $-1.241 | 34.5 | 27.6 | +0.429 (+/- 0.998) |
| +2 min | 28 | $-0.832 | $-1.626 | 32.1 | 21.4 | +0.117 (+/- 0.868) |
| +3 min | 28 | $0.27 | $-0.523 | 42.9 | 21.4 | +1.219 (+/- 1.212) |
| +5 min | 25 | $-0.094 | $-0.915 | 36.0 | 28.0 | +2.16 (+/- 1.664) |
| +10 min | 24 | $0.289 | $-0.51 | 37.5 | 29.2 | +2.42 (+/- 1.494) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

29 trades: avg gross $1.335, avg net $0.552, win 48.3%, target 31.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
