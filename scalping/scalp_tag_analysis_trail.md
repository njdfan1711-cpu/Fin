# Scalp signal analysis (trail exits)

_425 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 425 | 46% (42-51) | -0.40 | -1.62 | -688 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 343 | -802 | -2.34 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 417 | -644 | -1.55 | +44 |
| skip when SPY is down on the day | 202 | -392 | -1.94 | 223 | -296 | -1.33 | +392 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 238 | -305 | -1.28 | +383 |
| skip when SPY fell over the last 15 min | 137 | -241 | -1.76 | 288 | -447 | -1.55 | +241 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 104 | -137 | -1.32 | 321 | -551 | -1.72 | +137 |
| skip stock not beating SPY over 15 min | 67 | -149 | -2.22 | 358 | -539 | -1.51 | +149 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 341 | -422 | -1.24 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 340 | -413 | -1.21 | +275 |
| skip when the stop is inside normal noise (range > stop) | 75 | -46 | -0.62 | 350 | -642 | -1.83 | +46 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 77 | -36 | -0.46 | 348 | -653 | -1.88 | +36 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -489 | -2.96 | 260 | -199 | -0.77 | +489 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | -1.30 | -2.74 | -140 |  |
| 60-240 | 187 | 44% (37-51) | -0.94 | -1.96 | -367 |  |
| 240-375 | 105 | 43% (34-52) | -1.34 | -2.82 | -296 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 68 | 46% (34-57) | -0.82 | -2.61 | -177 |  |
| 0 to 0.2 | 92 | 43% (34-54) | -0.40 | -1.55 | -143 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 238 | 48% (42-54) | -0.12 | -1.28 | -305 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 142 | 46% (38-55) | -0.31 | -1.24 | -176 |  |
| (0.12, 0.368] | 141 | 52% (44-60) | -0.15 | -1.37 | -193 |  |
| (0.368, 5.591] | 142 | 41% (33-49) | -0.75 | -2.25 | -319 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 139 | 53% (44-61) | +0.21 | -0.83 | -116 |  |
| (0.145, 0.462] | 139 | 42% (35-51) | -0.95 | -2.31 | -320 |  |
| (0.462, 4.846] | 139 | 46% (38-54) | -0.23 | -1.50 | -208 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.465] | 142 | 47% (39-55) | -0.53 | -1.80 | -256 |  |
| (-0.465, 0.391] | 141 | 49% (41-57) | -0.04 | -1.07 | -151 |  |
| (0.391, 9.926] | 142 | 43% (35-51) | -0.63 | -1.99 | -282 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0581] | 142 | 44% (36-52) | -1.04 | -2.14 | -303 |  |
| (0.0581, 0.134] | 141 | 50% (42-58) | +0.29 | -0.87 | -122 |  |
| (0.134, 0.924] | 142 | 46% (38-54) | -0.45 | -1.85 | -262 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 142 | 46% (38-55) | -0.10 | -1.01 | -144 |  |
| (0.223, 0.352] | 141 | 49% (41-57) | -0.47 | -1.88 | -266 |  |
| (0.352, 2.663] | 142 | 44% (36-52) | -0.64 | -1.96 | -279 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 142 | 49% (41-57) | +0.11 | -1.11 | -157 |  |
| (2.378, 3.338] | 141 | 53% (45-61) | +0.10 | -1.14 | -161 |  |
| (3.338, 19.488] | 142 | 37% (30-46) | -1.42 | -2.60 | -370 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 142 | 49% (41-57) | -0.05 | -0.77 | -109 |  |
| (0.106, 0.171] | 141 | 49% (41-57) | -0.59 | -1.62 | -229 |  |
| (0.171, 0.76] | 142 | 42% (34-50) | -0.57 | -2.47 | -351 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.748] | 100 | 42% (33-52) | -1.35 | -2.10 | -210 |  |
| (-0.748, 0.658] | 99 | 61% (51-70) | +0.94 | +0.30 | +30 | ▲ |
| (0.658, 14.989] | 100 | 54% (44-63) | -0.29 | -1.02 | -102 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 102 | 51% (41-60) | -0.47 | -1.08 | -110 |  |
| (0.556, 0.892] | 102 | 57% (47-66) | -0.09 | -0.78 | -80 | ▲ |
| (0.892, 3.799] | 102 | 48% (39-58) | -0.34 | -1.17 | -119 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.911] | 102 | 52% (42-61) | -0.63 | -1.25 | -127 |  |
| (0.911, 1.597] | 102 | 52% (42-61) | -0.15 | -0.82 | -83 |  |
| (1.597, 9.058] | 102 | 52% (42-61) | -0.12 | -0.97 | -99 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 102 | 49% (40-59) | -0.48 | -1.07 | -109 |  |
| (0.398, 0.635] | 102 | 59% (49-68) | -0.27 | -0.98 | -100 | ▲ |
| (0.635, 4.001] | 102 | 48% (39-58) | -0.14 | -0.98 | -100 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 188, stop 177, time_stop 46, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 142 | 35% | 35% | 27% |
| (0.106, 0.171] | 141 | 43% | 49% | 4% |
| (0.171, 0.76] | 142 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
