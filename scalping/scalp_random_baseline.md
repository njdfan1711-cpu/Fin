# Random-entry baseline

Generated 2026-12-11T17:31:27+00:00. 31 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.958 | $1.217 | 51.6 | 35.5 |
| Random: A_same_symbol_day | $-0.034 (5-95%: -1.944 to 1.952) | $-0.776 | 39.3 | 23.7 |
| Random: B_within_15_min | $3.075 (5-95%: 1.248 to 4.933) | $2.33 | 58.4 | 46.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.051
- B_within_15_min: p = 0.831

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 31 | $1.958 | $1.217 | 51.6 | 35.5 | - |
| +1 min | 30 | $-0.016 | $-0.773 | 40.0 | 20.0 | -1.699 (+/- 0.861) |
| +2 min | 26 | $0.222 | $-0.554 | 38.5 | 26.9 | -1.11 (+/- 1.538) |
| +3 min | 25 | $0.472 | $-0.305 | 44.0 | 24.0 | -0.594 (+/- 1.856) |
| +5 min | 21 | $1.349 | $0.61 | 52.4 | 33.3 | +1.979 (+/- 2.012) |
| +10 min | 20 | $1.218 | $0.483 | 45.0 | 30.0 | +1.997 (+/- 2.35) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

31 trades: avg gross $-1.299, avg net $-2.039, win 32.3%, target 19.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
