# Random-entry baseline

Generated 2026-12-15T19:31:05+00:00. 33 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.479 | $0.688 | 48.5 | 39.4 |
| Random: A_same_symbol_day | $-0.357 (5-95%: -2.172 to 1.503) | $-1.152 | 36.2 | 23.1 |
| Random: B_within_15_min | $1.915 (5-95%: 0.038 to 3.645) | $1.122 | 48.8 | 44.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.055
- B_within_15_min: p = 0.639

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 33 | $1.479 | $0.688 | 48.5 | 39.4 | - |
| +1 min | 33 | $-0.076 | $-0.867 | 39.4 | 27.3 | -1.555 (+/- 0.999) |
| +2 min | 31 | $-0.701 | $-1.52 | 32.3 | 29.0 | -1.801 (+/- 1.358) |
| +3 min | 31 | $-0.859 | $-1.677 | 35.5 | 25.8 | -1.959 (+/- 1.519) |
| +5 min | 28 | $-0.326 | $-1.148 | 32.1 | 28.6 | -0.429 (+/- 1.786) |
| +10 min | 27 | $-0.138 | $-0.98 | 33.3 | 25.9 | +0.129 (+/- 1.708) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

33 trades: avg gross $-0.458, avg net $-1.248, win 33.3%, target 30.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
