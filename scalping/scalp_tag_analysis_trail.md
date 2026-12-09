# Scalp signal analysis (trail exits)

_376 tagged trades, 48 trading days (2026-10-01 to 2026-12-08). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 376 | 44% (39-49) | -0.69 | -1.97 | -742 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +22 | +0.31 | 304 | -765 | -2.51 | -22 |
| skip first 30 min | 5 | -22 | -4.48 | 371 | -720 | -1.94 | +22 |
| skip when SPY is down on the day | 174 | -380 | -2.18 | 202 | -362 | -1.79 | +380 |
| skip when SPY is below its VWAP | 156 | -370 | -2.37 | 220 | -373 | -1.69 | +370 |
| skip when SPY fell over the last 15 min | 121 | -224 | -1.85 | 255 | -518 | -2.03 | +224 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 93 | -242 | -2.61 | 283 | -500 | -1.77 | +242 |
| skip stock not beating SPY over 15 min | 60 | -137 | -2.29 | 316 | -605 | -1.91 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 78 | -274 | -3.51 | 298 | -468 | -1.57 | +274 |
| skip volume spikes above 5x average | 79 | -254 | -3.22 | 297 | -488 | -1.64 | +254 |
| skip when the stop is inside normal noise (range > stop) | 57 | -98 | -1.73 | 319 | -644 | -2.02 | +98 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.69%) | 64 | -104 | -1.63 | 312 | -638 | -2.04 | +104 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 155 | -476 | -3.07 | 221 | -266 | -1.20 | +476 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 164 | 42% (35-50) | -1.14 | -2.21 | -362 |  |
| 240-375 | 98 | 40% (31-50) | -1.59 | -3.12 | -306 |  |
| 375-390 | 72 | 54% (43-65) | +1.56 | +0.31 | +22 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 44% (35-53) | -0.78 | -1.72 | -196 |  |
| -0.2 to 0 | 60 | 43% (32-56) | -1.13 | -3.06 | -184 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 121 | 48% (39-57) | +0.02 | -1.31 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 156 | 41% (34-49) | -0.98 | -2.37 | -370 |  |
| above VWAP | 220 | 46% (40-53) | -0.49 | -1.69 | -373 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 126 | 43% (35-52) | -0.52 | -1.48 | -187 |  |
| (0.12, 0.37] | 125 | 51% (43-60) | -0.31 | -1.65 | -206 |  |
| (0.37, 5.591] | 125 | 38% (30-47) | -1.25 | -2.79 | -349 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.137] | 124 | 52% (44-61) | +0.37 | -0.67 | -83 |  |
| (0.137, 0.445] | 123 | 42% (34-51) | -1.03 | -2.54 | -312 |  |
| (0.445, 4.846] | 124 | 39% (31-47) | -1.29 | -2.62 | -325 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.576] | 126 | 48% (40-57) | -0.39 | -1.70 | -214 |  |
| (-0.576, 0.285] | 125 | 42% (34-51) | -0.52 | -1.62 | -203 |  |
| (0.285, 9.926] | 125 | 42% (33-50) | -1.17 | -2.60 | -325 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 127 | 43% (34-51) | -1.16 | -2.30 | -292 |  |
| (0.0561, 0.127] | 124 | 48% (39-56) | -0.08 | -1.29 | -160 |  |
| (0.127, 0.924] | 125 | 42% (34-51) | -0.83 | -2.33 | -291 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 126 | 44% (36-53) | -0.25 | -1.19 | -150 |  |
| (0.218, 0.346] | 125 | 48% (39-57) | -0.51 | -1.96 | -245 |  |
| (0.346, 2.663] | 125 | 40% (32-49) | -1.33 | -2.77 | -347 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.408] | 126 | 45% (37-54) | -0.57 | -1.89 | -238 |  |
| (2.408, 3.421] | 125 | 51% (43-60) | +0.03 | -1.23 | -154 |  |
| (3.421, 19.488] | 125 | 36% (28-45) | -1.54 | -2.80 | -350 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 126 | 45% (37-54) | -0.29 | -1.01 | -128 |  |
| (0.105, 0.166] | 125 | 47% (39-56) | -0.80 | -1.91 | -238 |  |
| (0.166, 0.76] | 125 | 40% (32-49) | -0.99 | -3.01 | -376 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 84 | 42% (32-52) | -1.41 | -2.17 | -183 |  |
| (-0.913, 0.675] | 83 | 53% (42-63) | -0.09 | -0.68 | -56 |  |
| (0.675, 14.989] | 83 | 55% (45-66) | -0.43 | -1.17 | -97 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 86 | 47% (36-57) | -0.85 | -1.46 | -125 |  |
| (0.546, 0.856] | 85 | 55% (45-65) | -0.45 | -1.17 | -99 | ▲ |
| (0.856, 3.799] | 86 | 48% (37-58) | -0.81 | -1.61 | -138 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.942] | 86 | 50% (40-60) | -0.99 | -1.61 | -138 |  |
| (0.942, 1.717] | 85 | 47% (37-58) | -0.97 | -1.65 | -140 |  |
| (1.717, 9.058] | 86 | 52% (42-63) | -0.15 | -0.99 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 86 | 45% (35-56) | -0.90 | -1.49 | -128 |  |
| (0.4, 0.617] | 85 | 59% (48-69) | -0.30 | -1.03 | -88 | ▲ |
| (0.617, 4.001] | 86 | 45% (35-56) | -0.90 | -1.72 | -148 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 161, stop 161, time_stop 41, eod 13

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 126 | 36% | 33% | 27% |
| (0.105, 0.166] | 125 | 45% | 47% | 4% |
| (0.166, 0.76] | 125 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
