# Random-entry baseline

Generated 2026-12-02T17:30:59+00:00. 28 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.595 | $-0.133 | 42.9 | 32.1 |
| Random: A_same_symbol_day | $-0.04 (5-95%: -1.988 to 2.048) | $-0.768 | 39.1 | 25.1 |
| Random: B_within_15_min | $1.773 (5-95%: -0.273 to 3.822) | $1.044 | 50.4 | 38.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.288
- B_within_15_min: p = 0.844

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 28 | $0.595 | $-0.133 | 42.9 | 32.1 | - |
| +1 min | 28 | $-1.018 | $-1.746 | 35.7 | 21.4 | -1.613 (+/- 1.433) |
| +2 min | 28 | $-0.797 | $-1.525 | 32.1 | 21.4 | -1.392 (+/- 1.191) |
| +3 min | 28 | $-0.822 | $-1.548 | 35.7 | 21.4 | -1.417 (+/- 1.236) |
| +5 min | 28 | $-1.731 | $-2.458 | 28.6 | 17.9 | -2.326 (+/- 1.56) |
| +10 min | 25 | $0.045 | $-0.662 | 36.0 | 28.0 | -1.302 (+/- 1.814) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

28 trades: avg gross $0.838, avg net $0.11, win 46.4%, target 32.1%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
