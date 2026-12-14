# Random-entry baseline

Generated 2026-12-14T16:31:28+00:00. 32 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.198 | $0.48 | 46.9 | 31.2 |
| Random: A_same_symbol_day | $-0.075 (5-95%: -1.844 to 1.942) | $-0.795 | 38.9 | 23.9 |
| Random: B_within_15_min | $3.237 (5-95%: 1.36 to 4.985) | $2.515 | 59.4 | 47.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.133
- B_within_15_min: p = 0.965

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 32 | $1.198 | $0.48 | 46.9 | 31.2 | - |
| +1 min | 31 | $-0.278 | $-1.01 | 35.5 | 19.4 | -1.185 (+/- 0.748) |
| +2 min | 28 | $0.565 | $-0.175 | 42.9 | 28.6 | -0.066 (+/- 1.503) |
| +3 min | 28 | $0.306 | $-0.435 | 42.9 | 21.4 | -0.325 (+/- 1.685) |
| +5 min | 23 | $0.539 | $-0.17 | 47.8 | 26.1 | +1.959 (+/- 1.562) |
| +10 min | 21 | $0.954 | $0.24 | 42.9 | 23.8 | +2.34 (+/- 1.973) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

32 trades: avg gross $-0.945, avg net $-1.663, win 34.4%, target 21.9%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
