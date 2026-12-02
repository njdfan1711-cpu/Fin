# Scalp signal analysis (trail exits)

_347 tagged trades, 44 trading days (2026-10-01 to 2026-12-02). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 347 | 44% (39-49) | -0.69 | -2.02 | -699 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | +17 | +0.28 | 284 | -717 | -2.52 | -17 |
| skip first 30 min | 5 | -22 | -4.48 | 342 | -677 | -1.98 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 190 | -369 | -1.94 | +330 |
| skip when SPY is below its VWAP | 143 | -339 | -2.37 | 204 | -360 | -1.77 | +339 |
| skip when SPY fell over the last 15 min | 113 | -211 | -1.87 | 234 | -489 | -2.09 | +211 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 86 | -229 | -2.66 | 261 | -470 | -1.80 | +229 |
| skip stock not beating SPY over 15 min | 55 | -137 | -2.49 | 292 | -562 | -1.93 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -265 | -3.58 | 273 | -434 | -1.59 | +265 |
| skip volume spikes above 5x average | 74 | -250 | -3.38 | 273 | -449 | -1.65 | +250 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 295 | -614 | -2.08 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 57 | -85 | -1.49 | 290 | -614 | -2.12 | +85 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -451 | -3.09 | 201 | -248 | -1.23 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 149 | 42% (35-50) | -1.10 | -2.20 | -328 |  |
| 240-375 | 93 | 40% (30-50) | -1.57 | -3.14 | -292 |  |
| 375-390 | 63 | 52% (40-64) | +1.63 | +0.28 | +17 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 78 | 37% (27-48) | -1.46 | -2.69 | -210 |  |
| > 0.2 | 112 | 46% (37-56) | -0.04 | -1.42 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (34-49) | -0.92 | -2.37 | -339 |  |
| above VWAP | 204 | 46% (39-52) | -0.52 | -1.77 | -360 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 116 | 41% (32-50) | -0.67 | -1.65 | -192 |  |
| (0.115, 0.369] | 115 | 53% (44-62) | -0.11 | -1.47 | -169 | ▲ |
| (0.369, 5.591] | 116 | 38% (30-47) | -1.28 | -2.92 | -339 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.125] | 114 | 50% (41-59) | +0.22 | -0.85 | -96 |  |
| (0.125, 0.445] | 114 | 43% (34-52) | -0.90 | -2.48 | -283 |  |
| (0.445, 4.846] | 114 | 39% (31-49) | -1.24 | -2.61 | -297 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.533] | 116 | 47% (39-56) | -0.52 | -1.88 | -218 |  |
| (-0.533, 0.332] | 115 | 44% (36-53) | -0.28 | -1.41 | -162 |  |
| (0.332, 9.926] | 116 | 40% (31-49) | -1.26 | -2.75 | -319 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 117 | 42% (33-51) | -1.14 | -2.32 | -272 |  |
| (0.0561, 0.128] | 114 | 50% (41-59) | +0.19 | -1.05 | -120 |  |
| (0.128, 0.924] | 116 | 40% (31-49) | -1.09 | -2.65 | -308 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 116 | 45% (36-54) | -0.14 | -1.12 | -130 |  |
| (0.223, 0.351] | 115 | 47% (38-56) | -0.62 | -2.20 | -254 |  |
| (0.351, 2.663] | 116 | 40% (31-49) | -1.30 | -2.73 | -316 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.392] | 116 | 45% (36-54) | -0.51 | -1.81 | -210 |  |
| (2.392, 3.574] | 115 | 51% (42-60) | +0.57 | -0.80 | -92 |  |
| (3.574, 19.488] | 116 | 35% (27-44) | -2.11 | -3.43 | -397 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 116 | 46% (37-55) | -0.19 | -0.92 | -107 |  |
| (0.105, 0.167] | 115 | 46% (37-55) | -0.81 | -1.94 | -224 |  |
| (0.167, 0.76] | 116 | 40% (31-49) | -1.06 | -3.18 | -369 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 75 | 45% (35-57) | -1.24 | -2.02 | -151 |  |
| (-0.793, 0.695] | 72 | 51% (40-63) | -0.15 | -0.73 | -53 |  |
| (0.695, 14.989] | 74 | 54% (43-65) | -0.48 | -1.21 | -90 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.55] | 76 | 47% (37-58) | -0.79 | -1.40 | -106 |  |
| (0.55, 0.871] | 76 | 55% (44-66) | -0.37 | -1.09 | -83 | ▲ |
| (0.871, 3.799] | 76 | 47% (37-58) | -0.93 | -1.73 | -132 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.889] | 76 | 49% (38-60) | -1.16 | -1.77 | -134 |  |
| (0.889, 1.617] | 76 | 50% (39-61) | -0.58 | -1.26 | -96 |  |
| (1.617, 9.058] | 76 | 51% (40-62) | -0.35 | -1.19 | -91 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 76 | 45% (34-56) | -0.89 | -1.47 | -111 |  |
| (0.408, 0.624] | 76 | 61% (49-71) | -0.17 | -0.89 | -68 | ▲ |
| (0.624, 4.001] | 76 | 45% (34-56) | -1.03 | -1.85 | -141 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 44%
- Exit mix: stop 151, trail_stop 149, time_stop 37, eod 10

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 116 | 36% | 33% | 27% |
| (0.105, 0.167] | 115 | 45% | 48% | 3% |
| (0.167, 0.76] | 116 | 49% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
