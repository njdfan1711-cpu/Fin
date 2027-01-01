# Random-entry baseline

Generated 2027-01-01T14:31:23+00:00. 25 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.482 | $-0.311 | 48.0 | 20.0 |
| Random: A_same_symbol_day | $-0.146 (5-95%: -2.085 to 1.879) | $-0.937 | 40.2 | 14.6 |
| Random: B_within_15_min | $2.747 (5-95%: 0.898 to 4.729) | $1.955 | 58.0 | 35.9 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.289
- B_within_15_min: p = 0.979

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 25 | $0.482 | $-0.311 | 48.0 | 20.0 | - |
| +1 min | 25 | $-0.258 | $-1.05 | 40.0 | 16.0 | -0.739 (+/- 1.365) |
| +2 min | 24 | $0.77 | $-0.032 | 45.8 | 16.7 | +0.234 (+/- 1.427) |
| +3 min | 23 | $0.444 | $-0.329 | 34.8 | 17.4 | -0.357 (+/- 1.409) |
| +5 min | 19 | $1.663 | $0.868 | 52.6 | 31.6 | +1.552 (+/- 1.683) |
| +10 min | 18 | $1.18 | $0.425 | 50.0 | 22.2 | +1.613 (+/- 1.379) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

25 trades: avg gross $-1.98, avg net $-2.772, win 32.0%, target 4.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
