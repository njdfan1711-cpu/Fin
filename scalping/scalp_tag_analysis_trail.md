# Scalp signal analysis (trail exits)

_371 tagged trades, 47 trading days (2026-10-01 to 2026-12-07). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 371 | 44% (39-49) | -0.70 | -1.99 | -737 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 71 | +22 | +0.30 | 300 | -758 | -2.53 | -22 |
| skip first 30 min | 5 | -22 | -4.48 | 366 | -714 | -1.95 | +22 |
| skip when SPY is down on the day | 170 | -372 | -2.19 | 201 | -365 | -1.82 | +372 |
| skip when SPY is below its VWAP | 153 | -357 | -2.33 | 218 | -380 | -1.74 | +357 |
| skip when SPY fell over the last 15 min | 120 | -217 | -1.81 | 251 | -520 | -2.07 | +217 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 92 | -248 | -2.69 | 279 | -489 | -1.75 | +248 |
| skip stock not beating SPY over 15 min | 59 | -142 | -2.41 | 312 | -595 | -1.91 | +142 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -270 | -3.55 | 295 | -467 | -1.58 | +270 |
| skip volume spikes above 5x average | 78 | -247 | -3.17 | 293 | -490 | -1.67 | +247 |
| skip when the stop is inside normal noise (range > stop) | 56 | -91 | -1.63 | 315 | -645 | -2.05 | +91 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 63 | -97 | -1.55 | 308 | -639 | -2.08 | +97 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 152 | -465 | -3.06 | 219 | -272 | -1.24 | +465 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 162 | 42% (35-50) | -1.15 | -2.22 | -360 |  |
| 240-375 | 96 | 40% (30-50) | -1.60 | -3.14 | -302 |  |
| 375-390 | 71 | 54% (42-65) | +1.57 | +0.30 | +22 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 111 | 44% (35-53) | -0.71 | -1.65 | -183 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 153 | 41% (34-49) | -0.93 | -2.33 | -357 |  |
| above VWAP | 218 | 46% (39-53) | -0.53 | -1.74 | -380 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 124 | 42% (34-51) | -0.59 | -1.55 | -192 |  |
| (0.118, 0.368] | 123 | 51% (42-60) | -0.29 | -1.60 | -197 |  |
| (0.368, 5.591] | 124 | 39% (31-47) | -1.22 | -2.80 | -347 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.13] | 122 | 52% (43-60) | +0.31 | -0.73 | -89 |  |
| (0.13, 0.448] | 122 | 42% (33-51) | -1.06 | -2.58 | -314 |  |
| (0.448, 4.846] | 122 | 39% (31-48) | -1.22 | -2.55 | -311 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.574] | 124 | 48% (39-56) | -0.47 | -1.79 | -222 |  |
| (-0.574, 0.285] | 123 | 43% (35-52) | -0.48 | -1.59 | -196 |  |
| (0.285, 9.926] | 124 | 41% (33-50) | -1.15 | -2.57 | -319 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 124 | 43% (34-52) | -1.14 | -2.29 | -284 |  |
| (0.056, 0.127] | 124 | 48% (39-56) | -0.08 | -1.27 | -158 |  |
| (0.127, 0.924] | 123 | 41% (33-50) | -0.88 | -2.39 | -295 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 124 | 44% (36-53) | -0.25 | -1.20 | -149 |  |
| (0.219, 0.348] | 123 | 48% (39-57) | -0.50 | -1.96 | -241 |  |
| (0.348, 2.663] | 124 | 40% (31-48) | -1.35 | -2.80 | -348 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.405] | 124 | 44% (36-53) | -0.63 | -1.96 | -243 |  |
| (2.405, 3.475] | 123 | 51% (42-60) | +0.04 | -1.23 | -151 |  |
| (3.475, 19.488] | 124 | 36% (28-45) | -1.51 | -2.77 | -343 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 124 | 45% (37-54) | -0.29 | -1.00 | -124 |  |
| (0.104, 0.167] | 123 | 46% (38-55) | -0.86 | -1.98 | -244 |  |
| (0.167, 0.76] | 124 | 40% (32-49) | -0.96 | -2.98 | -369 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.918] | 82 | 41% (31-52) | -1.39 | -2.17 | -178 |  |
| (-0.918, 0.669] | 81 | 53% (42-64) | -0.09 | -0.67 | -54 |  |
| (0.669, 14.989] | 82 | 55% (44-65) | -0.48 | -1.21 | -99 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 84 | 46% (36-57) | -0.87 | -1.48 | -124 |  |
| (0.544, 0.859] | 84 | 55% (44-65) | -0.44 | -1.15 | -97 | ▲ |
| (0.859, 3.799] | 84 | 48% (37-58) | -0.84 | -1.63 | -137 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 84 | 50% (40-60) | -0.97 | -1.59 | -133 |  |
| (0.923, 1.674] | 84 | 45% (35-56) | -1.10 | -1.78 | -149 |  |
| (1.674, 9.058] | 84 | 54% (43-64) | -0.07 | -0.90 | -75 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.402] | 84 | 45% (35-56) | -0.92 | -1.50 | -126 |  |
| (0.402, 0.624] | 84 | 60% (49-69) | -0.22 | -0.96 | -80 | ▲ |
| (0.624, 4.001] | 84 | 44% (34-55) | -0.99 | -1.81 | -152 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: stop 159, trail_stop 158, time_stop 41, eod 13

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 124 | 35% | 33% | 27% |
| (0.104, 0.167] | 123 | 46% | 46% | 4% |
| (0.167, 0.76] | 124 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
