# Scalp signal analysis (trail exits)

_340 tagged trades, 42 trading days (2026-10-01 to 2026-11-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 340 | 44% (39-49) | -0.65 | -1.99 | -675 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 62 | +24 | +0.39 | 278 | -699 | -2.52 | -24 |
| skip first 30 min | 5 | -22 | -4.48 | 335 | -653 | -1.95 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 183 | -345 | -1.89 | +330 |
| skip when SPY is below its VWAP | 143 | -339 | -2.37 | 197 | -336 | -1.71 | +339 |
| skip when SPY fell over the last 15 min | 113 | -211 | -1.87 | 227 | -464 | -2.05 | +211 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 84 | -217 | -2.59 | 256 | -458 | -1.79 | +217 |
| skip stock not beating SPY over 15 min | 54 | -131 | -2.42 | 286 | -545 | -1.90 | +131 |
| skip afternoon entries (2:00-3:45 PM) | 70 | -251 | -3.58 | 270 | -424 | -1.57 | +251 |
| skip volume spikes above 5x average | 73 | -256 | -3.50 | 267 | -420 | -1.57 | +256 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 288 | -590 | -2.05 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 55 | -91 | -1.65 | 285 | -585 | -2.05 | +91 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 142 | -437 | -3.08 | 198 | -238 | -1.20 | +437 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 147 | 42% (34-50) | -1.10 | -2.21 | -325 |  |
| 240-375 | 89 | 40% (31-51) | -1.52 | -3.12 | -278 |  |
| 375-390 | 62 | 53% (41-65) | +1.74 | +0.39 | +24 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 76 | 37% (27-48) | -1.47 | -2.72 | -207 |  |
| > 0.2 | 107 | 48% (38-57) | +0.10 | -1.29 | -138 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (34-49) | -0.92 | -2.37 | -339 |  |
| above VWAP | 197 | 46% (39-53) | -0.45 | -1.71 | -336 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 114 | 41% (33-50) | -0.57 | -1.56 | -178 |  |
| (0.114, 0.37] | 113 | 53% (44-62) | -0.13 | -1.53 | -173 |  |
| (0.37, 5.591] | 113 | 38% (30-47) | -1.24 | -2.87 | -324 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.128] | 112 | 51% (42-60) | +0.30 | -0.77 | -87 |  |
| (0.128, 0.444] | 111 | 42% (34-52) | -0.97 | -2.56 | -285 |  |
| (0.444, 4.846] | 112 | 40% (32-49) | -1.13 | -2.51 | -282 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 114 | 46% (38-56) | -0.60 | -1.98 | -226 |  |
| (-0.572, 0.319] | 113 | 46% (37-55) | -0.10 | -1.22 | -138 |  |
| (0.319, 9.926] | 113 | 40% (31-49) | -1.25 | -2.76 | -311 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0558] | 114 | 42% (33-51) | -1.10 | -2.30 | -262 |  |
| (0.0558, 0.126] | 113 | 49% (40-58) | +0.07 | -1.17 | -132 |  |
| (0.126, 0.924] | 113 | 42% (33-51) | -0.91 | -2.49 | -281 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 114 | 45% (36-54) | -0.13 | -1.10 | -126 |  |
| (0.223, 0.351] | 113 | 48% (39-57) | -0.55 | -2.15 | -243 |  |
| (0.351, 2.663] | 113 | 40% (31-49) | -1.27 | -2.71 | -307 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.389] | 114 | 44% (35-53) | -0.56 | -1.88 | -214 |  |
| (2.389, 3.611] | 113 | 54% (45-63) | +0.80 | -0.57 | -64 | ▲ |
| (3.611, 19.488] | 113 | 35% (26-44) | -2.18 | -3.51 | -397 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 114 | 46% (38-56) | -0.09 | -0.82 | -94 |  |
| (0.105, 0.167] | 113 | 46% (37-55) | -0.85 | -1.98 | -223 |  |
| (0.167, 0.76] | 113 | 40% (31-49) | -1.02 | -3.17 | -358 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.876] | 72 | 46% (35-57) | -1.15 | -1.94 | -140 |  |
| (-0.876, 0.658] | 71 | 52% (41-63) | -0.15 | -0.71 | -50 |  |
| (0.658, 14.989] | 71 | 55% (43-66) | -0.40 | -1.13 | -80 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.549] | 74 | 49% (38-60) | -0.65 | -1.26 | -93 |  |
| (0.549, 0.887] | 73 | 56% (45-67) | -0.36 | -1.07 | -78 | ▲ |
| (0.887, 3.799] | 74 | 47% (36-59) | -0.90 | -1.69 | -125 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.9] | 74 | 50% (39-61) | -1.06 | -1.66 | -123 |  |
| (0.9, 1.661] | 73 | 49% (38-61) | -0.63 | -1.31 | -95 |  |
| (1.661, 9.058] | 74 | 53% (41-64) | -0.21 | -1.05 | -78 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 74 | 46% (35-57) | -0.75 | -1.32 | -98 |  |
| (0.406, 0.624] | 73 | 62% (50-72) | -0.11 | -0.83 | -61 | ▲ |
| (0.624, 4.001] | 74 | 45% (34-56) | -1.04 | -1.86 | -138 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 147, stop 146, time_stop 37, eod 10

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 114 | 35% | 33% | 27% |
| (0.105, 0.167] | 113 | 45% | 48% | 4% |
| (0.167, 0.76] | 113 | 49% | 49% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
