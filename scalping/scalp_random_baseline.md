# Random-entry baseline

Generated 2026-12-24T15:31:37+00:00. 25 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.51 | $1.779 | 64.0 | 36.0 |
| Random: A_same_symbol_day | $0.503 (5-95%: -1.392 to 2.402) | $-0.235 | 45.4 | 17.2 |
| Random: B_within_15_min | $3.184 (5-95%: 1.294 to 4.996) | $2.45 | 61.7 | 39.0 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.043
- B_within_15_min: p = 0.723

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 25 | $2.51 | $1.779 | 64.0 | 36.0 | - |
| +1 min | 25 | $1.571 | $0.839 | 56.0 | 28.0 | -0.939 (+/- 1.003) |
| +2 min | 25 | $0.614 | $-0.118 | 44.0 | 24.0 | -1.896 (+/- 1.137) |
| +3 min | 23 | $0.511 | $-0.192 | 34.8 | 26.1 | -1.471 (+/- 0.889) |
| +5 min | 19 | $-0.981 | $-1.719 | 42.1 | 10.5 | -3.708 (+/- 1.706) |
| +10 min | 18 | $1.447 | $0.751 | 55.6 | 27.8 | -0.881 (+/- 2.075) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

25 trades: avg gross $-1.927, avg net $-2.659, win 24.0%, target 8.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
