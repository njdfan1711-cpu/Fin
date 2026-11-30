# Random-entry baseline

Generated 2026-11-30T16:31:10+00:00. 25 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.223 | $-0.88 | 36.0 | 28.0 |
| Random: A_same_symbol_day | $0.1 (5-95%: -2.05 to 2.304) | $-0.557 | 39.6 | 26.2 |
| Random: B_within_15_min | $1.802 (5-95%: -0.2 to 3.794) | $1.146 | 51.1 | 38.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.587
- B_within_15_min: p = 0.952

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 25 | $-0.223 | $-0.88 | 36.0 | 28.0 | - |
| +1 min | 25 | $-0.921 | $-1.578 | 32.0 | 20.0 | -0.698 (+/- 0.632) |
| +2 min | 25 | $-0.972 | $-1.628 | 32.0 | 20.0 | -0.748 (+/- 0.726) |
| +3 min | 25 | $-1.173 | $-1.828 | 36.0 | 12.0 | -0.95 (+/- 1.21) |
| +5 min | 23 | $0.722 | $0.055 | 47.8 | 30.4 | +1.842 (+/- 1.682) |
| +10 min | 22 | $0.65 | $-0.027 | 40.9 | 31.8 | +1.569 (+/- 1.813) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

25 trades: avg gross $0.545, avg net $-0.111, win 44.0%, target 32.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
