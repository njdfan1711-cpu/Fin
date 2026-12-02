# Random-entry baseline

Generated 2026-12-02T20:31:13+00:00. 32 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.349 | $-1.046 | 37.5 | 25.0 |
| Random: A_same_symbol_day | $0.097 (5-95%: -1.648 to 2.063) | $-0.6 | 40.2 | 24.9 |
| Random: B_within_15_min | $2.034 (5-95%: 0.183 to 3.859) | $1.336 | 52.8 | 39.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.627
- B_within_15_min: p = 0.985

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 32 | $-0.349 | $-1.046 | 37.5 | 25.0 | - |
| +1 min | 32 | $-0.336 | $-1.034 | 37.5 | 21.9 | +0.013 (+/- 1.029) |
| +2 min | 32 | $-0.4 | $-1.097 | 37.5 | 21.9 | -0.051 (+/- 0.777) |
| +3 min | 32 | $-0.463 | $-1.159 | 40.6 | 15.6 | -0.114 (+/- 1.096) |
| +5 min | 30 | $0.575 | $-0.133 | 43.3 | 26.7 | +1.62 (+/- 1.519) |
| +10 min | 28 | $-0.067 | $-0.762 | 35.7 | 25.0 | +0.668 (+/- 1.372) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

32 trades: avg gross $0.107, avg net $-0.59, win 40.6%, target 28.1%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
