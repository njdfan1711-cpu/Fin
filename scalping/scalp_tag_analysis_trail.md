# Scalp signal analysis (trail exits)

_364 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 364 | 44% (39-49) | -0.71 | -2.01 | -731 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +24 | +0.36 | 297 | -755 | -2.54 | -24 |
| skip first 30 min | 5 | -22 | -4.48 | 359 | -709 | -1.97 | +22 |
| skip when SPY is down on the day | 163 | -366 | -2.25 | 201 | -365 | -1.82 | +366 |
| skip when SPY is below its VWAP | 146 | -351 | -2.40 | 218 | -380 | -1.74 | +351 |
| skip when SPY fell over the last 15 min | 120 | -217 | -1.81 | 244 | -514 | -2.11 | +217 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 90 | -238 | -2.65 | 274 | -493 | -1.80 | +238 |
| skip stock not beating SPY over 15 min | 57 | -130 | -2.29 | 307 | -601 | -1.96 | +130 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -270 | -3.55 | 288 | -461 | -1.60 | +270 |
| skip volume spikes above 5x average | 77 | -250 | -3.25 | 287 | -481 | -1.67 | +250 |
| skip when the stop is inside normal noise (range > stop) | 55 | -86 | -1.56 | 309 | -645 | -2.09 | +86 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 61 | -84 | -1.38 | 303 | -647 | -2.14 | +84 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -465 | -3.08 | 213 | -266 | -1.25 | +465 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 159 | 42% (34-49) | -1.16 | -2.24 | -357 |  |
| 240-375 | 96 | 40% (30-50) | -1.60 | -3.14 | -302 |  |
| 375-390 | 67 | 55% (43-67) | +1.67 | +0.36 | +24 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 104 | 44% (35-54) | -0.75 | -1.71 | -178 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 146 | 41% (33-49) | -0.97 | -2.40 | -351 |  |
| above VWAP | 218 | 46% (39-53) | -0.53 | -1.74 | -380 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 122 | 43% (34-51) | -0.53 | -1.50 | -183 |  |
| (0.12, 0.367] | 121 | 50% (42-59) | -0.32 | -1.64 | -198 |  |
| (0.367, 5.591] | 121 | 39% (31-48) | -1.28 | -2.89 | -350 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.128] | 120 | 52% (43-60) | +0.33 | -0.72 | -86 |  |
| (0.128, 0.444] | 119 | 42% (34-51) | -1.06 | -2.58 | -307 |  |
| (0.444, 4.846] | 120 | 39% (31-48) | -1.28 | -2.63 | -316 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.56] | 122 | 47% (38-56) | -0.61 | -1.94 | -236 |  |
| (-0.56, 0.285] | 122 | 43% (35-52) | -0.41 | -1.52 | -186 |  |
| (0.285, 9.926] | 120 | 42% (33-51) | -1.11 | -2.58 | -309 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 122 | 43% (34-51) | -1.12 | -2.28 | -278 |  |
| (0.056, 0.127] | 121 | 48% (39-57) | -0.03 | -1.24 | -150 |  |
| (0.127, 0.924] | 121 | 41% (33-50) | -0.97 | -2.50 | -303 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 122 | 44% (36-53) | -0.23 | -1.18 | -144 |  |
| (0.219, 0.35] | 121 | 47% (38-56) | -0.66 | -2.20 | -266 |  |
| (0.35, 2.663] | 121 | 40% (32-49) | -1.24 | -2.65 | -321 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.404] | 122 | 44% (36-53) | -0.61 | -1.94 | -237 |  |
| (2.404, 3.503] | 121 | 52% (43-61) | +0.56 | -0.72 | -87 |  |
| (3.503, 19.488] | 121 | 36% (28-44) | -2.08 | -3.36 | -406 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 122 | 45% (37-54) | -0.25 | -0.96 | -118 |  |
| (0.104, 0.166] | 122 | 47% (38-56) | -0.82 | -1.90 | -232 |  |
| (0.166, 0.76] | 120 | 40% (32-49) | -1.06 | -3.17 | -381 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.864] | 80 | 41% (31-52) | -1.55 | -2.33 | -187 |  |
| (-0.864, 0.692] | 79 | 53% (42-64) | -0.08 | -0.66 | -52 |  |
| (0.692, 14.989] | 79 | 56% (45-66) | -0.37 | -1.10 | -87 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.536] | 82 | 45% (35-56) | -0.99 | -1.59 | -131 |  |
| (0.536, 0.851] | 81 | 56% (45-66) | -0.49 | -1.21 | -98 | ▲ |
| (0.851, 3.799] | 82 | 49% (38-59) | -0.71 | -1.51 | -124 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.903] | 82 | 50% (39-61) | -0.96 | -1.58 | -130 |  |
| (0.903, 1.661] | 81 | 46% (35-56) | -1.02 | -1.69 | -137 |  |
| (1.661, 9.058] | 82 | 54% (43-64) | -0.21 | -1.04 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 82 | 45% (35-56) | -0.84 | -1.41 | -116 |  |
| (0.406, 0.622] | 81 | 59% (48-69) | -0.31 | -1.03 | -84 | ▲ |
| (0.622, 4.001] | 82 | 45% (35-56) | -1.03 | -1.86 | -153 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: stop 157, trail_stop 155, time_stop 41, eod 11

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 122 | 35% | 33% | 28% |
| (0.104, 0.166] | 122 | 45% | 47% | 4% |
| (0.166, 0.76] | 120 | 49% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
