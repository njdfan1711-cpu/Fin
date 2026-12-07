# Scalp signal analysis (trail exits)

_370 tagged trades, 47 trading days (2026-10-01 to 2026-12-07). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 370 | 44% (39-49) | -0.70 | -1.99 | -737 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 71 | +22 | +0.30 | 299 | -758 | -2.54 | -22 |
| skip first 30 min | 5 | -22 | -4.48 | 365 | -714 | -1.96 | +22 |
| skip when SPY is down on the day | 169 | -372 | -2.20 | 201 | -365 | -1.82 | +372 |
| skip when SPY is below its VWAP | 152 | -357 | -2.35 | 218 | -380 | -1.74 | +357 |
| skip when SPY fell over the last 15 min | 120 | -217 | -1.81 | 250 | -520 | -2.08 | +217 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 91 | -242 | -2.65 | 279 | -495 | -1.78 | +242 |
| skip stock not beating SPY over 15 min | 59 | -142 | -2.41 | 311 | -595 | -1.91 | +142 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -270 | -3.55 | 294 | -467 | -1.59 | +270 |
| skip volume spikes above 5x average | 78 | -247 | -3.17 | 292 | -490 | -1.68 | +247 |
| skip when the stop is inside normal noise (range > stop) | 56 | -91 | -1.63 | 314 | -646 | -2.06 | +91 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 63 | -97 | -1.55 | 307 | -639 | -2.08 | +97 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -465 | -3.08 | 219 | -272 | -1.24 | +465 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 161 | 42% (34-49) | -1.16 | -2.23 | -360 |  |
| 240-375 | 96 | 40% (30-50) | -1.60 | -3.14 | -302 |  |
| 375-390 | 71 | 54% (42-65) | +1.57 | +0.30 | +22 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 110 | 44% (35-53) | -0.73 | -1.67 | -183 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 152 | 41% (33-49) | -0.95 | -2.35 | -357 |  |
| above VWAP | 218 | 46% (39-53) | -0.53 | -1.74 | -380 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 124 | 42% (34-51) | -0.59 | -1.55 | -192 |  |
| (0.117, 0.368] | 123 | 51% (42-60) | -0.29 | -1.60 | -197 |  |
| (0.368, 5.591] | 123 | 38% (30-47) | -1.24 | -2.83 | -348 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.128] | 122 | 52% (43-60) | +0.31 | -0.73 | -89 |  |
| (0.128, 0.446] | 121 | 42% (34-51) | -1.02 | -2.54 | -307 |  |
| (0.446, 4.846] | 122 | 39% (30-47) | -1.28 | -2.61 | -318 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 124 | 47% (38-56) | -0.53 | -1.84 | -228 |  |
| (-0.572, 0.285] | 124 | 43% (34-52) | -0.48 | -1.58 | -196 |  |
| (0.285, 9.926] | 122 | 42% (33-51) | -1.11 | -2.56 | -312 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 125 | 42% (33-50) | -1.23 | -2.37 | -296 |  |
| (0.0561, 0.127] | 122 | 48% (40-57) | +0.01 | -1.19 | -146 |  |
| (0.127, 0.924] | 123 | 41% (33-50) | -0.88 | -2.39 | -295 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 124 | 44% (35-52) | -0.31 | -1.25 | -156 |  |
| (0.219, 0.349] | 123 | 48% (39-57) | -0.49 | -1.95 | -240 |  |
| (0.349, 2.663] | 123 | 40% (32-49) | -1.32 | -2.78 | -342 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.408] | 124 | 44% (36-53) | -0.62 | -1.94 | -241 |  |
| (2.408, 3.502] | 123 | 51% (42-60) | +0.57 | -0.70 | -86 |  |
| (3.502, 19.488] | 123 | 36% (28-45) | -2.07 | -3.33 | -410 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 124 | 44% (36-53) | -0.35 | -1.07 | -132 |  |
| (0.105, 0.167] | 123 | 47% (39-56) | -0.78 | -1.89 | -233 |  |
| (0.167, 0.76] | 123 | 40% (32-49) | -0.99 | -3.02 | -371 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.92] | 82 | 41% (31-52) | -1.39 | -2.17 | -178 |  |
| (-0.92, 0.658] | 81 | 53% (42-64) | -0.09 | -0.67 | -54 |  |
| (0.658, 14.989] | 81 | 54% (44-65) | -0.50 | -1.23 | -99 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 84 | 45% (35-56) | -0.95 | -1.55 | -130 |  |
| (0.546, 0.861] | 83 | 55% (45-66) | -0.37 | -1.09 | -90 | ▲ |
| (0.861, 3.799] | 84 | 48% (37-58) | -0.84 | -1.63 | -137 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.921] | 84 | 50% (40-60) | -0.97 | -1.59 | -133 |  |
| (0.921, 1.68] | 83 | 45% (34-55) | -1.13 | -1.80 | -149 |  |
| (1.68, 9.058] | 84 | 54% (43-64) | -0.07 | -0.90 | -75 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 84 | 45% (35-56) | -0.85 | -1.42 | -119 |  |
| (0.406, 0.624] | 83 | 59% (48-69) | -0.32 | -1.05 | -87 | ▲ |
| (0.624, 4.001] | 84 | 44% (34-55) | -0.99 | -1.81 | -152 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: stop 159, trail_stop 157, time_stop 41, eod 13

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 124 | 36% | 32% | 27% |
| (0.105, 0.167] | 123 | 45% | 47% | 4% |
| (0.167, 0.76] | 123 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
