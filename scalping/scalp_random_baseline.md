# Random-entry baseline

Generated 2026-12-02T14:31:21+00:00. 25 real signals vs 1000 random draws (same symbols and days, same exits and sizing). Symbols: AAPL, AMD, AMZN, AVGO, BAC, GOOGL, HOOD, INTC, JPM, META, MSFT, MU, NFLX, NVDA, PLTR, QQQ, SMCI, SPY, T, TSLA, UBER, XOM.

| | Avg gross / trade | Avg net / trade | Win % | Target hit % |
|---|---|---|---|---|
| Real signals | $0.734 | $-0.019 | 44.0 | 32.0 |
| Random: A_same_symbol_day | $0.12 (5-95%: -1.885 to 2.336) | $-0.633 | 39.7 | 26.6 |
| Random: B_within_15_min | $1.848 (5-95%: -0.262 to 4.083) | $1.095 | 50.9 | 39.2 |

p-value = share of random draws whose average gross was at least as good as the real signals' (small = the signal beat random timing):
- A_same_symbol_day: p = 0.305
- B_within_15_min: p = 0.795

## Delay sweep (long, same exits): enter N minutes AFTER the signal

| Entry | Trades | Avg gross | Avg net | Win % | Target % | Gross vs signal minute (+/- std err) |
|---|---|---|---|---|---|---|
| +0 min | 25 | $0.734 | $-0.019 | 44.0 | 32.0 | - |
| +1 min | 25 | $-1.349 | $-2.102 | 32.0 | 20.0 | -2.083 (+/- 1.386) |
| +2 min | 25 | $-0.489 | $-1.243 | 36.0 | 24.0 | -1.223 (+/- 1.274) |
| +3 min | 25 | $-0.349 | $-1.101 | 40.0 | 24.0 | -1.083 (+/- 1.286) |
| +5 min | 25 | $-1.228 | $-1.98 | 32.0 | 20.0 | -1.961 (+/- 1.649) |
| +10 min | 22 | $0.776 | $0.042 | 40.9 | 31.8 | -0.831 (+/- 1.969) |

## Mirror test (SHORT at the signal minute; diagnostic only, the bot is long-only)

25 trades: avg gross $1.146, avg net $0.393, win 48.0%, target 36.0%.

Read it as: if the real average gross sits inside the random 5-95% range, the entry signal is adding nothing beyond the exit rules. Small sample: this can show 'no edge' far more easily than it can prove one.
