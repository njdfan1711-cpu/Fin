# Scalp signal analysis (trail exits)

_409 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 409 | 46% (41-51) | -0.45 | -1.69 | -689 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 327 | -804 | -2.46 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 401 | -646 | -1.61 | +44 |
| skip when SPY is down on the day | 187 | -400 | -2.14 | 222 | -289 | -1.30 | +400 |
| skip when SPY is below its VWAP | 175 | -384 | -2.19 | 234 | -306 | -1.31 | +384 |
| skip when SPY fell over the last 15 min | 133 | -240 | -1.81 | 276 | -449 | -1.63 | +240 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 100 | -129 | -1.29 | 309 | -561 | -1.81 | +129 |
| skip stock not beating SPY over 15 min | 64 | -145 | -2.27 | 345 | -544 | -1.58 | +145 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 325 | -423 | -1.30 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 324 | -414 | -1.28 | +275 |
| skip when the stop is inside normal noise (range > stop) | 74 | -40 | -0.53 | 335 | -650 | -1.94 | +40 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 73 | -33 | -0.45 | 336 | -657 | -1.95 | +33 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -484 | -2.99 | 247 | -206 | -0.83 | +484 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | -1.37 | -2.83 | -141 |  |
| 60-240 | 172 | 42% (35-50) | -1.08 | -2.13 | -366 |  |
| 240-375 | 105 | 43% (34-52) | -1.34 | -2.82 | -296 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 122 | 44% (36-53) | -0.82 | -1.77 | -216 |  |
| -0.2 to 0 | 65 | 45% (33-57) | -0.99 | -2.84 | -185 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 175 | 43% (36-50) | -0.87 | -2.19 | -384 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 137 | 45% (36-53) | -0.31 | -1.31 | -180 |  |
| (0.122, 0.37] | 136 | 51% (43-60) | -0.34 | -1.56 | -212 |  |
| (0.37, 5.591] | 136 | 41% (33-50) | -0.69 | -2.19 | -298 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.137] | 134 | 52% (44-61) | +0.27 | -0.73 | -98 |  |
| (0.137, 0.461] | 133 | 41% (33-49) | -1.13 | -2.58 | -343 |  |
| (0.461, 4.846] | 134 | 46% (38-55) | -0.24 | -1.52 | -204 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.467] | 137 | 48% (40-56) | -0.43 | -1.72 | -235 |  |
| (-0.467, 0.4] | 136 | 47% (39-55) | -0.17 | -1.22 | -166 |  |
| (0.4, 9.926] | 136 | 42% (34-50) | -0.74 | -2.12 | -288 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 137 | 43% (35-51) | -1.06 | -2.17 | -297 |  |
| (0.0579, 0.134] | 136 | 49% (41-58) | +0.17 | -1.00 | -136 |  |
| (0.134, 0.924] | 136 | 45% (37-53) | -0.46 | -1.89 | -257 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 137 | 45% (37-54) | -0.13 | -1.05 | -144 |  |
| (0.221, 0.352] | 136 | 49% (40-57) | -0.56 | -2.07 | -281 |  |
| (0.352, 2.663] | 136 | 43% (35-52) | -0.65 | -1.94 | -264 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 137 | 48% (40-56) | +0.01 | -1.22 | -166 |  |
| (2.381, 3.466] | 136 | 52% (44-60) | +0.11 | -1.16 | -158 |  |
| (3.466, 19.488] | 136 | 37% (29-45) | -1.47 | -2.68 | -365 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 137 | 47% (39-56) | -0.15 | -0.87 | -119 |  |
| (0.106, 0.173] | 136 | 49% (40-57) | -0.54 | -1.61 | -219 |  |
| (0.173, 0.76] | 136 | 41% (33-50) | -0.66 | -2.59 | -352 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.876] | 95 | 42% (33-52) | -1.34 | -2.10 | -200 |  |
| (-0.876, 0.638] | 94 | 56% (46-66) | +0.53 | -0.10 | -9 | ▲ |
| (0.638, 14.989] | 94 | 56% (46-66) | -0.07 | -0.80 | -75 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 97 | 49% (40-59) | -0.63 | -1.24 | -121 |  |
| (0.556, 0.899] | 96 | 56% (46-66) | -0.19 | -0.90 | -87 | ▲ |
| (0.899, 3.799] | 97 | 48% (39-58) | -0.25 | -1.07 | -103 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.921] | 97 | 49% (40-59) | -0.93 | -1.55 | -151 |  |
| (0.921, 1.61] | 96 | 51% (41-61) | -0.23 | -0.89 | -85 |  |
| (1.61, 9.058] | 97 | 54% (44-63) | +0.09 | -0.77 | -75 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 97 | 47% (38-57) | -0.65 | -1.22 | -118 |  |
| (0.4, 0.644] | 96 | 57% (47-67) | -0.42 | -1.15 | -111 | ▲ |
| (0.644, 4.001] | 97 | 49% (40-59) | -0.01 | -0.84 | -82 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 178, stop 172, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 137 | 35% | 33% | 28% |
| (0.106, 0.173] | 136 | 43% | 49% | 3% |
| (0.173, 0.76] | 136 | 48% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
