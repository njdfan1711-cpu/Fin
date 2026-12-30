# Random-entry baseline

Generated 2026-12-30T20:31:40+00:00. 20 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $-0.11 | $-0.812 | 40.0 | 20.0 |
| Random: A_same_symbol_day | $0.048 (5-95%: -1.766 to 2.101) | $-0.663 | 42.9 | 11.2 |
| Random: B_within_15_min | $1.468 (5-95%: -0.276 to 3.326) | $0.763 | 49.6 | 24.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.539
- B_within_15_min: p = 0.929

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 20 | $-0.11 | $-0.812 | 40.0 | 20.0 | - |
| +1 min | 19 | $0.211 | $-0.461 | 47.4 | 21.1 | +0.295 (+/- 1.271) |
| +2 min | 19 | $-0.417 | $-1.089 | 42.1 | 15.8 | -0.333 (+/- 1.614) |
| +3 min | 17 | $-0.088 | $-0.714 | 35.3 | 17.6 | +1.015 (+/- 1.353) |
| +5 min | 15 | $-0.443 | $-1.069 | 40.0 | 13.3 | +0.504 (+/- 1.819) |
| +10 min | 14 | $-0.396 | $-0.959 | 35.7 | 7.1 | +1.326 (+/- 1.181) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

20 trades: avg gross $0.264, avg net $-0.438, win 40.0%, target 15.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
