# Scalp signal analysis (trail exits)

_408 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 408 | 46% (41-50) | -0.46 | -1.69 | -691 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 326 | -806 | -2.47 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 400 | -648 | -1.62 | +44 |
| skip when SPY is down on the day | 186 | -402 | -2.16 | 222 | -289 | -1.30 | +402 |
| skip when SPY is below its VWAP | 174 | -386 | -2.22 | 234 | -306 | -1.31 | +386 |
| skip when SPY fell over the last 15 min | 133 | -240 | -1.81 | 275 | -451 | -1.64 | +240 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 100 | -137 | -1.37 | 308 | -555 | -1.80 | +137 |
| skip stock not beating SPY over 15 min | 64 | -145 | -2.27 | 344 | -546 | -1.59 | +145 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 324 | -425 | -1.31 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 323 | -416 | -1.29 | +275 |
| skip when the stop is inside normal noise (range > stop) | 73 | -41 | -0.57 | 335 | -650 | -1.94 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 72 | -35 | -0.48 | 336 | -657 | -1.95 | +35 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 161 | -486 | -3.02 | 247 | -206 | -0.83 | +486 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | -1.37 | -2.83 | -141 |  |
| 60-240 | 171 | 42% (35-50) | -1.11 | -2.15 | -368 |  |
| 240-375 | 105 | 43% (34-52) | -1.34 | -2.82 | -296 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 121 | 44% (35-53) | -0.86 | -1.80 | -217 |  |
| -0.2 to 0 | 65 | 45% (33-57) | -0.99 | -2.84 | -185 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 174 | 43% (35-50) | -0.89 | -2.22 | -386 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 136 | 45% (37-53) | -0.38 | -1.32 | -180 |  |
| (0.122, 0.37] | 136 | 51% (43-60) | -0.24 | -1.52 | -206 |  |
| (0.37, 5.591] | 136 | 40% (33-49) | -0.76 | -2.25 | -306 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 134 | 52% (44-61) | +0.27 | -0.73 | -98 |  |
| (0.135, 0.46] | 133 | 41% (33-49) | -1.13 | -2.58 | -343 |  |
| (0.46, 4.846] | 133 | 46% (38-54) | -0.27 | -1.55 | -206 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 136 | 48% (40-56) | -0.45 | -1.75 | -238 |  |
| (-0.468, 0.398] | 136 | 47% (39-55) | -0.22 | -1.26 | -172 |  |
| (0.398, 9.926] | 136 | 42% (34-50) | -0.70 | -2.07 | -282 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 136 | 43% (35-52) | -1.03 | -2.14 | -291 |  |
| (0.0579, 0.134] | 136 | 49% (40-57) | +0.03 | -1.14 | -156 |  |
| (0.134, 0.924] | 136 | 45% (37-53) | -0.38 | -1.80 | -244 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 136 | 46% (37-54) | -0.09 | -1.01 | -137 |  |
| (0.221, 0.352] | 136 | 49% (40-57) | -0.56 | -2.01 | -273 |  |
| (0.352, 2.663] | 136 | 43% (35-51) | -0.72 | -2.06 | -281 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 136 | 49% (40-57) | +0.06 | -1.18 | -160 |  |
| (2.381, 3.478] | 136 | 51% (43-60) | +0.04 | -1.23 | -167 |  |
| (3.478, 19.488] | 136 | 37% (29-45) | -1.47 | -2.68 | -365 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 136 | 47% (39-55) | -0.18 | -0.90 | -122 |  |
| (0.106, 0.173] | 136 | 49% (40-57) | -0.58 | -1.65 | -224 |  |
| (0.173, 0.76] | 136 | 41% (33-50) | -0.61 | -2.54 | -345 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.879] | 94 | 41% (32-52) | -1.41 | -2.17 | -204 |  |
| (-0.879, 0.644] | 94 | 56% (46-66) | +0.55 | -0.08 | -7 | ▲ |
| (0.644, 14.989] | 94 | 56% (46-66) | -0.07 | -0.80 | -75 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 97 | 49% (40-59) | -0.63 | -1.24 | -121 |  |
| (0.556, 0.898] | 96 | 56% (46-66) | -0.19 | -0.90 | -87 | ▲ |
| (0.898, 3.799] | 96 | 48% (38-58) | -0.29 | -1.10 | -105 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 97 | 49% (40-59) | -0.93 | -1.55 | -151 |  |
| (0.918, 1.605] | 96 | 51% (41-61) | -0.23 | -0.89 | -85 |  |
| (1.605, 9.058] | 96 | 53% (43-63) | +0.05 | -0.80 | -77 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 97 | 47% (38-57) | -0.65 | -1.22 | -118 |  |
| (0.398, 0.644] | 96 | 57% (47-67) | -0.42 | -1.15 | -111 | ▲ |
| (0.644, 4.001] | 96 | 49% (39-59) | -0.05 | -0.87 | -83 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 177, stop 172, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 136 | 35% | 33% | 28% |
| (0.106, 0.173] | 136 | 43% | 49% | 4% |
| (0.173, 0.76] | 136 | 48% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
