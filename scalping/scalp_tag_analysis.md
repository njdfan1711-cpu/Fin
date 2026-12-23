# Scalp signal analysis (fixed exits)

_444 tagged trades, 59 trading days (2026-10-01 to 2026-12-23). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 444 | 42% (37-46) | +0.28 | -0.91 | -406 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +125 | +1.37 | 353 | -531 | -1.50 | -125 |
| skip first 30 min | 9 | -55 | -6.11 | 435 | -351 | -0.81 | +55 |
| skip when SPY is down on the day | 207 | -198 | -0.96 | 237 | -208 | -0.88 | +198 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 257 | -172 | -0.67 | +233 |
| skip when SPY fell over the last 15 min | 138 | -136 | -0.99 | 306 | -269 | -0.88 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 109 | -76 | -0.70 | 335 | -329 | -0.98 | +76 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 372 | -299 | -0.80 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -287 | -3.34 | 358 | -119 | -0.33 | +287 |
| skip volume spikes above 5x average | 87 | -196 | -2.25 | 357 | -210 | -0.59 | +196 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 367 | -380 | -1.04 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 81 | +20 | +0.25 | 363 | -426 | -1.17 | -20 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 169 | -365 | -2.16 | 275 | -40 | -0.15 | +365 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 192 | 40% (33-47) | +0.08 | -0.92 | -177 |  |
| 240-375 | 109 | 31% (23-40) | -1.27 | -2.72 | -297 | ▼ |
| 375-390 | 91 | 58% (48-68) | +2.52 | +1.37 | +125 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 72 | 44% (34-56) | +0.72 | -1.03 | -74 |  |
| 0 to 0.2 | 98 | 42% (33-52) | +0.51 | -0.62 | -60 |  |
| > 0.2 | 139 | 42% (35-51) | +0.17 | -1.06 | -147 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 257 | 42% (36-48) | +0.46 | -0.67 | -172 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 148 | 41% (33-49) | +0.06 | -0.85 | -126 |  |
| (0.116, 0.367] | 148 | 42% (34-50) | +0.17 | -1.03 | -153 |  |
| (0.367, 5.591] | 148 | 43% (35-51) | +0.62 | -0.85 | -126 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 145 | 48% (40-56) | +0.96 | -0.07 | -9 |  |
| (0.145, 0.463] | 145 | 37% (30-45) | -0.13 | -1.47 | -213 |  |
| (0.463, 4.846] | 145 | 42% (34-50) | +0.36 | -0.88 | -128 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.452] | 148 | 44% (36-52) | +0.56 | -0.69 | -102 |  |
| (-0.452, 0.395] | 148 | 43% (35-51) | +0.32 | -0.69 | -102 |  |
| (0.395, 9.926] | 148 | 39% (31-47) | -0.04 | -1.37 | -202 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 148 | 40% (32-48) | -0.21 | -1.28 | -189 |  |
| (0.0579, 0.135] | 148 | 45% (37-53) | +0.55 | -0.58 | -86 |  |
| (0.135, 0.924] | 148 | 41% (33-49) | +0.49 | -0.88 | -130 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 148 | 45% (37-53) | +0.60 | -0.30 | -44 |  |
| (0.225, 0.35] | 148 | 40% (32-48) | -0.03 | -1.36 | -201 |  |
| (0.35, 2.663] | 148 | 40% (32-48) | +0.27 | -1.09 | -161 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.383] | 148 | 39% (32-47) | +0.12 | -1.07 | -159 |  |
| (2.383, 3.318] | 148 | 51% (43-59) | +1.39 | +0.17 | +25 | ▲ |
| (3.318, 19.488] | 148 | 34% (27-42) | -0.67 | -1.83 | -271 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 149 | 46% (38-54) | +0.29 | -0.41 | -61 |  |
| (0.105, 0.168] | 147 | 39% (32-48) | +0.07 | -0.95 | -140 |  |
| (0.168, 0.76] | 148 | 40% (32-48) | +0.47 | -1.38 | -204 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 107 | 32% (24-41) | -0.95 | -1.71 | -183 | ▼ |
| (-0.648, 0.664] | 105 | 56% (47-65) | +1.85 | +1.25 | +131 | ▲ |
| (0.664, 14.989] | 106 | 42% (33-52) | +0.50 | -0.23 | -25 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.545] | 109 | 46% (37-55) | +0.23 | -0.37 | -41 |  |
| (0.545, 0.876] | 108 | 44% (35-54) | +0.65 | -0.04 | -5 |  |
| (0.876, 3.799] | 108 | 39% (30-48) | +0.30 | -0.53 | -57 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 109 | 43% (34-52) | +0.17 | -0.44 | -47 |  |
| (0.884, 1.545] | 108 | 45% (36-55) | +0.70 | +0.04 | +4 |  |
| (1.545, 9.058] | 108 | 41% (32-50) | +0.31 | -0.54 | -59 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.389] | 109 | 42% (33-52) | +0.20 | -0.38 | -41 |  |
| (0.389, 0.624] | 108 | 46% (37-56) | +0.57 | -0.15 | -16 |  |
| (0.624, 4.001] | 108 | 41% (32-50) | +0.42 | -0.41 | -45 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.19%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 216, target 121, time_stop 82, eod 25

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 149 | 38% | 18% | 38% |
| (0.105, 0.168] | 147 | 52% | 27% | 13% |
| (0.168, 0.76] | 148 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
