# Random-entry baseline

Generated 2026-12-09T17:31:18+00:00. 21 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.311 | $0.629 | 42.9 | 33.3 |
| Random: A_same_symbol_day | $-0.169 (5-95%: -2.319 to 2.149) | $-0.851 | 38.4 | 21.0 |
| Random: B_within_15_min | $1.861 (5-95%: -0.535 to 4.26) | $1.18 | 51.1 | 37.5 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.146
- B_within_15_min: p = 0.658

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 21 | $1.311 | $0.629 | 42.9 | 33.3 | - |
| +1 min | 21 | $0.093 | $-0.589 | 38.1 | 19.0 | -1.218 (+/- 1.383) |
| +2 min | 19 | $-1.516 | $-2.176 | 26.3 | 15.8 | -2.906 (+/- 1.899) |
| +3 min | 18 | $-0.991 | $-1.645 | 33.3 | 22.2 | -2.013 (+/- 2.197) |
| +5 min | 17 | $-1.105 | $-1.782 | 35.3 | 17.6 | -1.589 (+/- 2.12) |
| +10 min | 17 | $-1.795 | $-2.471 | 23.5 | 11.8 | -2.279 (+/- 2.182) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

21 trades: avg gross $-0.271, avg net $-0.953, win 42.9%, target 19.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
