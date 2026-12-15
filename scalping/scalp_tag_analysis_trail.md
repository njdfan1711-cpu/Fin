# Scalp signal analysis (trail exits)

_417 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 417 | 46% (41-51) | -0.44 | -1.66 | -693 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 335 | -808 | -2.41 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 409 | -650 | -1.59 | +44 |
| skip when SPY is down on the day | 195 | -404 | -2.07 | 222 | -289 | -1.30 | +404 |
| skip when SPY is below its VWAP | 183 | -388 | -2.12 | 234 | -306 | -1.31 | +388 |
| skip when SPY fell over the last 15 min | 135 | -244 | -1.81 | 282 | -450 | -1.59 | +244 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 102 | -130 | -1.28 | 315 | -563 | -1.79 | +130 |
| skip stock not beating SPY over 15 min | 65 | -152 | -2.34 | 352 | -542 | -1.54 | +152 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 333 | -427 | -1.28 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 332 | -418 | -1.26 | +275 |
| skip when the stop is inside normal noise (range > stop) | 74 | -40 | -0.53 | 343 | -654 | -1.91 | +40 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 75 | -30 | -0.40 | 342 | -664 | -1.94 | +30 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -484 | -2.99 | 255 | -210 | -0.82 | +484 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | -1.37 | -2.83 | -141 |  |
| 60-240 | 180 | 43% (36-50) | -1.03 | -2.06 | -370 |  |
| 240-375 | 105 | 43% (34-52) | -1.34 | -2.82 | -296 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 130 | 45% (36-53) | -0.77 | -1.69 | -220 |  |
| -0.2 to 0 | 65 | 45% (33-57) | -0.99 | -2.84 | -185 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 183 | 43% (36-50) | -0.82 | -2.12 | -388 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 139 | 44% (36-52) | -0.40 | -1.39 | -193 |  |
| (0.123, 0.367] | 139 | 53% (44-61) | -0.17 | -1.34 | -186 |  |
| (0.367, 5.591] | 139 | 41% (33-49) | -0.75 | -2.26 | -314 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.141] | 137 | 52% (44-60) | +0.20 | -0.86 | -118 |  |
| (0.141, 0.46] | 136 | 41% (33-50) | -1.03 | -2.40 | -326 |  |
| (0.46, 4.846] | 136 | 46% (38-55) | -0.24 | -1.51 | -206 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 139 | 47% (39-55) | -0.57 | -1.85 | -257 |  |
| (-0.468, 0.395] | 139 | 48% (40-56) | -0.06 | -1.09 | -152 |  |
| (0.395, 9.926] | 139 | 42% (35-51) | -0.68 | -2.05 | -284 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 139 | 43% (35-51) | -1.08 | -2.19 | -305 |  |
| (0.0576, 0.134] | 139 | 49% (41-57) | +0.13 | -1.03 | -143 |  |
| (0.134, 0.924] | 139 | 45% (37-54) | -0.36 | -1.77 | -246 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 139 | 45% (37-54) | -0.15 | -1.06 | -147 |  |
| (0.224, 0.352] | 139 | 48% (40-56) | -0.53 | -1.96 | -273 |  |
| (0.352, 2.663] | 139 | 44% (36-52) | -0.64 | -1.97 | -274 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 139 | 49% (41-57) | +0.13 | -1.09 | -152 |  |
| (2.379, 3.366] | 139 | 53% (44-61) | +0.06 | -1.19 | -166 |  |
| (3.366, 19.488] | 139 | 36% (28-44) | -1.50 | -2.70 | -375 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 139 | 47% (39-56) | -0.09 | -0.81 | -112 |  |
| (0.106, 0.171] | 139 | 48% (40-56) | -0.65 | -1.70 | -236 |  |
| (0.171, 0.76] | 139 | 42% (34-50) | -0.57 | -2.49 | -345 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.817] | 97 | 42% (33-52) | -1.32 | -2.08 | -202 |  |
| (-0.817, 0.664] | 97 | 58% (48-67) | +0.74 | +0.12 | +11 | ▲ |
| (0.664, 14.989] | 97 | 55% (45-64) | -0.28 | -1.01 | -97 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 100 | 50% (40-60) | -0.49 | -1.10 | -110 |  |
| (0.556, 0.897] | 100 | 55% (45-64) | -0.33 | -1.03 | -103 |  |
| (0.897, 3.799] | 98 | 49% (39-59) | -0.21 | -1.03 | -101 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.925] | 100 | 51% (41-61) | -0.70 | -1.32 | -132 |  |
| (0.925, 1.624] | 99 | 51% (41-60) | -0.28 | -0.95 | -94 |  |
| (1.624, 9.058] | 99 | 53% (43-62) | -0.05 | -0.89 | -88 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.405] | 100 | 48% (38-58) | -0.48 | -1.06 | -106 |  |
| (0.405, 0.631] | 99 | 58% (48-67) | -0.42 | -1.15 | -114 | ▲ |
| (0.631, 4.001] | 99 | 48% (39-58) | -0.13 | -0.96 | -95 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 182, stop 176, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 139 | 35% | 34% | 27% |
| (0.106, 0.171] | 139 | 44% | 48% | 4% |
| (0.171, 0.76] | 139 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
