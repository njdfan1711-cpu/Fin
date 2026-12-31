# Random-entry baseline

Generated 2026-12-31T15:31:30+00:00. 17 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.425 | $-1.129 | 41.2 | 17.6 |
| Random: A_same_symbol_day | $-0.103 (5-95%: -2.309 to 2.085) | $-0.806 | 41.1 | 12.7 |
| Random: B_within_15_min | $2.937 (5-95%: 0.725 to 5.233) | $2.233 | 59.6 | 34.4 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.597
- B_within_15_min: p = 0.997

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 17 | $-0.425 | $-1.129 | 41.2 | 17.6 | - |
| +1 min | 17 | $-0.2 | $-0.905 | 41.2 | 17.6 | +0.225 (+/- 1.437) |
| +2 min | 17 | $0.871 | $0.166 | 47.1 | 23.5 | +1.296 (+/- 1.381) |
| +3 min | 17 | $0.684 | $-0.021 | 35.3 | 23.5 | +1.109 (+/- 1.357) |
| +5 min | 15 | $0.914 | $0.199 | 46.7 | 26.7 | +1.093 (+/- 2.069) |
| +10 min | 14 | $1.176 | $0.518 | 50.0 | 21.4 | +2.076 (+/- 1.605) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

17 trades: avg gross $-0.712, avg net $-1.416, win 41.2%, target 5.9%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
