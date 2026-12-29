# Random-entry baseline

Generated 2026-12-29T15:31:24+00:00. 16 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.018 | $0.29 | 56.2 | 25.0 |
| Random: A_same_symbol_day | $0.31 (5-95%: -1.853 to 2.756) | $-0.428 | 44.4 | 12.7 |
| Random: B_within_15_min | $2.555 (5-95%: 0.469 to 4.927) | $1.822 | 58.0 | 29.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.291
- B_within_15_min: p = 0.885

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 16 | $1.018 | $0.29 | 56.2 | 25.0 | - |
| +1 min | 15 | $-0.406 | $-1.166 | 40.0 | 20.0 | -1.163 (+/- 1.107) |
| +2 min | 16 | $-1.123 | $-1.852 | 31.2 | 12.5 | -2.141 (+/- 1.519) |
| +3 min | 14 | $-0.773 | $-1.453 | 21.4 | 14.3 | -0.71 (+/- 1.19) |
| +5 min | 10 | $-0.803 | $-1.597 | 40.0 | 10.0 | -0.283 (+/- 2.153) |
| +10 min | 9 | $1.68 | $0.965 | 55.6 | 22.2 | +3.359 (+/- 2.085) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

16 trades: avg gross $-0.826, avg net $-1.554, win 37.5%, target 6.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
