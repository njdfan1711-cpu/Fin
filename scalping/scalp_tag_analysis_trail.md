# Scalp signal analysis (trail exits)

_450 tagged trades, 60 trading days (2026-10-01 to 2026-12-24). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 450 | 47% (42-52) | -0.30 | -1.49 | -670 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +157 | +1.71 | 358 | -828 | -2.31 | -157 |
| skip first 30 min | 9 | -50 | -5.58 | 441 | -620 | -1.41 | +50 |
| skip when SPY is down on the day | 207 | -377 | -1.82 | 243 | -294 | -1.21 | +377 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 263 | -287 | -1.09 | +383 |
| skip when SPY fell over the last 15 min | 140 | -242 | -1.73 | 310 | -428 | -1.38 | +242 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 110 | -112 | -1.01 | 340 | -559 | -1.64 | +112 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 376 | -524 | -1.39 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -279 | -3.24 | 364 | -391 | -1.08 | +279 |
| skip volume spikes above 5x average | 88 | -277 | -3.14 | 362 | -394 | -1.09 | +277 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 373 | -645 | -1.73 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 83 | -25 | -0.30 | 367 | -646 | -1.76 | +25 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 171 | -453 | -2.65 | 279 | -217 | -0.78 | +453 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 54 | 41% (29-54) | -1.40 | -2.79 | -151 |  |
| 60-240 | 195 | 44% (37-51) | -0.91 | -1.91 | -373 |  |
| 240-375 | 109 | 43% (34-52) | -1.34 | -2.79 | -304 |  |
| 375-390 | 92 | 61% (51-70) | +2.86 | +1.71 | +157 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 72 | 46% (35-57) | -0.51 | -2.25 | -162 |  |
| 0 to 0.2 | 98 | 46% (36-56) | -0.13 | -1.25 | -123 |  |
| > 0.2 | 145 | 48% (40-56) | +0.03 | -1.18 | -171 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 263 | 49% (43-55) | +0.03 | -1.09 | -287 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 150 | 45% (38-53) | -0.29 | -1.20 | -180 |  |
| (0.114, 0.366] | 150 | 52% (44-60) | -0.10 | -1.30 | -195 |  |
| (0.366, 5.591] | 150 | 43% (36-51) | -0.51 | -1.97 | -295 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 147 | 52% (44-60) | +0.27 | -0.75 | -110 |  |
| (0.142, 0.46] | 147 | 44% (36-52) | -0.96 | -2.28 | -334 |  |
| (0.46, 4.846] | 147 | 48% (40-56) | +0.05 | -1.19 | -175 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.44] | 150 | 50% (42-58) | -0.16 | -1.41 | -211 |  |
| (-0.44, 0.395] | 150 | 49% (41-57) | -0.01 | -1.00 | -150 |  |
| (0.395, 9.926] | 150 | 41% (34-49) | -0.74 | -2.06 | -309 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 150 | 44% (36-52) | -1.00 | -2.07 | -310 |  |
| (0.0576, 0.134] | 150 | 49% (41-57) | +0.29 | -0.85 | -127 |  |
| (0.134, 0.924] | 150 | 47% (40-55) | -0.19 | -1.55 | -233 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 150 | 47% (39-55) | -0.05 | -0.94 | -142 |  |
| (0.221, 0.347] | 150 | 50% (42-58) | -0.29 | -1.61 | -241 |  |
| (0.347, 2.663] | 150 | 44% (36-52) | -0.57 | -1.92 | -288 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 150 | 48% (40-56) | -0.00 | -1.19 | -178 |  |
| (2.379, 3.318] | 150 | 56% (48-64) | +0.54 | -0.67 | -101 | ▲ |
| (3.318, 19.488] | 150 | 37% (29-45) | -1.45 | -2.61 | -391 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 150 | 49% (41-57) | +0.03 | -0.67 | -101 |  |
| (0.104, 0.167] | 150 | 48% (40-56) | -0.62 | -1.64 | -246 |  |
| (0.167, 0.76] | 150 | 43% (36-51) | -0.32 | -2.16 | -323 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.638] | 108 | 44% (35-54) | -0.93 | -1.70 | -183 |  |
| (-0.638, 0.658] | 108 | 60% (51-69) | +1.00 | +0.39 | +42 | ▲ |
| (0.658, 14.989] | 108 | 53% (43-62) | -0.41 | -1.14 | -123 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.533] | 112 | 51% (42-60) | -0.44 | -1.06 | -118 |  |
| (0.533, 0.857] | 109 | 56% (47-65) | -0.07 | -0.76 | -82 |  |
| (0.857, 3.799] | 110 | 50% (41-59) | +0.01 | -0.82 | -91 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.877] | 111 | 50% (41-60) | -0.74 | -1.34 | -149 |  |
| (0.877, 1.531] | 110 | 53% (43-62) | +0.04 | -0.63 | -70 |  |
| (1.531, 9.058] | 110 | 54% (44-63) | +0.20 | -0.66 | -73 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 111 | 50% (40-59) | -0.14 | -0.73 | -81 |  |
| (0.382, 0.618] | 110 | 57% (48-66) | -0.44 | -1.15 | -126 | ▲ |
| (0.618, 4.001] | 110 | 50% (41-59) | +0.07 | -0.76 | -84 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 196, stop 185, time_stop 52, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 150 | 33% | 33% | 29% |
| (0.104, 0.167] | 150 | 44% | 47% | 5% |
| (0.167, 0.76] | 150 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
