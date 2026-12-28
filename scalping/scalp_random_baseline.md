# Random-entry baseline

Generated 2026-12-28T17:31:32+00:00. 17 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.944 | $0.247 | 52.9 | 29.4 |
| Random: A_same_symbol_day | $0.354 (5-95%: -1.616 to 2.611) | $-0.353 | 45.2 | 11.8 |
| Random: B_within_15_min | $2.68 (5-95%: 0.539 to 4.764) | $1.979 | 59.3 | 30.5 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.325
- B_within_15_min: p = 0.917

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 17 | $0.944 | $0.247 | 52.9 | 29.4 | - |
| +1 min | 17 | $0.4 | $-0.297 | 47.1 | 23.5 | -0.544 (+/- 1.118) |
| +2 min | 17 | $0.169 | $-0.529 | 41.2 | 17.6 | -0.775 (+/- 1.487) |
| +3 min | 15 | $-0.011 | $-0.659 | 26.7 | 20.0 | +0.064 (+/- 0.834) |
| +5 min | 11 | $-0.234 | $-0.923 | 45.5 | 9.1 | -0.698 (+/- 1.991) |
| +10 min | 10 | $0.689 | $0.08 | 50.0 | 20.0 | +1.169 (+/- 2.704) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

17 trades: avg gross $-0.742, avg net $-1.438, win 35.3%, target 5.9%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
