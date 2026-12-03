# Random-entry baseline

Generated 2026-12-03T18:31:25+00:00. 27 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.524 | $-1.311 | 33.3 | 25.9 |
| Random: A_same_symbol_day | $-0.017 (5-95%: -2.021 to 2.161) | $-0.805 | 39.0 | 24.0 |
| Random: B_within_15_min | $1.946 (5-95%: -0.207 to 3.968) | $1.158 | 51.0 | 40.5 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.649
- B_within_15_min: p = 0.971

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 27 | $-0.524 | $-1.311 | 33.3 | 25.9 | - |
| +1 min | 27 | $-1.586 | $-2.373 | 29.6 | 18.5 | -1.062 (+/- 1.374) |
| +2 min | 27 | $-1.41 | $-2.198 | 25.9 | 18.5 | -0.886 (+/- 1.109) |
| +3 min | 27 | $-0.988 | $-1.774 | 33.3 | 22.2 | -0.464 (+/- 1.287) |
| +5 min | 27 | $-1.828 | $-2.615 | 25.9 | 18.5 | -1.305 (+/- 1.64) |
| +10 min | 24 | $0.105 | $-0.669 | 33.3 | 33.3 | -0.015 (+/- 1.878) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

27 trades: avg gross $1.36, avg net $0.573, win 51.9%, target 33.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
