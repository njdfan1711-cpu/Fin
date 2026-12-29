# Random-entry baseline

Generated 2026-12-29T20:31:27+00:00. 16 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.018 | $0.29 | 56.2 | 25.0 |
| Random: A_same_symbol_day | $0.238 (5-95%: -1.785 to 2.407) | $-0.501 | 44.6 | 11.4 |
| Random: B_within_15_min | $2.432 (5-95%: 0.27 to 4.695) | $1.699 | 56.7 | 29.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.272
- B_within_15_min: p = 0.845

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 16 | $1.018 | $0.29 | 56.2 | 25.0 | - |
| +1 min | 16 | $-0.235 | $-0.964 | 43.8 | 18.8 | -1.253 (+/- 1.039) |
| +2 min | 16 | $-1.123 | $-1.852 | 31.2 | 12.5 | -2.141 (+/- 1.519) |
| +3 min | 14 | $-0.773 | $-1.453 | 21.4 | 14.3 | -0.71 (+/- 1.19) |
| +5 min | 11 | $-0.957 | $-1.703 | 36.4 | 9.1 | -0.933 (+/- 2.053) |
| +10 min | 10 | $1.197 | $0.526 | 50.0 | 20.0 | +2.215 (+/- 2.188) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

16 trades: avg gross $-0.826, avg net $-1.554, win 37.5%, target 6.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
