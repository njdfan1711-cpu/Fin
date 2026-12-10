# Random-entry baseline

Generated 2026-12-10T14:31:38+00:00. 29 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $2.734 | $1.996 | 55.2 | 41.4 |
| Random: A_same_symbol_day | $-0.045 (5-95%: -1.962 to 1.891) | $-0.786 | 39.0 | 23.5 |
| Random: B_within_15_min | $3.011 (5-95%: 1.081 to 4.851) | $2.269 | 58.1 | 46.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.011
- B_within_15_min: p = 0.61

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 29 | $2.734 | $1.996 | 55.2 | 41.4 | - |
| +1 min | 28 | $0.832 | $0.076 | 46.4 | 25.0 | -1.636 (+/- 1.16) |
| +2 min | 24 | $-0.176 | $-0.952 | 33.3 | 25.0 | -2.394 (+/- 1.512) |
| +3 min | 23 | $-0.737 | $-1.514 | 34.8 | 17.4 | -2.704 (+/- 1.754) |
| +5 min | 19 | $0.423 | $-0.312 | 47.4 | 26.3 | +0.141 (+/- 2.252) |
| +10 min | 18 | $-0.283 | $-1.013 | 33.3 | 22.2 | -0.451 (+/- 2.459) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

29 trades: avg gross $-2.307, avg net $-3.045, win 27.6%, target 10.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
