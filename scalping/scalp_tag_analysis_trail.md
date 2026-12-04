# Scalp signal analysis (trail exits)

_360 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 360 | 44% (39-50) | -0.66 | -1.96 | -705 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +24 | +0.36 | 293 | -730 | -2.49 | -24 |
| skip first 30 min | 5 | -22 | -4.48 | 355 | -683 | -1.92 | +22 |
| skip when SPY is down on the day | 159 | -341 | -2.14 | 201 | -365 | -1.82 | +341 |
| skip when SPY is below its VWAP | 144 | -339 | -2.35 | 216 | -367 | -1.70 | +339 |
| skip when SPY fell over the last 15 min | 118 | -204 | -1.73 | 242 | -502 | -2.07 | +204 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 89 | -231 | -2.60 | 271 | -474 | -1.75 | +231 |
| skip stock not beating SPY over 15 min | 57 | -130 | -2.29 | 303 | -575 | -1.90 | +130 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -263 | -3.50 | 285 | -443 | -1.55 | +263 |
| skip volume spikes above 5x average | 76 | -244 | -3.21 | 284 | -462 | -1.63 | +244 |
| skip when the stop is inside normal noise (range > stop) | 54 | -79 | -1.46 | 306 | -627 | -2.05 | +79 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 60 | -78 | -1.30 | 300 | -627 | -2.09 | +78 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 149 | -451 | -3.03 | 211 | -255 | -1.21 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 157 | 42% (35-50) | -1.11 | -2.19 | -343 |  |
| 240-375 | 94 | 40% (31-51) | -1.52 | -3.08 | -290 |  |
| 375-390 | 67 | 55% (43-67) | +1.67 | +0.36 | +24 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 100 | 46% (37-56) | -0.55 | -1.52 | -152 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 42% (34-50) | -0.91 | -2.35 | -339 |  |
| above VWAP | 216 | 46% (40-53) | -0.49 | -1.70 | -367 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 120 | 42% (33-51) | -0.58 | -1.56 | -187 |  |
| (0.116, 0.367] | 120 | 52% (43-60) | -0.22 | -1.55 | -187 |  |
| (0.367, 5.591] | 120 | 40% (32-49) | -1.16 | -2.77 | -332 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 119 | 51% (42-60) | +0.31 | -0.74 | -88 |  |
| (0.124, 0.442] | 118 | 43% (35-52) | -0.94 | -2.48 | -293 |  |
| (0.442, 4.846] | 118 | 40% (31-49) | -1.20 | -2.56 | -302 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.56] | 120 | 48% (39-56) | -0.53 | -1.87 | -225 |  |
| (-0.56, 0.287] | 120 | 44% (36-53) | -0.32 | -1.43 | -172 |  |
| (0.287, 9.926] | 120 | 42% (33-51) | -1.11 | -2.58 | -309 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 121 | 43% (35-52) | -1.09 | -2.25 | -272 |  |
| (0.0561, 0.127] | 119 | 49% (40-58) | +0.06 | -1.16 | -138 |  |
| (0.127, 0.924] | 120 | 42% (33-51) | -0.93 | -2.46 | -296 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.222] | 120 | 45% (36-54) | -0.14 | -1.10 | -132 |  |
| (0.222, 0.351] | 120 | 48% (39-56) | -0.62 | -2.16 | -259 |  |
| (0.351, 2.663] | 120 | 41% (32-50) | -1.21 | -2.61 | -314 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 120 | 45% (36-54) | -0.52 | -1.80 | -216 |  |
| (2.395, 3.502] | 120 | 52% (44-61) | +0.62 | -0.74 | -88 |  |
| (3.502, 19.488] | 120 | 36% (28-45) | -2.06 | -3.34 | -401 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 120 | 46% (37-55) | -0.17 | -0.88 | -105 |  |
| (0.104, 0.166] | 121 | 47% (38-56) | -0.77 | -1.87 | -226 |  |
| (0.166, 0.76] | 119 | 40% (32-49) | -1.02 | -3.14 | -374 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 79 | 43% (33-54) | -1.40 | -2.19 | -173 |  |
| (-0.793, 0.697] | 77 | 53% (42-64) | -0.03 | -0.62 | -47 |  |
| (0.697, 14.989] | 78 | 56% (45-67) | -0.30 | -1.02 | -80 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.545] | 81 | 47% (36-58) | -0.78 | -1.38 | -112 |  |
| (0.545, 0.855] | 80 | 55% (44-65) | -0.58 | -1.30 | -104 |  |
| (0.855, 3.799] | 80 | 50% (39-61) | -0.58 | -1.38 | -110 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.891] | 81 | 49% (39-60) | -1.06 | -1.67 | -135 |  |
| (0.891, 1.644] | 80 | 48% (37-58) | -0.82 | -1.50 | -120 |  |
| (1.644, 9.058] | 80 | 55% (44-65) | -0.07 | -0.89 | -71 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 81 | 46% (35-56) | -0.79 | -1.37 | -111 |  |
| (0.408, 0.624] | 80 | 61% (50-71) | -0.13 | -0.85 | -68 | ▲ |
| (0.624, 4.001] | 80 | 45% (35-56) | -1.02 | -1.84 | -148 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 155, stop 154, time_stop 40, eod 11

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 120 | 35% | 33% | 28% |
| (0.104, 0.166] | 121 | 45% | 47% | 4% |
| (0.166, 0.76] | 119 | 49% | 49% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
