# Random-entry baseline

Generated 2026-12-08T16:31:13+00:00. 24 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.015 | $-0.793 | 37.5 | 25.0 |
| Random: A_same_symbol_day | $-0.221 (5-95%: -2.344 to 1.977) | $-1.031 | 37.3 | 23.3 |
| Random: B_within_15_min | $1.912 (5-95%: -0.304 to 4.197) | $1.105 | 50.5 | 40.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.424
- B_within_15_min: p = 0.915

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 24 | $0.015 | $-0.793 | 37.5 | 25.0 | - |
| +1 min | 24 | $-0.893 | $-1.701 | 33.3 | 16.7 | -0.909 (+/- 1.55) |
| +2 min | 22 | $-1.543 | $-2.343 | 27.3 | 18.2 | -1.508 (+/- 1.854) |
| +3 min | 21 | $-0.955 | $-1.757 | 33.3 | 23.8 | -0.538 (+/- 2.045) |
| +5 min | 20 | $-2.209 | $-3.038 | 20.0 | 15.0 | -1.262 (+/- 2.139) |
| +10 min | 19 | $-1.006 | $-1.807 | 26.3 | 21.1 | -0.283 (+/- 2.053) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

24 trades: avg gross $0.893, avg net $0.085, win 50.0%, target 29.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
