# Scalp signal analysis (trail exits)

_430 tagged trades, 55 trading days (2026-10-01 to 2026-12-17). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 430 | 47% (42-51) | -0.39 | -1.60 | -687 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 83 | +115 | +1.39 | 347 | -803 | -2.31 | -115 |
| skip first 30 min | 8 | -44 | -5.46 | 422 | -644 | -1.53 | +44 |
| skip when SPY is down on the day | 202 | -392 | -1.94 | 228 | -295 | -1.29 | +392 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 243 | -304 | -1.25 | +383 |
| skip when SPY fell over the last 15 min | 137 | -241 | -1.76 | 293 | -447 | -1.52 | +241 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 106 | -141 | -1.33 | 324 | -547 | -1.69 | +141 |
| skip stock not beating SPY over 15 min | 69 | -137 | -1.99 | 361 | -550 | -1.52 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -272 | -3.20 | 345 | -415 | -1.20 | +272 |
| skip volume spikes above 5x average | 86 | -265 | -3.08 | 344 | -423 | -1.23 | +265 |
| skip when the stop is inside normal noise (range > stop) | 75 | -46 | -0.62 | 355 | -641 | -1.81 | +46 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 78 | -35 | -0.45 | 352 | -653 | -1.85 | +35 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -489 | -2.96 | 265 | -198 | -0.75 | +489 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | -1.30 | -2.74 | -140 |  |
| 60-240 | 189 | 44% (37-51) | -0.91 | -1.92 | -363 |  |
| 240-375 | 107 | 43% (34-52) | -1.34 | -2.81 | -300 |  |
| 375-390 | 83 | 60% (49-70) | +2.57 | +1.39 | +115 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 68 | 46% (34-57) | -0.82 | -2.61 | -177 |  |
| 0 to 0.2 | 92 | 43% (34-54) | -0.40 | -1.55 | -143 |  |
| > 0.2 | 136 | 49% (41-58) | +0.12 | -1.12 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 243 | 48% (42-54) | -0.10 | -1.25 | -304 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 144 | 47% (39-55) | -0.22 | -1.14 | -164 |  |
| (0.12, 0.368] | 143 | 52% (44-60) | -0.18 | -1.39 | -199 |  |
| (0.368, 5.591] | 143 | 41% (33-49) | -0.77 | -2.27 | -324 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 141 | 53% (45-61) | +0.30 | -0.74 | -104 |  |
| (0.144, 0.464] | 140 | 42% (34-50) | -0.99 | -2.35 | -328 |  |
| (0.464, 4.846] | 141 | 46% (38-54) | -0.25 | -1.50 | -211 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.461] | 144 | 48% (40-56) | -0.51 | -1.76 | -254 |  |
| (-0.461, 0.398] | 143 | 49% (41-57) | -0.00 | -1.03 | -147 |  |
| (0.398, 9.926] | 143 | 43% (35-51) | -0.66 | -2.01 | -287 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 145 | 43% (36-52) | -0.97 | -2.05 | -298 |  |
| (0.0584, 0.134] | 142 | 50% (42-58) | +0.25 | -0.90 | -128 |  |
| (0.134, 0.924] | 143 | 46% (38-54) | -0.44 | -1.83 | -261 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 144 | 47% (39-55) | -0.02 | -0.92 | -133 |  |
| (0.225, 0.352] | 143 | 49% (41-57) | -0.48 | -1.89 | -270 |  |
| (0.352, 2.663] | 143 | 43% (36-52) | -0.67 | -1.99 | -284 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 144 | 49% (41-57) | +0.09 | -1.12 | -162 |  |
| (2.377, 3.339] | 143 | 54% (46-62) | +0.14 | -1.10 | -157 |  |
| (3.339, 19.488] | 143 | 37% (30-45) | -1.40 | -2.58 | -369 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 144 | 49% (41-57) | -0.01 | -0.73 | -105 |  |
| (0.106, 0.171] | 143 | 49% (41-57) | -0.61 | -1.63 | -234 |  |
| (0.171, 0.76] | 143 | 42% (34-50) | -0.55 | -2.44 | -349 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.695] | 102 | 42% (33-52) | -1.31 | -2.05 | -210 |  |
| (-0.695, 0.675] | 101 | 61% (52-70) | +0.99 | +0.36 | +37 | ▲ |
| (0.675, 14.989] | 101 | 53% (44-63) | -0.35 | -1.08 | -109 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.555] | 104 | 51% (41-60) | -0.41 | -1.02 | -106 |  |
| (0.555, 0.889] | 103 | 57% (48-66) | -0.10 | -0.78 | -81 | ▲ |
| (0.889, 3.799] | 104 | 48% (39-58) | -0.34 | -1.17 | -122 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.893] | 104 | 52% (42-61) | -0.62 | -1.23 | -128 |  |
| (0.893, 1.589] | 103 | 51% (42-61) | -0.18 | -0.85 | -88 |  |
| (1.589, 9.058] | 104 | 53% (43-62) | -0.05 | -0.90 | -93 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 104 | 49% (40-59) | -0.43 | -1.01 | -105 |  |
| (0.397, 0.63] | 103 | 58% (49-67) | -0.33 | -1.05 | -108 | ▲ |
| (0.63, 4.001] | 104 | 49% (40-59) | -0.09 | -0.92 | -96 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 190, stop 179, time_stop 47, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 144 | 35% | 34% | 28% |
| (0.106, 0.171] | 143 | 43% | 49% | 3% |
| (0.171, 0.76] | 143 | 47% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
