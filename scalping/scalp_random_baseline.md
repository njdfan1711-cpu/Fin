# Random-entry baseline

Generated 2026-12-15T16:31:43+00:00. 33 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.337 | $0.558 | 48.5 | 33.3 |
| Random: A_same_symbol_day | $-0.288 (5-95%: -2.11 to 1.598) | $-1.07 | 37.6 | 22.5 |
| Random: B_within_15_min | $2.627 (5-95%: 0.663 to 4.425) | $1.843 | 55.4 | 45.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.074
- B_within_15_min: p = 0.864

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 33 | $1.337 | $0.558 | 48.5 | 33.3 | - |
| +1 min | 32 | $-0.723 | $-1.518 | 34.4 | 18.8 | -1.783 (+/- 0.831) |
| +2 min | 30 | $0.913 | $0.089 | 43.3 | 33.3 | +0.273 (+/- 1.471) |
| +3 min | 30 | $0.588 | $-0.236 | 43.3 | 26.7 | -0.052 (+/- 1.612) |
| +5 min | 26 | $0.206 | $-0.585 | 46.2 | 26.9 | +1.012 (+/- 1.756) |
| +10 min | 25 | $0.576 | $-0.214 | 44.0 | 24.0 | +1.508 (+/- 1.849) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

33 trades: avg gross $-0.539, avg net $-1.318, win 33.3%, target 30.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
