# Scalp signal analysis (trail exits)

_426 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 426 | 46% (42-51) | -0.40 | -1.61 | -687 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 344 | -801 | -2.33 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 418 | -643 | -1.54 | +44 |
| skip when SPY is down on the day | 202 | -392 | -1.94 | 224 | -294 | -1.31 | +392 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 239 | -304 | -1.27 | +383 |
| skip when SPY fell over the last 15 min | 137 | -241 | -1.76 | 289 | -446 | -1.54 | +241 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 105 | -136 | -1.29 | 321 | -551 | -1.72 | +136 |
| skip stock not beating SPY over 15 min | 67 | -149 | -2.22 | 359 | -538 | -1.50 | +149 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 342 | -420 | -1.23 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 341 | -412 | -1.21 | +275 |
| skip when the stop is inside normal noise (range > stop) | 75 | -46 | -0.62 | 351 | -640 | -1.82 | +46 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 77 | -36 | -0.46 | 349 | -651 | -1.87 | +36 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -489 | -2.96 | 261 | -198 | -0.76 | +489 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | -1.30 | -2.74 | -140 |  |
| 60-240 | 187 | 44% (37-51) | -0.94 | -1.96 | -367 |  |
| 240-375 | 106 | 43% (34-53) | -1.30 | -2.78 | -294 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 68 | 46% (34-57) | -0.82 | -2.61 | -177 |  |
| 0 to 0.2 | 92 | 43% (34-54) | -0.40 | -1.55 | -143 |  |
| > 0.2 | 132 | 49% (41-58) | +0.11 | -1.15 | -152 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 239 | 48% (42-54) | -0.11 | -1.27 | -304 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 142 | 46% (38-55) | -0.31 | -1.24 | -176 |  |
| (0.12, 0.369] | 142 | 52% (44-60) | -0.14 | -1.35 | -192 |  |
| (0.369, 5.591] | 142 | 41% (33-49) | -0.74 | -2.24 | -319 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 140 | 52% (44-60) | +0.17 | -0.87 | -122 |  |
| (0.146, 0.463] | 139 | 42% (35-51) | -0.95 | -2.31 | -322 |  |
| (0.463, 4.846] | 139 | 47% (39-55) | -0.17 | -1.43 | -199 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 142 | 47% (39-55) | -0.54 | -1.81 | -256 |  |
| (-0.468, 0.388] | 142 | 49% (41-57) | -0.02 | -1.05 | -148 |  |
| (0.388, 9.926] | 142 | 43% (35-51) | -0.63 | -1.99 | -282 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0582] | 142 | 44% (36-52) | -1.04 | -2.14 | -303 |  |
| (0.0582, 0.134] | 142 | 50% (42-58) | +0.30 | -0.85 | -121 |  |
| (0.134, 0.924] | 142 | 46% (38-54) | -0.45 | -1.85 | -262 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 142 | 46% (38-55) | -0.10 | -1.01 | -144 |  |
| (0.224, 0.352] | 142 | 49% (41-57) | -0.45 | -1.86 | -264 |  |
| (0.352, 2.663] | 142 | 44% (36-52) | -0.64 | -1.96 | -279 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 143 | 49% (41-57) | +0.13 | -1.09 | -156 |  |
| (2.377, 3.336] | 141 | 53% (45-61) | +0.10 | -1.14 | -161 |  |
| (3.336, 19.488] | 142 | 37% (30-46) | -1.42 | -2.60 | -370 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 142 | 49% (41-57) | -0.05 | -0.77 | -109 |  |
| (0.106, 0.171] | 142 | 49% (41-57) | -0.54 | -1.57 | -223 |  |
| (0.171, 0.76] | 142 | 42% (34-50) | -0.60 | -2.50 | -355 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.734] | 100 | 42% (33-52) | -1.35 | -2.10 | -210 |  |
| (-0.734, 0.664] | 100 | 61% (51-70) | +0.95 | +0.32 | +32 | ▲ |
| (0.664, 14.989] | 100 | 54% (44-63) | -0.30 | -1.03 | -103 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 103 | 51% (42-61) | -0.42 | -1.04 | -107 |  |
| (0.556, 0.889] | 102 | 57% (47-66) | -0.11 | -0.80 | -82 | ▲ |
| (0.889, 3.799] | 102 | 48% (39-58) | -0.34 | -1.17 | -119 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.918] | 103 | 52% (43-62) | -0.59 | -1.21 | -125 |  |
| (0.918, 1.605] | 102 | 51% (41-60) | -0.23 | -0.91 | -92 |  |
| (1.605, 9.058] | 102 | 53% (43-62) | -0.05 | -0.89 | -91 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 103 | 50% (40-59) | -0.47 | -1.05 | -108 |  |
| (0.398, 0.644] | 102 | 58% (48-67) | -0.33 | -1.06 | -108 | ▲ |
| (0.644, 4.001] | 102 | 49% (40-59) | -0.07 | -0.90 | -92 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 189, stop 177, time_stop 46, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 142 | 35% | 35% | 27% |
| (0.106, 0.171] | 142 | 43% | 49% | 4% |
| (0.171, 0.76] | 142 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
