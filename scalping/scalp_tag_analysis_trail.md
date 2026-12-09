# Scalp signal analysis (trail exits)

_377 tagged trades, 49 trading days (2026-10-01 to 2026-12-09). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 377 | 44% (39-49) | -0.67 | -1.95 | -735 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +22 | +0.31 | 305 | -758 | -2.48 | -22 |
| skip first 30 min | 5 | -22 | -4.48 | 372 | -713 | -1.92 | +22 |
| skip when SPY is down on the day | 174 | -380 | -2.18 | 203 | -355 | -1.75 | +380 |
| skip when SPY is below its VWAP | 157 | -363 | -2.31 | 220 | -373 | -1.69 | +363 |
| skip when SPY fell over the last 15 min | 122 | -217 | -1.78 | 255 | -518 | -2.03 | +217 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 93 | -242 | -2.61 | 284 | -493 | -1.73 | +242 |
| skip stock not beating SPY over 15 min | 60 | -137 | -2.29 | 317 | -598 | -1.89 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 78 | -274 | -3.51 | 299 | -461 | -1.54 | +274 |
| skip volume spikes above 5x average | 79 | -254 | -3.22 | 298 | -481 | -1.61 | +254 |
| skip when the stop is inside normal noise (range > stop) | 57 | -98 | -1.73 | 320 | -637 | -1.99 | +98 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.69%) | 65 | -103 | -1.59 | 312 | -632 | -2.03 | +103 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 155 | -476 | -3.07 | 222 | -259 | -1.17 | +476 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 165 | 42% (35-50) | -1.09 | -2.15 | -355 |  |
| 240-375 | 98 | 40% (31-50) | -1.59 | -3.12 | -306 |  |
| 375-390 | 72 | 54% (43-65) | +1.56 | +0.31 | +22 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 44% (35-53) | -0.78 | -1.72 | -196 |  |
| -0.2 to 0 | 60 | 43% (32-56) | -1.13 | -3.06 | -184 |  |
| 0 to 0.2 | 82 | 40% (30-51) | -1.20 | -2.40 | -196 |  |
| > 0.2 | 121 | 48% (39-57) | +0.02 | -1.31 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 157 | 41% (34-49) | -0.93 | -2.31 | -363 |  |
| above VWAP | 220 | 46% (40-53) | -0.49 | -1.69 | -373 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 126 | 43% (35-52) | -0.48 | -1.43 | -181 |  |
| (0.118, 0.369] | 125 | 52% (43-61) | -0.24 | -1.55 | -194 |  |
| (0.369, 5.591] | 126 | 38% (30-47) | -1.29 | -2.86 | -361 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 124 | 52% (44-61) | +0.38 | -0.64 | -80 |  |
| (0.135, 0.445] | 124 | 43% (34-52) | -0.98 | -2.49 | -308 |  |
| (0.445, 4.846] | 124 | 39% (31-47) | -1.29 | -2.62 | -325 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.574] | 126 | 48% (40-57) | -0.39 | -1.70 | -214 |  |
| (-0.574, 0.289] | 125 | 42% (34-51) | -0.52 | -1.62 | -203 |  |
| (0.289, 9.926] | 126 | 42% (34-51) | -1.10 | -2.53 | -318 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 127 | 43% (34-51) | -1.16 | -2.30 | -292 |  |
| (0.0561, 0.127] | 125 | 48% (39-57) | -0.03 | -1.22 | -153 |  |
| (0.127, 0.924] | 125 | 42% (34-51) | -0.83 | -2.33 | -291 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.217] | 126 | 44% (36-53) | -0.20 | -1.14 | -144 |  |
| (0.217, 0.346] | 125 | 49% (40-57) | -0.50 | -1.95 | -244 |  |
| (0.346, 2.663] | 126 | 40% (32-48) | -1.31 | -2.75 | -347 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.41] | 126 | 45% (37-54) | -0.57 | -1.89 | -238 |  |
| (2.41, 3.475] | 125 | 51% (43-60) | +0.03 | -1.23 | -154 |  |
| (3.475, 19.488] | 126 | 37% (29-45) | -1.47 | -2.73 | -343 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 126 | 46% (38-55) | -0.18 | -0.89 | -112 |  |
| (0.104, 0.166] | 125 | 47% (39-56) | -0.80 | -1.88 | -235 |  |
| (0.166, 0.76] | 126 | 40% (32-48) | -1.03 | -3.08 | -388 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 84 | 42% (32-52) | -1.41 | -2.17 | -183 |  |
| (-0.912, 0.669] | 83 | 54% (44-65) | +0.07 | -0.52 | -43 |  |
| (0.669, 14.989] | 84 | 55% (44-65) | -0.50 | -1.23 | -104 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 86 | 48% (37-58) | -0.70 | -1.30 | -112 |  |
| (0.544, 0.855] | 86 | 55% (44-65) | -0.51 | -1.23 | -106 |  |
| (0.855, 3.799] | 86 | 48% (37-58) | -0.81 | -1.61 | -138 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.935] | 86 | 51% (41-61) | -0.84 | -1.45 | -125 |  |
| (0.935, 1.711] | 86 | 47% (36-57) | -1.02 | -1.70 | -146 |  |
| (1.711, 9.058] | 86 | 52% (42-63) | -0.15 | -0.99 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 86 | 45% (35-56) | -0.83 | -1.41 | -121 |  |
| (0.397, 0.616] | 86 | 59% (49-69) | -0.29 | -1.01 | -87 | ▲ |
| (0.616, 4.001] | 86 | 45% (35-56) | -0.90 | -1.72 | -148 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 11% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 161, stop 161, time_stop 42, eod 13

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 126 | 35% | 33% | 28% |
| (0.104, 0.166] | 125 | 45% | 47% | 4% |
| (0.166, 0.76] | 126 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
