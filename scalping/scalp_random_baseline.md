# Random-entry baseline

Generated 2026-11-30T14:31:11+00:00. 20 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.029 | $0.395 | 45.0 | 35.0 |
| Random: A_same_symbol_day | $0.068 (5-95%: -2.37 to 2.52) | $-0.567 | 40.0 | 24.4 |
| Random: B_within_15_min | $1.659 (5-95%: -0.48 to 3.745) | $1.024 | 50.6 | 36.0 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.247
- B_within_15_min: p = 0.682

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 20 | $1.029 | $0.395 | 45.0 | 35.0 | - |
| +1 min | 20 | $-1.585 | $-2.22 | 30.0 | 20.0 | -2.614 (+/- 1.255) |
| +2 min | 20 | $-1.304 | $-1.94 | 30.0 | 20.0 | -2.333 (+/- 1.297) |
| +3 min | 20 | $-1.07 | $-1.704 | 35.0 | 20.0 | -2.1 (+/- 1.327) |
| +5 min | 20 | $-1.278 | $-1.912 | 35.0 | 20.0 | -2.307 (+/- 1.69) |
| +10 min | 18 | $0.262 | $-0.37 | 38.9 | 27.8 | -1.538 (+/- 2.218) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

20 trades: avg gross $1.377, avg net $0.742, win 50.0%, target 35.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
