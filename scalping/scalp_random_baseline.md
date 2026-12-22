# Random-entry baseline

Generated 2026-12-22T19:31:27+00:00. 30 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.602 | $0.812 | 53.3 | 36.7 |
| Random: A_same_symbol_day | $0.005 (5-95%: -1.846 to 1.942) | $-0.794 | 40.0 | 21.3 |
| Random: B_within_15_min | $1.562 (5-95%: -0.31 to 3.471) | $0.768 | 47.9 | 39.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.084
- B_within_15_min: p = 0.487

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 30 | $1.602 | $0.812 | 53.3 | 36.7 | - |
| +1 min | 30 | $0.503 | $-0.288 | 43.3 | 30.0 | -1.099 (+/- 0.787) |
| +2 min | 30 | $0.08 | $-0.711 | 36.7 | 30.0 | -1.522 (+/- 1.056) |
| +3 min | 28 | $-0.596 | $-1.367 | 32.1 | 28.6 | -1.699 (+/- 1.067) |
| +5 min | 27 | $-2.203 | $-2.985 | 25.9 | 11.1 | -3.245 (+/- 1.504) |
| +10 min | 26 | $-0.93 | $-1.722 | 34.6 | 19.2 | -1.646 (+/- 1.624) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

30 trades: avg gross $0.008, avg net $-0.782, win 36.7%, target 30.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
