# Random-entry baseline

Generated 2026-12-31T19:31:25+00:00. 18 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.703 | $-1.398 | 38.9 | 16.7 |
| Random: A_same_symbol_day | $-0.214 (5-95%: -2.205 to 1.856) | $-0.907 | 40.2 | 11.6 |
| Random: B_within_15_min | $2.86 (5-95%: 0.866 to 5.004) | $2.165 | 59.5 | 34.5 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.63
- B_within_15_min: p = 0.999

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 18 | $-0.703 | $-1.398 | 38.9 | 16.7 | - |
| +1 min | 18 | $-0.491 | $-1.186 | 38.9 | 16.7 | +0.212 (+/- 1.354) |
| +2 min | 18 | $0.521 | $-0.175 | 44.4 | 22.2 | +1.224 (+/- 1.304) |
| +3 min | 18 | $0.344 | $-0.351 | 33.3 | 22.2 | +1.047 (+/- 1.281) |
| +5 min | 16 | $0.518 | $-0.186 | 43.8 | 25.0 | +1.025 (+/- 1.937) |
| +10 min | 15 | $0.736 | $0.086 | 46.7 | 20.0 | +1.937 (+/- 1.5) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

18 trades: avg gross $-0.974, avg net $-1.669, win 38.9%, target 5.6%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
