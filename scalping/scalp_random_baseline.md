# Random-entry baseline

Generated 2026-12-09T20:31:21+00:00. 23 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.711 | $0.005 | 39.1 | 30.4 |
| Random: A_same_symbol_day | $-0.081 (5-95%: -2.053 to 2.145) | $-0.789 | 39.0 | 22.3 |
| Random: B_within_15_min | $1.741 (5-95%: -0.502 to 4.121) | $1.034 | 50.1 | 37.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.267
- B_within_15_min: p = 0.763

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 23 | $0.711 | $0.005 | 39.1 | 30.4 | - |
| +1 min | 23 | $-0.401 | $-1.107 | 34.8 | 17.4 | -1.112 (+/- 1.263) |
| +2 min | 21 | $-1.903 | $-2.592 | 23.8 | 14.3 | -2.628 (+/- 1.724) |
| +3 min | 20 | $-1.45 | $-2.134 | 30.0 | 20.0 | -1.811 (+/- 1.977) |
| +5 min | 19 | $0.032 | $-0.674 | 42.1 | 26.3 | +0.188 (+/- 2.252) |
| +10 min | 19 | $-0.583 | $-1.288 | 31.6 | 21.1 | -0.427 (+/- 2.326) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

23 trades: avg gross $-0.733, avg net $-1.44, win 39.1%, target 17.4%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
