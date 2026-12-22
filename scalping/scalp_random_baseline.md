# Random-entry baseline

Generated 2026-12-22T20:31:14+00:00. 33 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.591 | $0.806 | 54.5 | 36.4 |
| Random: A_same_symbol_day | $0.032 (5-95%: -1.66 to 1.759) | $-0.761 | 40.7 | 18.7 |
| Random: B_within_15_min | $2.016 (5-95%: 0.223 to 3.789) | $1.228 | 51.3 | 39.0 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.068
- B_within_15_min: p = 0.66

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 33 | $1.591 | $0.806 | 54.5 | 36.4 | - |
| +1 min | 33 | $0.637 | $-0.149 | 45.5 | 30.3 | -0.954 (+/- 0.755) |
| +2 min | 33 | $0.168 | $-0.618 | 39.4 | 27.3 | -1.423 (+/- 1.146) |
| +3 min | 31 | $0.007 | $-0.761 | 35.5 | 29.0 | -1.132 (+/- 0.992) |
| +5 min | 29 | $-2.112 | $-2.903 | 27.6 | 10.3 | -3.389 (+/- 1.485) |
| +10 min | 29 | $-0.556 | $-1.347 | 37.9 | 20.7 | -1.832 (+/- 1.557) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

33 trades: avg gross $0.107, avg net $-0.679, win 36.4%, target 30.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
