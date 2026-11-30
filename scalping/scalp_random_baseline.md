# Random-entry baseline

Generated 2026-11-30T17:30:57+00:00. 22 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.849 | $0.197 | 45.5 | 31.8 |
| Random: A_same_symbol_day | $0.028 (5-95%: -2.297 to 2.347) | $-0.624 | 39.4 | 25.0 |
| Random: B_within_15_min | $1.65 (5-95%: -0.399 to 3.712) | $0.998 | 51.0 | 35.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.273
- B_within_15_min: p = 0.716

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 22 | $0.849 | $0.197 | 45.5 | 31.8 | - |
| +1 min | 22 | $-1.516 | $-2.168 | 31.8 | 18.2 | -2.365 (+/- 1.151) |
| +2 min | 22 | $-1.279 | $-1.931 | 31.8 | 18.2 | -2.127 (+/- 1.185) |
| +3 min | 22 | $-1.119 | $-1.77 | 36.4 | 18.2 | -1.968 (+/- 1.208) |
| +5 min | 22 | $-1.381 | $-2.033 | 31.8 | 18.2 | -2.23 (+/- 1.537) |
| +10 min | 19 | $0.752 | $0.105 | 42.1 | 31.6 | -0.664 (+/- 2.273) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

22 trades: avg gross $1.46, avg net $0.808, win 50.0%, target 36.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
