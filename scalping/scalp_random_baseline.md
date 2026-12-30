# Random-entry baseline

Generated 2026-12-30T18:31:07+00:00. 17 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.879 | $0.174 | 52.9 | 23.5 |
| Random: A_same_symbol_day | $0.073 (5-95%: -2.061 to 2.178) | $-0.642 | 43.2 | 11.6 |
| Random: B_within_15_min | $2.597 (5-95%: 0.538 to 4.627) | $1.888 | 57.7 | 31.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.278
- B_within_15_min: p = 0.911

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 17 | $0.879 | $0.174 | 52.9 | 23.5 | - |
| +1 min | 17 | $0.884 | $0.178 | 52.9 | 23.5 | +0.005 (+/- 1.444) |
| +2 min | 17 | $0.104 | $-0.603 | 41.2 | 17.6 | -0.776 (+/- 1.826) |
| +3 min | 15 | $0.547 | $-0.111 | 33.3 | 20.0 | +0.695 (+/- 1.606) |
| +5 min | 12 | $-0.133 | $-0.845 | 41.7 | 16.7 | +0.002 (+/- 2.219) |
| +10 min | 11 | $0.105 | $-0.535 | 45.5 | 9.1 | +1.153 (+/- 1.496) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

17 trades: avg gross $-1.248, avg net $-1.952, win 35.3%, target 5.9%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
