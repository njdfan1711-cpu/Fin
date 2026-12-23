# Scalp signal analysis (trail exits)

_446 tagged trades, 59 trading days (2026-10-01 to 2026-12-23). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 446 | 47% (42-52) | -0.28 | -1.47 | -658 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +159 | +1.75 | 355 | -817 | -2.30 | -159 |
| skip first 30 min | 9 | -50 | -5.58 | 437 | -607 | -1.39 | +50 |
| skip when SPY is down on the day | 207 | -377 | -1.82 | 239 | -281 | -1.18 | +377 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 259 | -274 | -1.06 | +383 |
| skip when SPY fell over the last 15 min | 139 | -235 | -1.69 | 307 | -422 | -1.38 | +235 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 109 | -105 | -0.96 | 337 | -553 | -1.64 | +105 |
| skip stock not beating SPY over 15 min | 72 | -139 | -1.93 | 374 | -519 | -1.39 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -279 | -3.24 | 360 | -379 | -1.05 | +279 |
| skip volume spikes above 5x average | 88 | -277 | -3.14 | 358 | -381 | -1.06 | +277 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 369 | -632 | -1.71 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 82 | -17 | -0.21 | 364 | -640 | -1.76 | +17 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 170 | -451 | -2.66 | 276 | -206 | -0.75 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 194 | 44% (38-51) | -0.89 | -1.89 | -366 |  |
| 240-375 | 109 | 43% (34-52) | -1.34 | -2.79 | -304 |  |
| 375-390 | 91 | 62% (51-71) | +2.90 | +1.75 | +159 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 72 | 46% (35-57) | -0.51 | -2.25 | -162 |  |
| 0 to 0.2 | 98 | 46% (36-56) | -0.13 | -1.25 | -123 |  |
| > 0.2 | 141 | 49% (41-57) | +0.10 | -1.12 | -158 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 259 | 49% (43-55) | +0.06 | -1.06 | -274 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 149 | 46% (38-54) | -0.23 | -1.14 | -170 |  |
| (0.118, 0.367] | 148 | 52% (44-60) | -0.08 | -1.28 | -190 |  |
| (0.367, 5.591] | 149 | 43% (35-51) | -0.54 | -2.00 | -298 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 146 | 53% (45-61) | +0.33 | -0.69 | -101 |  |
| (0.144, 0.463] | 145 | 43% (36-52) | -0.93 | -2.26 | -328 |  |
| (0.463, 4.846] | 146 | 47% (39-55) | +0.03 | -1.22 | -179 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.457] | 149 | 50% (42-58) | -0.18 | -1.42 | -212 |  |
| (-0.457, 0.397] | 148 | 50% (42-58) | +0.07 | -0.93 | -138 |  |
| (0.397, 9.926] | 149 | 42% (34-50) | -0.74 | -2.06 | -307 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 149 | 44% (37-52) | -0.94 | -2.01 | -299 |  |
| (0.0578, 0.134] | 148 | 50% (42-58) | +0.38 | -0.75 | -111 |  |
| (0.134, 0.924] | 149 | 47% (39-55) | -0.29 | -1.66 | -247 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 149 | 47% (39-55) | -0.04 | -0.93 | -139 |  |
| (0.223, 0.349] | 148 | 50% (42-58) | -0.28 | -1.60 | -237 |  |
| (0.349, 2.663] | 149 | 44% (37-52) | -0.54 | -1.89 | -282 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.382] | 149 | 48% (40-56) | -0.02 | -1.21 | -181 |  |
| (2.382, 3.325] | 148 | 57% (49-64) | +0.63 | -0.60 | -88 | ▲ |
| (3.325, 19.488] | 149 | 37% (30-45) | -1.45 | -2.61 | -389 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 149 | 49% (41-57) | -0.01 | -0.71 | -106 |  |
| (0.104, 0.167] | 148 | 49% (41-57) | -0.56 | -1.59 | -235 |  |
| (0.167, 0.76] | 149 | 44% (36-52) | -0.28 | -2.13 | -317 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 108 | 44% (35-54) | -0.93 | -1.70 | -183 |  |
| (-0.648, 0.658] | 105 | 62% (52-71) | +1.14 | +0.53 | +56 | ▲ |
| (0.658, 14.989] | 107 | 52% (43-62) | -0.43 | -1.16 | -124 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.538] | 109 | 51% (42-61) | -0.41 | -1.02 | -111 |  |
| (0.538, 0.868] | 109 | 57% (48-66) | +0.06 | -0.62 | -68 | ▲ |
| (0.868, 3.799] | 109 | 50% (40-59) | -0.08 | -0.91 | -99 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 109 | 51% (42-61) | -0.67 | -1.28 | -139 |  |
| (0.884, 1.556] | 109 | 53% (44-62) | +0.07 | -0.60 | -65 |  |
| (1.556, 9.058] | 109 | 53% (44-62) | +0.17 | -0.68 | -74 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.386] | 109 | 50% (41-60) | -0.04 | -0.63 | -69 |  |
| (0.386, 0.62] | 109 | 58% (48-67) | -0.43 | -1.14 | -124 | ▲ |
| (0.62, 4.001] | 109 | 50% (40-59) | +0.05 | -0.79 | -86 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 196, stop 184, time_stop 50, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 149 | 34% | 33% | 28% |
| (0.104, 0.167] | 148 | 44% | 48% | 4% |
| (0.167, 0.76] | 149 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
