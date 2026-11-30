# Random-entry baseline

Generated 2026-11-30T19:31:14+00:00. 22 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.849 | $0.197 | 45.5 | 31.8 |
| Random: A_same_symbol_day | $-0.003 (5-95%: -2.227 to 2.319) | $-0.655 | 39.5 | 23.9 |
| Random: B_within_15_min | $1.594 (5-95%: -0.557 to 3.636) | $0.942 | 50.0 | 35.5 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.288
- B_within_15_min: p = 0.716

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 22 | $0.849 | $0.197 | 45.5 | 31.8 | - |
| +1 min | 22 | $-1.516 | $-2.168 | 31.8 | 18.2 | -2.365 (+/- 1.151) |
| +2 min | 22 | $-1.279 | $-1.931 | 31.8 | 18.2 | -2.127 (+/- 1.185) |
| +3 min | 22 | $-1.119 | $-1.77 | 36.4 | 18.2 | -1.968 (+/- 1.208) |
| +5 min | 22 | $-1.381 | $-2.033 | 31.8 | 18.2 | -2.23 (+/- 1.537) |
| +10 min | 20 | $0.611 | $-0.04 | 40.0 | 30.0 | -0.912 (+/- 2.171) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

22 trades: avg gross $1.46, avg net $0.808, win 50.0%, target 36.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
