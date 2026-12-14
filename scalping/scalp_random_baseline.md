# Random-entry baseline

Generated 2026-12-14T17:31:15+00:00. 27 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.552 | $-0.153 | 40.7 | 33.3 |
| Random: A_same_symbol_day | $-0.232 (5-95%: -2.246 to 1.827) | $-0.939 | 37.5 | 23.1 |
| Random: B_within_15_min | $2.958 (5-95%: 1.081 to 4.787) | $2.251 | 56.7 | 48.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.264
- B_within_15_min: p = 0.985

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 27 | $0.552 | $-0.153 | 40.7 | 33.3 | - |
| +1 min | 27 | $-0.474 | $-1.179 | 37.0 | 22.2 | -1.027 (+/- 1.108) |
| +2 min | 24 | $-1.583 | $-2.334 | 25.0 | 20.8 | -1.835 (+/- 1.467) |
| +3 min | 24 | $-1.445 | $-2.196 | 33.3 | 16.7 | -1.698 (+/- 1.782) |
| +5 min | 21 | $1.042 | $0.298 | 42.9 | 33.3 | +2.242 (+/- 2.042) |
| +10 min | 19 | $1.258 | $0.483 | 42.1 | 31.6 | +2.866 (+/- 1.896) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

27 trades: avg gross $-0.464, avg net $-1.17, win 37.0%, target 22.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
