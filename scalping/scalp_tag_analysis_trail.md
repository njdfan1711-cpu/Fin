# Scalp signal analysis (trail exits)

_358 tagged trades, 45 trading days (2026-10-01 to 2026-12-03). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 358 | 45% (40-50) | -0.63 | -1.94 | -695 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +24 | +0.36 | 291 | -719 | -2.47 | -24 |
| skip first 30 min | 5 | -22 | -4.48 | 353 | -673 | -1.91 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 201 | -365 | -1.82 | +330 |
| skip when SPY is below its VWAP | 144 | -339 | -2.35 | 214 | -357 | -1.67 | +339 |
| skip when SPY fell over the last 15 min | 118 | -204 | -1.73 | 240 | -491 | -2.05 | +204 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 88 | -233 | -2.64 | 270 | -462 | -1.71 | +233 |
| skip stock not beating SPY over 15 min | 57 | -130 | -2.29 | 301 | -565 | -1.88 | +130 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -263 | -3.50 | 283 | -432 | -1.53 | +263 |
| skip volume spikes above 5x average | 76 | -244 | -3.21 | 282 | -451 | -1.60 | +244 |
| skip when the stop is inside normal noise (range > stop) | 54 | -79 | -1.46 | 304 | -616 | -2.03 | +79 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 60 | -78 | -1.30 | 298 | -617 | -2.07 | +78 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 148 | -444 | -3.00 | 210 | -251 | -1.20 | +444 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 155 | 43% (35-50) | -1.06 | -2.15 | -333 |  |
| 240-375 | 94 | 40% (31-51) | -1.52 | -3.08 | -290 |  |
| 375-390 | 67 | 55% (43-67) | +1.67 | +0.36 | +24 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 42% (34-50) | -0.91 | -2.35 | -339 |  |
| above VWAP | 214 | 47% (40-53) | -0.45 | -1.67 | -357 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 120 | 42% (33-51) | -0.58 | -1.56 | -187 |  |
| (0.114, 0.367] | 119 | 53% (44-62) | -0.11 | -1.45 | -172 |  |
| (0.367, 5.591] | 119 | 39% (31-48) | -1.21 | -2.82 | -336 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.123] | 118 | 52% (43-61) | +0.36 | -0.69 | -82 |  |
| (0.123, 0.442] | 117 | 43% (34-52) | -1.00 | -2.55 | -299 |  |
| (0.442, 4.846] | 118 | 41% (32-50) | -1.12 | -2.48 | -292 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 120 | 48% (39-56) | -0.53 | -1.87 | -225 |  |
| (-0.572, 0.291] | 119 | 45% (37-54) | -0.24 | -1.35 | -161 |  |
| (0.291, 9.926] | 119 | 41% (33-50) | -1.13 | -2.60 | -310 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 121 | 43% (35-52) | -1.09 | -2.25 | -272 |  |
| (0.0561, 0.128] | 118 | 49% (40-58) | +0.08 | -1.14 | -134 |  |
| (0.128, 0.924] | 119 | 42% (34-51) | -0.88 | -2.43 | -289 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 120 | 45% (36-54) | -0.17 | -1.13 | -135 |  |
| (0.223, 0.351] | 119 | 48% (39-57) | -0.57 | -2.13 | -253 |  |
| (0.351, 2.663] | 119 | 41% (33-50) | -1.17 | -2.58 | -307 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.39] | 120 | 45% (36-54) | -0.52 | -1.80 | -216 |  |
| (2.39, 3.502] | 119 | 53% (44-62) | +0.67 | -0.68 | -81 |  |
| (3.502, 19.488] | 119 | 36% (28-45) | -2.05 | -3.34 | -398 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 120 | 46% (37-55) | -0.19 | -0.92 | -110 |  |
| (0.105, 0.166] | 119 | 48% (39-57) | -0.69 | -1.77 | -211 |  |
| (0.166, 0.76] | 119 | 40% (32-49) | -1.02 | -3.14 | -374 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 78 | 44% (33-55) | -1.35 | -2.12 | -166 |  |
| (-0.793, 0.696] | 77 | 53% (42-64) | -0.03 | -0.62 | -47 |  |
| (0.696, 14.989] | 77 | 57% (46-68) | -0.26 | -0.99 | -76 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 80 | 48% (37-58) | -0.75 | -1.35 | -108 |  |
| (0.546, 0.856] | 79 | 56% (45-66) | -0.51 | -1.23 | -97 | ▲ |
| (0.856, 3.799] | 80 | 50% (39-61) | -0.58 | -1.38 | -110 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.893] | 80 | 50% (39-61) | -1.03 | -1.65 | -132 |  |
| (0.893, 1.638] | 79 | 48% (37-59) | -0.75 | -1.43 | -113 |  |
| (1.638, 9.058] | 80 | 55% (44-65) | -0.07 | -0.89 | -71 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 80 | 46% (36-57) | -0.77 | -1.34 | -107 |  |
| (0.408, 0.622] | 79 | 61% (50-71) | -0.17 | -0.89 | -70 | ▲ |
| (0.622, 4.001] | 80 | 46% (36-57) | -0.91 | -1.74 | -139 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 155, stop 153, time_stop 39, eod 11

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 120 | 36% | 33% | 27% |
| (0.105, 0.166] | 119 | 44% | 48% | 4% |
| (0.166, 0.76] | 119 | 49% | 49% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
