# Random-entry baseline

Generated 2026-12-15T14:31:26+00:00. 22 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.91 | $1.177 | 50.0 | 40.9 |
| Random: A_same_symbol_day | $-0.166 (5-95%: -2.484 to 2.402) | $-0.901 | 38.1 | 23.5 |
| Random: B_within_15_min | $2.751 (5-95%: 0.397 to 4.987) | $2.015 | 54.6 | 48.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.086
- B_within_15_min: p = 0.726

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 22 | $1.91 | $1.177 | 50.0 | 40.9 | - |
| +1 min | 22 | $0.452 | $-0.281 | 45.5 | 27.3 | -1.458 (+/- 1.335) |
| +2 min | 20 | $-1.112 | $-1.881 | 30.0 | 25.0 | -2.478 (+/- 1.721) |
| +3 min | 20 | $-1.265 | $-2.034 | 35.0 | 20.0 | -2.631 (+/- 2.06) |
| +5 min | 17 | $1.049 | $0.285 | 41.2 | 35.3 | +1.28 (+/- 2.368) |
| +10 min | 16 | $1.693 | $0.896 | 43.8 | 37.5 | +2.566 (+/- 2.172) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

22 trades: avg gross $-2.15, avg net $-2.883, win 22.7%, target 18.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
