# Random-entry baseline

Generated 2026-12-02T18:31:12+00:00. 31 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.171 | $-0.877 | 38.7 | 25.8 |
| Random: A_same_symbol_day | $0.154 (5-95%: -1.799 to 1.93) | $-0.553 | 40.6 | 25.5 |
| Random: B_within_15_min | $1.965 (5-95%: 0.101 to 3.931) | $1.258 | 52.5 | 38.5 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.607
- B_within_15_min: p = 0.974

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 31 | $-0.171 | $-0.877 | 38.7 | 25.8 | - |
| +1 min | 31 | $-0.157 | $-0.864 | 38.7 | 22.6 | +0.013 (+/- 1.063) |
| +2 min | 31 | $-0.224 | $-0.93 | 38.7 | 22.6 | -0.053 (+/- 0.802) |
| +3 min | 31 | $-0.458 | $-1.163 | 41.9 | 16.1 | -0.287 (+/- 1.118) |
| +5 min | 29 | $0.639 | $-0.079 | 44.8 | 27.6 | +1.518 (+/- 1.569) |
| +10 min | 27 | $0.023 | $-0.682 | 37.0 | 25.9 | +0.568 (+/- 1.42) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

31 trades: avg gross $0.3, avg net $-0.407, win 41.9%, target 29.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
