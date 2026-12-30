# Random-entry baseline

Generated 2026-12-30T14:31:27+00:00. 17 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.647 | $-0.094 | 47.1 | 23.5 |
| Random: A_same_symbol_day | $0.237 (5-95%: -1.918 to 2.41) | $-0.513 | 44.7 | 11.4 |
| Random: B_within_15_min | $1.367 (5-95%: -0.576 to 3.422) | $0.622 | 48.9 | 23.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.369
- B_within_15_min: p = 0.702

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 17 | $0.647 | $-0.094 | 47.1 | 23.5 | - |
| +1 min | 16 | $-0.183 | $-0.891 | 43.8 | 18.8 | -0.909 (+/- 1.038) |
| +2 min | 16 | $-0.988 | $-1.696 | 37.5 | 12.5 | -1.714 (+/- 1.522) |
| +3 min | 14 | $-0.62 | $-1.277 | 28.6 | 14.3 | -0.223 (+/- 1.124) |
| +5 min | 12 | $-1.191 | $-1.853 | 33.3 | 8.3 | -1.107 (+/- 1.732) |
| +10 min | 11 | $0.071 | $-0.514 | 36.4 | 9.1 | +1.064 (+/- 1.411) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

17 trades: avg gross $-0.034, avg net $-0.775, win 35.3%, target 11.8%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
