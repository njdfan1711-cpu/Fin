# Random-entry baseline

Generated 2026-12-18T20:31:26+00:00. 33 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.392 | $-0.354 | 45.5 | 30.3 |
| Random: A_same_symbol_day | $-0.145 (5-95%: -2.029 to 1.732) | $-0.893 | 38.1 | 21.7 |
| Random: B_within_15_min | $1.312 (5-95%: -0.556 to 3.152) | $0.566 | 46.2 | 38.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.334
- B_within_15_min: p = 0.772

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 33 | $0.392 | $-0.354 | 45.5 | 30.3 | - |
| +1 min | 33 | $-1.026 | $-1.771 | 33.3 | 21.2 | -1.418 (+/- 0.846) |
| +2 min | 33 | $-1.094 | $-1.839 | 30.3 | 24.2 | -1.485 (+/- 1.254) |
| +3 min | 33 | $-1.461 | $-2.206 | 27.3 | 24.2 | -1.853 (+/- 1.427) |
| +5 min | 31 | $-2.563 | $-3.323 | 22.6 | 12.9 | -2.553 (+/- 1.52) |
| +10 min | 31 | $-0.311 | $-1.072 | 38.7 | 25.8 | -0.301 (+/- 1.577) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

33 trades: avg gross $0.69, avg net $-0.055, win 42.4%, target 36.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
