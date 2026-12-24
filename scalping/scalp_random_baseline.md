# Random-entry baseline

Generated 2026-12-24T16:31:25+00:00. 28 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.338 | $0.622 | 53.6 | 28.6 |
| Random: A_same_symbol_day | $0.563 (5-95%: -1.209 to 2.343) | $-0.161 | 45.9 | 17.1 |
| Random: B_within_15_min | $2.243 (5-95%: 0.538 to 4.053) | $1.524 | 55.0 | 32.8 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.247
- B_within_15_min: p = 0.789

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 28 | $1.338 | $0.622 | 53.6 | 28.6 | - |
| +1 min | 27 | $0.542 | $-0.154 | 48.1 | 22.2 | -0.869 (+/- 0.886) |
| +2 min | 27 | $0.409 | $-0.287 | 44.4 | 22.2 | -1.001 (+/- 0.893) |
| +3 min | 25 | $-0.337 | $-1.003 | 32.0 | 20.0 | -1.174 (+/- 0.911) |
| +5 min | 22 | $-1.626 | $-2.303 | 36.4 | 4.5 | -2.658 (+/- 1.617) |
| +10 min | 20 | $0.817 | $0.173 | 50.0 | 20.0 | +0.654 (+/- 1.721) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

28 trades: avg gross $-0.922, avg net $-1.639, win 32.1%, target 10.7%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
