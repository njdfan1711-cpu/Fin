# Scalp signal analysis (trail exits)

_447 tagged trades, 60 trading days (2026-10-01 to 2026-12-24). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 447 | 47% (42-52) | -0.29 | -1.48 | -663 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +159 | +1.75 | 356 | -823 | -2.31 | -159 |
| skip first 30 min | 9 | -50 | -5.58 | 438 | -613 | -1.40 | +50 |
| skip when SPY is down on the day | 207 | -377 | -1.82 | 240 | -287 | -1.19 | +377 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 260 | -280 | -1.08 | +383 |
| skip when SPY fell over the last 15 min | 139 | -235 | -1.69 | 308 | -428 | -1.39 | +235 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 110 | -112 | -1.01 | 337 | -552 | -1.64 | +112 |
| skip stock not beating SPY over 15 min | 73 | -144 | -1.97 | 374 | -519 | -1.39 | +144 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -279 | -3.24 | 361 | -384 | -1.06 | +279 |
| skip volume spikes above 5x average | 88 | -277 | -3.14 | 359 | -387 | -1.08 | +277 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 370 | -638 | -1.72 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 82 | -17 | -0.21 | 365 | -646 | -1.77 | +17 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 170 | -451 | -2.66 | 277 | -212 | -0.76 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 53 | 40% (28-53) | -1.46 | -2.87 | -152 |  |
| 60-240 | 194 | 44% (38-51) | -0.89 | -1.89 | -366 |  |
| 240-375 | 109 | 43% (34-52) | -1.34 | -2.79 | -304 |  |
| 375-390 | 91 | 62% (51-71) | +2.90 | +1.75 | +159 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 72 | 46% (35-57) | -0.51 | -2.25 | -162 |  |
| 0 to 0.2 | 98 | 46% (36-56) | -0.13 | -1.25 | -123 |  |
| > 0.2 | 142 | 49% (41-57) | +0.06 | -1.15 | -164 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 260 | 49% (43-55) | +0.04 | -1.08 | -280 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 149 | 46% (38-54) | -0.29 | -1.20 | -178 |  |
| (0.116, 0.367] | 149 | 52% (44-60) | -0.06 | -1.25 | -187 |  |
| (0.367, 5.591] | 149 | 43% (35-51) | -0.54 | -2.00 | -298 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 146 | 52% (44-60) | +0.28 | -0.74 | -108 |  |
| (0.142, 0.462] | 146 | 44% (36-52) | -0.91 | -2.24 | -326 |  |
| (0.462, 4.846] | 146 | 47% (39-55) | +0.03 | -1.22 | -179 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.452] | 149 | 50% (42-58) | -0.18 | -1.42 | -212 |  |
| (-0.452, 0.395] | 149 | 50% (42-58) | +0.03 | -0.97 | -144 |  |
| (0.395, 9.926] | 149 | 42% (34-50) | -0.74 | -2.06 | -307 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 149 | 44% (36-52) | -1.02 | -2.09 | -312 |  |
| (0.0576, 0.134] | 149 | 50% (42-58) | +0.43 | -0.70 | -104 |  |
| (0.134, 0.924] | 149 | 47% (39-55) | -0.29 | -1.66 | -247 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 149 | 46% (38-54) | -0.10 | -0.99 | -148 |  |
| (0.223, 0.349] | 149 | 50% (42-58) | -0.25 | -1.57 | -234 |  |
| (0.349, 2.663] | 149 | 44% (37-52) | -0.54 | -1.89 | -282 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 149 | 48% (40-56) | -0.01 | -1.21 | -180 |  |
| (2.381, 3.318] | 149 | 56% (48-64) | +0.59 | -0.63 | -95 | ▲ |
| (3.318, 19.488] | 149 | 37% (30-45) | -1.45 | -2.61 | -389 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 149 | 49% (41-57) | -0.01 | -0.71 | -106 |  |
| (0.104, 0.167] | 149 | 48% (40-56) | -0.59 | -1.61 | -241 |  |
| (0.167, 0.76] | 149 | 44% (36-52) | -0.28 | -2.13 | -317 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 108 | 44% (35-54) | -0.93 | -1.70 | -183 |  |
| (-0.648, 0.658] | 106 | 61% (52-70) | +1.08 | +0.47 | +50 | ▲ |
| (0.658, 14.989] | 107 | 52% (43-62) | -0.43 | -1.16 | -124 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.541] | 110 | 52% (43-61) | -0.34 | -0.95 | -105 |  |
| (0.541, 0.864] | 109 | 56% (47-65) | -0.05 | -0.73 | -80 |  |
| (0.864, 3.799] | 109 | 50% (40-59) | -0.08 | -0.91 | -99 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 110 | 51% (42-60) | -0.71 | -1.31 | -145 |  |
| (0.884, 1.545] | 109 | 53% (44-62) | +0.07 | -0.60 | -65 |  |
| (1.545, 9.058] | 109 | 53% (44-62) | +0.17 | -0.68 | -74 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.385] | 110 | 50% (41-59) | -0.09 | -0.68 | -74 |  |
| (0.385, 0.618] | 109 | 58% (48-67) | -0.43 | -1.14 | -124 | ▲ |
| (0.618, 4.001] | 109 | 50% (40-59) | +0.05 | -0.79 | -86 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 196, stop 184, time_stop 51, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 149 | 34% | 33% | 28% |
| (0.104, 0.167] | 149 | 44% | 48% | 5% |
| (0.167, 0.76] | 149 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
