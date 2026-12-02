# Scalp signal analysis (trail exits)

_350 tagged trades, 44 trading days (2026-10-01 to 2026-12-02). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 350 | 44% (39-50) | -0.65 | -1.97 | -691 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | +17 | +0.28 | 287 | -708 | -2.47 | -17 |
| skip first 30 min | 5 | -22 | -4.48 | 345 | -668 | -1.94 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 193 | -360 | -1.87 | +330 |
| skip when SPY is below its VWAP | 143 | -339 | -2.37 | 207 | -352 | -1.70 | +339 |
| skip when SPY fell over the last 15 min | 116 | -202 | -1.74 | 234 | -489 | -2.09 | +202 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 86 | -229 | -2.66 | 264 | -462 | -1.75 | +229 |
| skip stock not beating SPY over 15 min | 56 | -134 | -2.38 | 294 | -557 | -1.89 | +134 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -263 | -3.50 | 275 | -428 | -1.56 | +263 |
| skip volume spikes above 5x average | 76 | -244 | -3.21 | 274 | -447 | -1.63 | +244 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 298 | -606 | -2.03 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 58 | -84 | -1.45 | 292 | -606 | -2.08 | +84 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -451 | -3.09 | 204 | -239 | -1.17 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 151 | 43% (35-51) | -1.04 | -2.13 | -322 |  |
| 240-375 | 94 | 40% (31-51) | -1.52 | -3.08 | -290 |  |
| 375-390 | 63 | 52% (40-64) | +1.63 | +0.28 | +17 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 80 | 39% (29-50) | -1.33 | -2.55 | -204 |  |
| > 0.2 | 113 | 47% (38-56) | -0.01 | -1.39 | -157 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (34-49) | -0.92 | -2.37 | -339 |  |
| above VWAP | 207 | 46% (40-53) | -0.47 | -1.70 | -352 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 117 | 41% (33-50) | -0.63 | -1.61 | -188 |  |
| (0.115, 0.368] | 116 | 53% (44-62) | -0.07 | -1.42 | -164 | ▲ |
| (0.368, 5.591] | 117 | 38% (30-48) | -1.26 | -2.89 | -338 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.123] | 115 | 51% (42-60) | +0.33 | -0.73 | -84 |  |
| (0.123, 0.443] | 115 | 43% (34-52) | -0.99 | -2.55 | -293 |  |
| (0.443, 4.846] | 115 | 40% (32-49) | -1.16 | -2.53 | -291 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.566] | 117 | 48% (39-57) | -0.50 | -1.85 | -217 |  |
| (-0.566, 0.31] | 116 | 45% (36-54) | -0.24 | -1.36 | -158 |  |
| (0.31, 9.926] | 117 | 40% (32-49) | -1.22 | -2.70 | -316 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 117 | 44% (35-53) | -0.99 | -2.17 | -253 |  |
| (0.056, 0.128] | 116 | 49% (40-58) | +0.09 | -1.14 | -132 |  |
| (0.128, 0.924] | 117 | 40% (32-49) | -1.05 | -2.61 | -305 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 117 | 45% (37-54) | -0.11 | -1.08 | -127 |  |
| (0.223, 0.351] | 116 | 48% (39-57) | -0.50 | -2.08 | -241 |  |
| (0.351, 2.663] | 117 | 39% (31-48) | -1.34 | -2.76 | -323 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.399] | 117 | 44% (36-53) | -0.56 | -1.85 | -216 |  |
| (2.399, 3.611] | 116 | 52% (43-61) | +0.60 | -0.77 | -90 |  |
| (3.611, 19.488] | 117 | 37% (29-46) | -1.98 | -3.29 | -385 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 117 | 47% (38-56) | -0.08 | -0.80 | -93 |  |
| (0.104, 0.166] | 116 | 47% (38-56) | -0.77 | -1.87 | -217 |  |
| (0.166, 0.76] | 117 | 39% (31-48) | -1.10 | -3.25 | -380 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.783] | 75 | 45% (35-57) | -1.24 | -2.02 | -151 |  |
| (-0.783, 0.687] | 74 | 54% (43-65) | +0.07 | -0.50 | -37 |  |
| (0.687, 14.989] | 75 | 53% (42-64) | -0.55 | -1.29 | -96 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 77 | 49% (38-60) | -0.61 | -1.21 | -93 |  |
| (0.544, 0.859] | 77 | 55% (43-65) | -0.53 | -1.24 | -96 |  |
| (0.859, 3.799] | 77 | 48% (37-59) | -0.79 | -1.59 | -123 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.894] | 77 | 49% (38-60) | -1.12 | -1.72 | -133 |  |
| (0.894, 1.652] | 77 | 48% (37-59) | -0.74 | -1.42 | -110 |  |
| (1.652, 9.058] | 77 | 55% (43-65) | -0.07 | -0.90 | -69 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.407] | 77 | 47% (36-58) | -0.71 | -1.28 | -99 |  |
| (0.407, 0.62] | 77 | 60% (49-70) | -0.24 | -0.96 | -74 | ▲ |
| (0.62, 4.001] | 77 | 45% (35-57) | -0.98 | -1.81 | -139 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 151, stop 151, time_stop 38, eod 10

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 117 | 35% | 34% | 26% |
| (0.104, 0.166] | 116 | 45% | 47% | 4% |
| (0.166, 0.76] | 117 | 50% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
