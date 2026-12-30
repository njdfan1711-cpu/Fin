# Random-entry baseline

Generated 2026-12-30T15:31:31+00:00. 16 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $1.022 | $0.303 | 56.2 | 25.0 |
| Random: A_same_symbol_day | $0.07 (5-95%: -2.165 to 2.309) | $-0.659 | 42.7 | 12.7 |
| Random: B_within_15_min | $2.36 (5-95%: 0.208 to 4.546) | $1.636 | 55.7 | 30.6 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.243
- B_within_15_min: p = 0.843

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 16 | $1.022 | $0.303 | 56.2 | 25.0 | - |
| +1 min | 16 | $0.793 | $0.072 | 50.0 | 25.0 | -0.23 (+/- 1.517) |
| +2 min | 16 | $-0.096 | $-0.817 | 37.5 | 18.8 | -1.118 (+/- 1.909) |
| +3 min | 14 | $0.401 | $-0.27 | 28.6 | 21.4 | +0.46 (+/- 1.707) |
| +5 min | 11 | $-0.423 | $-1.157 | 36.4 | 18.2 | -0.404 (+/- 2.389) |
| +10 min | 10 | $-0.43 | $-1.087 | 40.0 | 10.0 | +0.581 (+/- 1.529) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

16 trades: avg gross $-1.414, avg net $-2.133, win 31.2%, target 6.2%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
