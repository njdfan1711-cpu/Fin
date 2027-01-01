# Random-entry baseline

Generated 2027-01-01T15:31:28+00:00. 32 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-1.24 | $-1.948 | 34.4 | 12.5 |
| Random: A_same_symbol_day | $-0.188 (5-95%: -1.69 to 1.469) | $-0.894 | 40.4 | 13.1 |
| Random: B_within_15_min | $2.029 (5-95%: 0.398 to 3.622) | $1.323 | 53.3 | 30.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.868
- B_within_15_min: p = 1.0

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 32 | $-1.24 | $-1.948 | 34.4 | 12.5 | - |
| +1 min | 30 | $-0.894 | $-1.587 | 36.7 | 13.3 | +0.209 (+/- 0.978) |
| +2 min | 30 | $-0.194 | $-0.887 | 40.0 | 13.3 | +0.908 (+/- 0.978) |
| +3 min | 28 | $-0.272 | $-0.953 | 32.1 | 14.3 | +0.497 (+/- 0.987) |
| +5 min | 25 | $0.643 | $-0.022 | 48.0 | 24.0 | +1.742 (+/- 1.295) |
| +10 min | 22 | $0.717 | $0.055 | 45.5 | 18.2 | +2.025 (+/- 1.179) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

32 trades: avg gross $0.471, avg net $-0.237, win 46.9%, target 18.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
