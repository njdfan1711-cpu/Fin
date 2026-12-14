# Random-entry baseline

Generated 2026-12-14T20:31:34+00:00. 33 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.471 | $0.758 | 48.5 | 33.3 |
| Random: A_same_symbol_day | $-0.133 (5-95%: -1.994 to 1.711) | $-0.847 | 38.6 | 23.2 |
| Random: B_within_15_min | $3.154 (5-95%: 1.38 to 4.966) | $2.437 | 58.9 | 46.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.077
- B_within_15_min: p = 0.94

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 33 | $1.471 | $0.758 | 48.5 | 33.3 | - |
| +1 min | 32 | $0.051 | $-0.676 | 37.5 | 21.9 | -1.148 (+/- 0.726) |
| +2 min | 29 | $0.899 | $0.164 | 44.8 | 31.0 | -0.063 (+/- 1.45) |
| +3 min | 29 | $0.649 | $-0.086 | 44.8 | 24.1 | -0.313 (+/- 1.626) |
| +5 min | 24 | $0.271 | $-0.431 | 45.8 | 25.0 | +1.207 (+/- 1.674) |
| +10 min | 23 | $0.355 | $-0.343 | 39.1 | 21.7 | +1.433 (+/- 1.969) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

33 trades: avg gross $-1.094, avg net $-1.807, win 33.3%, target 21.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
