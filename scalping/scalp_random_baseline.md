# Random-entry baseline

Generated 2026-12-10T18:31:30+00:00. 28 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.337 | $-0.34 | 42.9 | 28.6 |
| Random: A_same_symbol_day | $-0.265 (5-95%: -2.162 to 1.692) | $-0.944 | 38.5 | 19.2 |
| Random: B_within_15_min | $2.715 (5-95%: 0.842 to 4.475) | $2.037 | 56.4 | 44.1 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.315
- B_within_15_min: p = 0.986

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 28 | $0.337 | $-0.34 | 42.9 | 28.6 | - |
| +1 min | 28 | $0.436 | $-0.241 | 42.9 | 25.0 | +0.099 (+/- 1.104) |
| +2 min | 24 | $-1.312 | $-2.041 | 29.2 | 16.7 | -1.3 (+/- 0.903) |
| +3 min | 24 | $-1.147 | $-1.876 | 37.5 | 12.5 | -1.135 (+/- 1.328) |
| +5 min | 21 | $1.079 | $0.364 | 42.9 | 28.6 | +2.538 (+/- 2.008) |
| +10 min | 19 | $-0.684 | $-1.424 | 31.6 | 15.8 | +1.211 (+/- 1.942) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

28 trades: avg gross $-1.083, avg net $-1.76, win 32.1%, target 14.3%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
