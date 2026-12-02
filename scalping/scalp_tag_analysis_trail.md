# Scalp signal analysis (trail exits)

_349 tagged trades, 44 trading days (2026-10-01 to 2026-12-02). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 349 | 44% (39-49) | -0.66 | -1.99 | -693 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | +17 | +0.28 | 286 | -710 | -2.48 | -17 |
| skip first 30 min | 5 | -22 | -4.48 | 344 | -671 | -1.95 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 192 | -363 | -1.89 | +330 |
| skip when SPY is below its VWAP | 143 | -339 | -2.37 | 206 | -354 | -1.72 | +339 |
| skip when SPY fell over the last 15 min | 115 | -204 | -1.78 | 234 | -489 | -2.09 | +204 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 86 | -229 | -2.66 | 263 | -464 | -1.77 | +229 |
| skip stock not beating SPY over 15 min | 56 | -134 | -2.38 | 293 | -559 | -1.91 | +134 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -265 | -3.58 | 275 | -428 | -1.56 | +265 |
| skip volume spikes above 5x average | 75 | -246 | -3.29 | 274 | -447 | -1.63 | +246 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 297 | -608 | -2.05 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 58 | -84 | -1.45 | 291 | -609 | -2.09 | +84 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -451 | -3.09 | 203 | -242 | -1.19 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 151 | 43% (35-51) | -1.04 | -2.13 | -322 |  |
| 240-375 | 93 | 40% (30-50) | -1.57 | -3.14 | -292 |  |
| 375-390 | 63 | 52% (40-64) | +1.63 | +0.28 | +17 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 80 | 39% (29-50) | -1.33 | -2.55 | -204 |  |
| > 0.2 | 112 | 46% (37-56) | -0.04 | -1.42 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (34-49) | -0.92 | -2.37 | -339 |  |
| above VWAP | 206 | 46% (39-53) | -0.48 | -1.72 | -354 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 117 | 41% (33-50) | -0.63 | -1.61 | -188 |  |
| (0.114, 0.368] | 116 | 53% (44-62) | -0.08 | -1.43 | -166 | ▲ |
| (0.368, 5.591] | 116 | 38% (30-47) | -1.28 | -2.92 | -339 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.123] | 115 | 51% (42-60) | +0.33 | -0.73 | -84 |  |
| (0.123, 0.444] | 114 | 42% (33-51) | -1.02 | -2.59 | -296 |  |
| (0.444, 4.846] | 115 | 40% (32-49) | -1.16 | -2.53 | -291 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.555] | 117 | 48% (39-57) | -0.50 | -1.85 | -217 |  |
| (-0.555, 0.319] | 116 | 45% (36-54) | -0.23 | -1.35 | -157 |  |
| (0.319, 9.926] | 116 | 40% (31-49) | -1.26 | -2.75 | -319 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 117 | 44% (35-53) | -0.99 | -2.17 | -253 |  |
| (0.056, 0.127] | 116 | 49% (40-58) | +0.09 | -1.14 | -132 |  |
| (0.127, 0.924] | 116 | 40% (31-49) | -1.09 | -2.65 | -308 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 117 | 45% (37-54) | -0.11 | -1.08 | -127 |  |
| (0.223, 0.351] | 116 | 47% (39-56) | -0.58 | -2.16 | -250 |  |
| (0.351, 2.663] | 116 | 40% (31-49) | -1.30 | -2.73 | -316 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.397] | 117 | 44% (36-53) | -0.56 | -1.85 | -216 |  |
| (2.397, 3.61] | 116 | 52% (43-61) | +0.60 | -0.77 | -90 |  |
| (3.61, 19.488] | 116 | 36% (28-45) | -2.02 | -3.34 | -387 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 117 | 46% (37-55) | -0.16 | -0.89 | -104 |  |
| (0.105, 0.166] | 116 | 47% (38-56) | -0.77 | -1.90 | -220 |  |
| (0.166, 0.76] | 116 | 40% (31-49) | -1.06 | -3.18 | -369 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 75 | 45% (35-57) | -1.24 | -2.02 | -151 |  |
| (-0.793, 0.692] | 74 | 53% (41-64) | -0.05 | -0.63 | -46 |  |
| (0.692, 14.989] | 74 | 54% (43-65) | -0.48 | -1.21 | -90 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 77 | 48% (37-59) | -0.72 | -1.32 | -102 |  |
| (0.546, 0.861] | 76 | 55% (44-66) | -0.46 | -1.18 | -90 |  |
| (0.861, 3.799] | 77 | 48% (37-59) | -0.79 | -1.59 | -123 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.893] | 77 | 49% (38-60) | -1.12 | -1.72 | -133 |  |
| (0.893, 1.638] | 76 | 49% (38-60) | -0.67 | -1.35 | -103 |  |
| (1.638, 9.058] | 77 | 53% (42-64) | -0.19 | -1.02 | -78 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 77 | 45% (35-57) | -0.82 | -1.40 | -108 |  |
| (0.408, 0.622] | 76 | 61% (49-71) | -0.17 | -0.88 | -67 | ▲ |
| (0.622, 4.001] | 77 | 45% (35-57) | -0.98 | -1.81 | -139 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 44%
- Exit mix: stop 151, trail_stop 150, time_stop 38, eod 10

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 117 | 36% | 33% | 26% |
| (0.105, 0.166] | 116 | 45% | 47% | 4% |
| (0.166, 0.76] | 116 | 49% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
