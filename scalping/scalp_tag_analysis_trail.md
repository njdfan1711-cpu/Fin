# Scalp signal analysis (trail exits)

_445 tagged trades, 59 trading days (2026-10-01 to 2026-12-23). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 445 | 47% (43-52) | -0.27 | -1.47 | -652 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +159 | +1.75 | 354 | -812 | -2.29 | -159 |
| skip first 30 min | 9 | -50 | -5.58 | 436 | -602 | -1.38 | +50 |
| skip when SPY is down on the day | 207 | -377 | -1.82 | 238 | -276 | -1.16 | +377 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 258 | -269 | -1.04 | +383 |
| skip when SPY fell over the last 15 min | 139 | -235 | -1.69 | 306 | -417 | -1.36 | +235 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 109 | -105 | -0.96 | 336 | -548 | -1.63 | +105 |
| skip stock not beating SPY over 15 min | 72 | -139 | -1.93 | 373 | -514 | -1.38 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -279 | -3.24 | 359 | -374 | -1.04 | +279 |
| skip volume spikes above 5x average | 87 | -271 | -3.12 | 358 | -381 | -1.06 | +271 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 368 | -627 | -1.70 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 82 | -17 | -0.21 | 363 | -635 | -1.75 | +17 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 169 | -446 | -2.64 | 276 | -206 | -0.75 | +446 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 193 | 45% (38-52) | -0.87 | -1.87 | -361 |  |
| 240-375 | 109 | 43% (34-52) | -1.34 | -2.79 | -304 |  |
| 375-390 | 91 | 62% (51-71) | +2.90 | +1.75 | +159 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 72 | 46% (35-57) | -0.51 | -2.25 | -162 |  |
| 0 to 0.2 | 98 | 46% (36-56) | -0.13 | -1.25 | -123 |  |
| > 0.2 | 140 | 49% (41-57) | +0.13 | -1.09 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 258 | 49% (43-55) | +0.08 | -1.04 | -269 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 149 | 46% (38-54) | -0.23 | -1.14 | -170 |  |
| (0.117, 0.367] | 148 | 53% (45-61) | -0.02 | -1.22 | -180 |  |
| (0.367, 5.591] | 148 | 43% (35-51) | -0.57 | -2.04 | -302 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 146 | 53% (45-61) | +0.32 | -0.70 | -102 |  |
| (0.146, 0.463] | 145 | 43% (36-52) | -0.94 | -2.27 | -329 |  |
| (0.463, 4.846] | 145 | 48% (40-56) | +0.07 | -1.18 | -171 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.461] | 149 | 50% (42-58) | -0.18 | -1.42 | -212 |  |
| (-0.461, 0.394] | 148 | 50% (42-58) | +0.07 | -0.93 | -138 |  |
| (0.394, 9.926] | 148 | 42% (34-50) | -0.71 | -2.04 | -302 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 149 | 44% (37-52) | -0.94 | -2.01 | -299 |  |
| (0.0579, 0.134] | 148 | 50% (42-58) | +0.38 | -0.76 | -112 |  |
| (0.134, 0.924] | 148 | 47% (39-55) | -0.26 | -1.63 | -241 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 149 | 48% (40-56) | +0.00 | -0.89 | -132 |  |
| (0.225, 0.35] | 148 | 50% (42-58) | -0.28 | -1.60 | -237 |  |
| (0.35, 2.663] | 148 | 44% (36-52) | -0.55 | -1.91 | -283 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 149 | 48% (40-56) | -0.02 | -1.21 | -181 |  |
| (2.381, 3.31] | 148 | 57% (49-64) | +0.63 | -0.60 | -88 | ▲ |
| (3.31, 19.488] | 148 | 37% (30-45) | -1.43 | -2.59 | -384 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 150 | 49% (41-57) | -0.01 | -0.72 | -108 |  |
| (0.105, 0.168] | 147 | 49% (41-57) | -0.51 | -1.54 | -226 |  |
| (0.168, 0.76] | 148 | 43% (36-51) | -0.30 | -2.15 | -319 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 107 | 45% (36-54) | -0.90 | -1.66 | -178 |  |
| (-0.648, 0.658] | 106 | 62% (53-71) | +1.15 | +0.54 | +57 | ▲ |
| (0.658, 14.989] | 106 | 52% (42-61) | -0.46 | -1.19 | -126 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.542] | 109 | 52% (43-61) | -0.30 | -0.91 | -99 |  |
| (0.542, 0.872] | 108 | 56% (47-65) | -0.00 | -0.69 | -75 |  |
| (0.872, 3.799] | 109 | 50% (40-59) | -0.08 | -0.91 | -99 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 109 | 51% (42-61) | -0.67 | -1.28 | -139 |  |
| (0.884, 1.54] | 108 | 53% (43-62) | +0.04 | -0.62 | -67 |  |
| (1.54, 9.058] | 109 | 54% (45-63) | +0.24 | -0.62 | -68 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.387] | 109 | 51% (42-61) | +0.01 | -0.57 | -62 |  |
| (0.387, 0.622] | 108 | 57% (48-66) | -0.45 | -1.16 | -125 | ▲ |
| (0.622, 4.001] | 109 | 50% (40-59) | +0.05 | -0.79 | -86 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 196, stop 183, time_stop 50, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 150 | 34% | 33% | 28% |
| (0.105, 0.168] | 147 | 44% | 48% | 4% |
| (0.168, 0.76] | 148 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
