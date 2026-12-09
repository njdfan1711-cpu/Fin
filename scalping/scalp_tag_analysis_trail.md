# Scalp signal analysis (trail exits)

_379 tagged trades, 49 trading days (2026-10-01 to 2026-12-09). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 379 | 45% (40-50) | -0.65 | -1.92 | -728 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +22 | +0.31 | 307 | -751 | -2.45 | -22 |
| skip first 30 min | 5 | -22 | -4.48 | 374 | -706 | -1.89 | +22 |
| skip when SPY is down on the day | 176 | -373 | -2.12 | 203 | -355 | -1.75 | +373 |
| skip when SPY is below its VWAP | 159 | -356 | -2.24 | 220 | -373 | -1.69 | +356 |
| skip when SPY fell over the last 15 min | 122 | -217 | -1.78 | 257 | -511 | -1.99 | +217 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 94 | -241 | -2.57 | 285 | -487 | -1.71 | +241 |
| skip stock not beating SPY over 15 min | 60 | -137 | -2.29 | 319 | -591 | -1.85 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 80 | -267 | -3.34 | 299 | -461 | -1.54 | +267 |
| skip volume spikes above 5x average | 79 | -254 | -3.22 | 300 | -474 | -1.58 | +254 |
| skip when the stop is inside normal noise (range > stop) | 59 | -92 | -1.56 | 320 | -637 | -1.99 | +92 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 65 | -91 | -1.40 | 314 | -638 | -2.03 | +91 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 156 | -473 | -3.03 | 223 | -256 | -1.15 | +473 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 165 | 42% (35-50) | -1.09 | -2.15 | -355 |  |
| 240-375 | 100 | 41% (32-51) | -1.48 | -2.99 | -299 |  |
| 375-390 | 72 | 54% (43-65) | +1.56 | +0.31 | +22 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 44% (35-53) | -0.78 | -1.72 | -196 |  |
| -0.2 to 0 | 62 | 45% (33-57) | -0.96 | -2.85 | -177 |  |
| 0 to 0.2 | 82 | 40% (30-51) | -1.20 | -2.40 | -196 |  |
| > 0.2 | 121 | 48% (39-57) | +0.02 | -1.31 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 159 | 42% (35-50) | -0.87 | -2.24 | -356 |  |
| above VWAP | 220 | 46% (40-53) | -0.49 | -1.69 | -373 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 127 | 43% (35-52) | -0.46 | -1.41 | -180 |  |
| (0.12, 0.368] | 126 | 52% (44-61) | -0.19 | -1.49 | -188 |  |
| (0.368, 5.591] | 126 | 38% (30-47) | -1.29 | -2.86 | -361 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.137] | 125 | 53% (44-61) | +0.42 | -0.61 | -76 |  |
| (0.137, 0.446] | 124 | 42% (34-51) | -1.07 | -2.57 | -319 |  |
| (0.446, 4.846] | 125 | 40% (32-49) | -1.17 | -2.49 | -311 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 127 | 48% (40-57) | -0.43 | -1.74 | -220 |  |
| (-0.572, 0.319] | 126 | 44% (35-52) | -0.43 | -1.53 | -193 |  |
| (0.319, 9.926] | 126 | 42% (34-51) | -1.08 | -2.50 | -316 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 127 | 43% (34-51) | -1.16 | -2.30 | -292 |  |
| (0.0561, 0.128] | 126 | 48% (39-56) | -0.07 | -1.26 | -159 |  |
| (0.128, 0.924] | 126 | 44% (35-52) | -0.71 | -2.20 | -278 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 127 | 45% (37-54) | -0.19 | -1.13 | -143 |  |
| (0.218, 0.349] | 126 | 48% (39-56) | -0.54 | -1.99 | -251 |  |
| (0.349, 2.663] | 126 | 41% (33-50) | -1.21 | -2.65 | -334 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.404] | 127 | 46% (37-54) | -0.51 | -1.84 | -233 |  |
| (2.404, 3.421] | 126 | 52% (43-60) | +0.05 | -1.20 | -152 |  |
| (3.421, 19.488] | 126 | 37% (29-45) | -1.47 | -2.73 | -343 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 127 | 46% (37-54) | -0.23 | -0.95 | -120 |  |
| (0.105, 0.167] | 126 | 48% (39-56) | -0.77 | -1.87 | -236 |  |
| (0.167, 0.76] | 126 | 40% (32-49) | -0.94 | -2.95 | -372 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 85 | 42% (32-53) | -1.34 | -2.11 | -179 |  |
| (-0.913, 0.658] | 84 | 55% (44-65) | +0.12 | -0.48 | -40 |  |
| (0.658, 14.989] | 84 | 55% (44-65) | -0.50 | -1.23 | -104 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 87 | 47% (37-58) | -0.76 | -1.36 | -118 |  |
| (0.546, 0.861] | 86 | 56% (45-66) | -0.37 | -1.09 | -93 | ▲ |
| (0.861, 3.799] | 87 | 48% (38-59) | -0.78 | -1.58 | -138 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.942] | 87 | 51% (40-61) | -0.90 | -1.51 | -131 |  |
| (0.942, 1.699] | 86 | 48% (37-58) | -0.90 | -1.58 | -136 |  |
| (1.699, 9.058] | 87 | 53% (42-63) | -0.11 | -0.95 | -83 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 87 | 46% (36-56) | -0.81 | -1.39 | -121 |  |
| (0.4, 0.622] | 86 | 59% (49-69) | -0.27 | -0.99 | -86 | ▲ |
| (0.622, 4.001] | 87 | 46% (36-56) | -0.83 | -1.65 | -143 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 11% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 163, stop 161, time_stop 42, eod 13

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 127 | 35% | 33% | 28% |
| (0.105, 0.167] | 126 | 44% | 48% | 4% |
| (0.167, 0.76] | 126 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
