# Random-entry baseline

Generated 2026-12-11T19:31:10+00:00. 32 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.881 | $1.149 | 50.0 | 34.4 |
| Random: A_same_symbol_day | $-0.083 (5-95%: -1.888 to 1.743) | $-0.818 | 38.8 | 23.3 |
| Random: B_within_15_min | $3.108 (5-95%: 1.231 to 4.942) | $2.371 | 58.7 | 46.7 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.038
- B_within_15_min: p = 0.855

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 32 | $1.881 | $1.149 | 50.0 | 34.4 | - |
| +1 min | 31 | $-0.079 | $-0.827 | 38.7 | 19.4 | -1.691 (+/- 0.833) |
| +2 min | 27 | $-0.006 | $-0.771 | 37.0 | 25.9 | -1.27 (+/- 1.488) |
| +3 min | 26 | $0.435 | $-0.331 | 42.3 | 23.1 | -0.571 (+/- 1.783) |
| +5 min | 22 | $1.154 | $0.426 | 50.0 | 31.8 | +1.778 (+/- 1.929) |
| +10 min | 21 | $1.032 | $0.308 | 42.9 | 28.6 | +1.797 (+/- 2.244) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

32 trades: avg gross $-1.243, avg net $-1.975, win 34.4%, target 18.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
