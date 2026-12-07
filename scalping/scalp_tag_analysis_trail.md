# Scalp signal analysis (trail exits)

_368 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 368 | 44% (39-49) | -0.70 | -1.99 | -734 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 71 | +22 | +0.30 | 297 | -755 | -2.54 | -22 |
| skip first 30 min | 5 | -22 | -4.48 | 363 | -711 | -1.96 | +22 |
| skip when SPY is down on the day | 167 | -369 | -2.21 | 201 | -365 | -1.82 | +369 |
| skip when SPY is below its VWAP | 150 | -353 | -2.36 | 218 | -380 | -1.74 | +353 |
| skip when SPY fell over the last 15 min | 120 | -217 | -1.81 | 248 | -517 | -2.08 | +217 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 91 | -242 | -2.65 | 277 | -492 | -1.78 | +242 |
| skip stock not beating SPY over 15 min | 58 | -136 | -2.34 | 310 | -598 | -1.93 | +136 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -270 | -3.55 | 292 | -464 | -1.59 | +270 |
| skip volume spikes above 5x average | 77 | -250 | -3.25 | 291 | -483 | -1.66 | +250 |
| skip when the stop is inside normal noise (range > stop) | 56 | -91 | -1.63 | 312 | -642 | -2.06 | +91 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 62 | -90 | -1.45 | 306 | -644 | -2.10 | +90 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -465 | -3.08 | 217 | -269 | -1.24 | +465 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 159 | 42% (34-49) | -1.16 | -2.24 | -357 |  |
| 240-375 | 96 | 40% (30-50) | -1.60 | -3.14 | -302 |  |
| 375-390 | 71 | 54% (42-65) | +1.57 | +0.30 | +22 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 108 | 44% (35-53) | -0.72 | -1.67 | -180 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 150 | 41% (33-49) | -0.95 | -2.36 | -353 |  |
| above VWAP | 218 | 46% (39-53) | -0.53 | -1.74 | -380 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.121] | 123 | 42% (34-51) | -0.56 | -1.53 | -188 |  |
| (0.121, 0.369] | 122 | 51% (42-60) | -0.31 | -1.62 | -198 |  |
| (0.369, 5.591] | 123 | 38% (30-47) | -1.24 | -2.83 | -348 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 121 | 52% (43-61) | +0.35 | -0.69 | -84 |  |
| (0.135, 0.448] | 121 | 41% (33-50) | -1.09 | -2.62 | -317 |  |
| (0.448, 4.846] | 121 | 39% (31-48) | -1.24 | -2.57 | -311 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.574] | 123 | 47% (39-56) | -0.49 | -1.81 | -222 |  |
| (-0.574, 0.283] | 122 | 43% (34-51) | -0.50 | -1.61 | -196 |  |
| (0.283, 9.926] | 123 | 41% (33-50) | -1.12 | -2.56 | -315 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 124 | 42% (34-51) | -1.19 | -2.34 | -290 |  |
| (0.0561, 0.128] | 121 | 48% (39-57) | -0.02 | -1.23 | -149 |  |
| (0.128, 0.924] | 123 | 41% (33-50) | -0.88 | -2.39 | -295 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.22] | 123 | 44% (35-53) | -0.26 | -1.21 | -149 |  |
| (0.22, 0.35] | 122 | 48% (39-56) | -0.52 | -1.99 | -243 |  |
| (0.35, 2.663] | 123 | 40% (32-49) | -1.32 | -2.78 | -342 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.405] | 123 | 44% (35-53) | -0.64 | -1.97 | -243 |  |
| (2.405, 3.475] | 122 | 52% (43-60) | +0.09 | -1.18 | -145 |  |
| (3.475, 19.488] | 123 | 36% (28-45) | -1.55 | -2.82 | -346 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 123 | 45% (36-54) | -0.30 | -1.01 | -124 |  |
| (0.104, 0.167] | 122 | 47% (38-56) | -0.82 | -1.95 | -237 |  |
| (0.167, 0.76] | 123 | 40% (32-49) | -0.99 | -3.03 | -372 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 81 | 41% (31-52) | -1.45 | -2.23 | -181 |  |
| (-0.912, 0.669] | 80 | 54% (43-64) | -0.02 | -0.60 | -48 |  |
| (0.669, 14.989] | 81 | 54% (44-65) | -0.50 | -1.23 | -99 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 83 | 46% (35-56) | -0.89 | -1.49 | -124 |  |
| (0.544, 0.859] | 83 | 55% (45-66) | -0.37 | -1.09 | -90 | ▲ |
| (0.859, 3.799] | 83 | 47% (37-58) | -0.89 | -1.69 | -140 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 83 | 51% (40-61) | -0.91 | -1.53 | -127 |  |
| (0.923, 1.692] | 83 | 45% (34-55) | -1.15 | -1.82 | -151 |  |
| (1.692, 9.058] | 83 | 53% (42-63) | -0.09 | -0.92 | -77 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 83 | 45% (34-55) | -0.91 | -1.47 | -122 |  |
| (0.408, 0.625] | 83 | 59% (48-69) | -0.32 | -1.05 | -87 | ▲ |
| (0.625, 4.001] | 83 | 45% (34-55) | -0.93 | -1.75 | -145 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: stop 158, trail_stop 156, time_stop 41, eod 13

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 123 | 36% | 33% | 28% |
| (0.104, 0.167] | 122 | 45% | 47% | 4% |
| (0.167, 0.76] | 123 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
