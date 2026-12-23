# Random-entry baseline

Generated 2026-12-23T20:31:31+00:00. 34 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.887 | $1.082 | 58.8 | 35.3 |
| Random: A_same_symbol_day | $0.166 (5-95%: -1.481 to 1.883) | $-0.646 | 42.1 | 17.7 |
| Random: B_within_15_min | $2.579 (5-95%: 0.906 to 4.159) | $1.771 | 56.2 | 38.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.051
- B_within_15_min: p = 0.752

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 34 | $1.887 | $1.082 | 58.8 | 35.3 | - |
| +1 min | 34 | $0.655 | $-0.15 | 47.1 | 26.5 | -1.232 (+/- 0.864) |
| +2 min | 34 | $0.563 | $-0.243 | 44.1 | 26.5 | -1.325 (+/- 1.131) |
| +3 min | 32 | $0.397 | $-0.393 | 37.5 | 28.1 | -1.072 (+/- 0.991) |
| +5 min | 28 | $-1.727 | $-2.553 | 32.1 | 10.7 | -3.628 (+/- 1.523) |
| +10 min | 27 | $0.394 | $-0.408 | 44.4 | 22.2 | -1.211 (+/- 1.621) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

34 trades: avg gross $-0.443, avg net $-1.248, win 32.4%, target 23.5%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
