# Scalp signal analysis (trail exits)

_390 tagged trades, 50 trading days (2026-10-01 to 2026-12-10). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 390 | 46% (41-51) | -0.41 | -1.67 | -651 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 81 | +104 | +1.29 | 309 | -755 | -2.44 | -104 |
| skip first 30 min | 5 | -22 | -4.48 | 385 | -629 | -1.63 | +22 |
| skip when SPY is down on the day | 180 | -370 | -2.05 | 210 | -281 | -1.34 | +370 |
| skip when SPY is below its VWAP | 162 | -358 | -2.21 | 228 | -293 | -1.29 | +358 |
| skip when SPY fell over the last 15 min | 124 | -221 | -1.79 | 266 | -430 | -1.62 | +221 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 96 | -131 | -1.36 | 294 | -520 | -1.77 | +131 |
| skip stock not beating SPY over 15 min | 61 | -135 | -2.22 | 329 | -516 | -1.57 | +135 |
| skip afternoon entries (2:00-3:45 PM) | 80 | -267 | -3.34 | 310 | -384 | -1.24 | +267 |
| skip volume spikes above 5x average | 80 | -253 | -3.16 | 310 | -398 | -1.29 | +253 |
| skip when the stop is inside normal noise (range > stop) | 66 | -21 | -0.32 | 324 | -630 | -1.94 | +21 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 68 | -7 | -0.10 | 322 | -644 | -2.00 | +7 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -464 | -2.94 | 232 | -187 | -0.81 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 44 | 45% (32-60) | -0.78 | -2.30 | -101 |  |
| 60-240 | 165 | 42% (35-50) | -1.09 | -2.15 | -355 |  |
| 240-375 | 100 | 41% (32-51) | -1.48 | -2.99 | -299 |  |
| 375-390 | 81 | 59% (48-69) | +2.48 | +1.29 | +104 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 116 | 45% (36-54) | -0.72 | -1.66 | -192 |  |
| -0.2 to 0 | 64 | 45% (34-57) | -0.92 | -2.77 | -177 |  |
| 0 to 0.2 | 89 | 45% (35-55) | -0.22 | -1.38 | -123 |  |
| > 0.2 | 121 | 48% (39-57) | +0.02 | -1.31 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 162 | 43% (35-50) | -0.85 | -2.21 | -358 |  |
| above VWAP | 228 | 48% (42-55) | -0.10 | -1.29 | -293 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 130 | 45% (36-53) | -0.36 | -1.31 | -170 |  |
| (0.122, 0.372] | 130 | 52% (43-60) | -0.28 | -1.59 | -207 |  |
| (0.372, 5.591] | 130 | 42% (33-50) | -0.59 | -2.11 | -274 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 129 | 53% (44-61) | +0.35 | -0.72 | -93 |  |
| (0.143, 0.463] | 128 | 41% (33-49) | -1.18 | -2.61 | -335 |  |
| (0.463, 4.846] | 128 | 45% (37-54) | -0.28 | -1.57 | -201 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.53] | 130 | 48% (40-57) | -0.40 | -1.68 | -218 |  |
| (-0.53, 0.364] | 130 | 45% (36-53) | -0.37 | -1.47 | -191 |  |
| (0.364, 9.926] | 130 | 45% (36-53) | -0.46 | -1.86 | -242 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.057] | 131 | 44% (35-52) | -1.08 | -2.21 | -290 |  |
| (0.057, 0.129] | 129 | 48% (40-57) | +0.11 | -1.06 | -136 |  |
| (0.129, 0.924] | 130 | 46% (38-55) | -0.25 | -1.73 | -225 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 130 | 45% (37-54) | -0.15 | -1.09 | -142 |  |
| (0.219, 0.351] | 130 | 48% (39-56) | -0.59 | -2.08 | -270 |  |
| (0.351, 2.663] | 130 | 45% (36-53) | -0.48 | -1.84 | -239 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 130 | 48% (40-57) | +0.11 | -1.14 | -149 |  |
| (2.381, 3.334] | 130 | 52% (43-60) | +0.05 | -1.25 | -162 |  |
| (3.334, 19.488] | 130 | 38% (30-46) | -1.39 | -2.62 | -340 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 130 | 47% (39-55) | -0.13 | -0.85 | -110 |  |
| (0.106, 0.169] | 130 | 48% (39-56) | -0.78 | -1.86 | -242 |  |
| (0.169, 0.76] | 130 | 43% (35-52) | -0.32 | -2.30 | -299 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 88 | 43% (33-54) | -1.26 | -2.01 | -177 |  |
| (-0.912, 0.644] | 88 | 58% (48-68) | +0.76 | +0.15 | +13 | ▲ |
| (0.644, 14.989] | 88 | 56% (45-66) | -0.20 | -0.93 | -82 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 91 | 48% (38-58) | -0.65 | -1.27 | -115 |  |
| (0.551, 0.889] | 91 | 57% (47-67) | -0.19 | -0.90 | -82 | ▲ |
| (0.889, 3.799] | 89 | 51% (40-61) | -0.04 | -0.84 | -75 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.925] | 91 | 53% (43-63) | -0.62 | -1.23 | -112 |  |
| (0.925, 1.669] | 90 | 49% (39-59) | -0.47 | -1.14 | -103 |  |
| (1.669, 9.058] | 90 | 54% (44-64) | +0.20 | -0.64 | -58 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 91 | 46% (36-56) | -0.80 | -1.37 | -125 |  |
| (0.408, 0.644] | 90 | 59% (49-68) | -0.32 | -1.06 | -96 | ▲ |
| (0.644, 4.001] | 90 | 51% (41-61) | +0.24 | -0.58 | -52 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 172, stop 162, time_stop 42, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 130 | 35% | 35% | 27% |
| (0.106, 0.169] | 130 | 45% | 47% | 4% |
| (0.169, 0.76] | 130 | 45% | 51% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
