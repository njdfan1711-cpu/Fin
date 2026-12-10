# Random-entry baseline

Generated 2026-12-10T20:31:28+00:00. 30 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.456 | $1.732 | 53.3 | 40.0 |
| Random: A_same_symbol_day | $-0.051 (5-95%: -2.021 to 1.898) | $-0.778 | 39.0 | 23.3 |
| Random: B_within_15_min | $2.765 (5-95%: 0.841 to 4.567) | $2.036 | 56.2 | 45.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.019
- B_within_15_min: p = 0.616

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 30 | $2.456 | $1.732 | 53.3 | 40.0 | - |
| +1 min | 29 | $0.61 | $-0.13 | 44.8 | 24.1 | -1.579 (+/- 1.121) |
| +2 min | 25 | $-0.393 | $-1.151 | 32.0 | 24.0 | -2.298 (+/- 1.454) |
| +3 min | 24 | $-0.94 | $-1.697 | 33.3 | 16.7 | -2.591 (+/- 1.683) |
| +5 min | 20 | $0.122 | $-0.593 | 45.0 | 25.0 | +0.134 (+/- 2.137) |
| +10 min | 19 | $-0.562 | $-1.271 | 31.6 | 21.1 | -0.426 (+/- 2.327) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

30 trades: avg gross $-1.903, avg net $-2.627, win 30.0%, target 13.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
