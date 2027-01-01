# Scalp signal analysis (trail exits)

_472 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 472 | 46% (42-51) | -0.35 | -1.52 | -716 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 101 | +137 | +1.36 | 371 | -853 | -2.30 | -137 |
| skip first 30 min | 12 | -69 | -5.76 | 460 | -647 | -1.41 | +69 |
| skip when SPY is down on the day | 227 | -409 | -1.80 | 245 | -307 | -1.25 | +409 |
| skip when SPY is below its VWAP | 196 | -402 | -2.05 | 276 | -314 | -1.14 | +402 |
| skip when SPY fell over the last 15 min | 148 | -244 | -1.65 | 324 | -472 | -1.46 | +244 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 115 | -112 | -0.97 | 357 | -605 | -1.69 | +112 |
| skip stock not beating SPY over 15 min | 75 | -139 | -1.86 | 397 | -577 | -1.45 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 92 | -288 | -3.13 | 380 | -428 | -1.13 | +288 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 383 | -433 | -1.13 | +283 |
| skip when the stop is inside normal noise (range > stop) | 81 | -47 | -0.58 | 391 | -669 | -1.71 | +47 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 88 | -30 | -0.34 | 384 | -687 | -1.79 | +30 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 177 | -464 | -2.62 | 295 | -253 | -0.86 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | -1.53 | -2.85 | -165 |  |
| 60-240 | 197 | 44% (37-51) | -0.89 | -1.89 | -372 |  |
| 240-375 | 116 | 43% (34-52) | -1.30 | -2.73 | -316 |  |
| 375-390 | 101 | 57% (48-67) | +2.45 | +1.36 | +137 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 152 | 45% (38-53) | -0.68 | -1.57 | -239 |  |
| -0.2 to 0 | 75 | 45% (35-57) | -0.58 | -2.27 | -170 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 196 | 44% (37-51) | -0.80 | -2.05 | -402 |  |
| above VWAP | 276 | 48% (42-54) | -0.04 | -1.14 | -314 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 158 | 46% (39-54) | -0.26 | -1.16 | -183 |  |
| (0.12, 0.367] | 157 | 50% (43-58) | -0.16 | -1.34 | -210 |  |
| (0.367, 5.591] | 157 | 42% (35-50) | -0.64 | -2.06 | -324 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 154 | 52% (44-60) | +0.31 | -0.70 | -107 |  |
| (0.143, 0.46] | 153 | 42% (34-50) | -1.05 | -2.34 | -358 |  |
| (0.46, 4.846] | 153 | 48% (40-56) | +0.04 | -1.19 | -182 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.47] | 158 | 47% (40-55) | -0.28 | -1.51 | -238 |  |
| (-0.47, 0.363] | 157 | 48% (40-56) | -0.19 | -1.16 | -182 |  |
| (0.363, 9.926] | 157 | 43% (36-51) | -0.59 | -1.89 | -297 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 159 | 42% (35-50) | -1.10 | -2.14 | -340 |  |
| (0.0561, 0.131] | 156 | 49% (42-57) | +0.28 | -0.82 | -128 |  |
| (0.131, 0.924] | 157 | 47% (39-55) | -0.22 | -1.58 | -248 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 158 | 46% (38-53) | -0.19 | -1.07 | -169 |  |
| (0.221, 0.35] | 157 | 49% (41-57) | -0.41 | -1.70 | -267 |  |
| (0.35, 2.663] | 157 | 44% (36-52) | -0.46 | -1.79 | -280 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.367] | 158 | 46% (39-54) | -0.17 | -1.33 | -210 |  |
| (2.367, 3.276] | 157 | 54% (46-62) | +0.40 | -0.80 | -125 | ▲ |
| (3.276, 19.488] | 157 | 38% (31-46) | -1.30 | -2.43 | -382 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 158 | 48% (40-56) | -0.05 | -0.75 | -119 |  |
| (0.104, 0.166] | 157 | 48% (40-56) | -0.62 | -1.62 | -255 |  |
| (0.166, 0.76] | 157 | 43% (35-50) | -0.39 | -2.18 | -342 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.628] | 116 | 45% (36-54) | -0.87 | -1.65 | -191 |  |
| (-0.628, 0.624] | 115 | 56% (47-64) | +0.63 | +0.04 | +5 | ▲ |
| (0.624, 14.989] | 115 | 53% (44-62) | -0.34 | -1.08 | -124 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.529] | 118 | 48% (39-57) | -0.57 | -1.18 | -139 |  |
| (0.529, 0.852] | 117 | 56% (47-64) | -0.11 | -0.80 | -93 | ▲ |
| (0.852, 3.799] | 118 | 49% (40-58) | -0.06 | -0.89 | -105 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 118 | 49% (40-58) | -0.82 | -1.42 | -168 |  |
| (0.884, 1.568] | 117 | 51% (42-60) | -0.07 | -0.72 | -85 |  |
| (1.568, 9.058] | 118 | 53% (44-61) | +0.15 | -0.72 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 118 | 47% (39-56) | -0.35 | -0.93 | -110 |  |
| (0.383, 0.617] | 117 | 56% (47-65) | -0.38 | -1.09 | -128 | ▲ |
| (0.617, 4.001] | 118 | 49% (40-58) | -0.02 | -0.85 | -100 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 202, stop 195, time_stop 56, eod 19

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 158 | 33% | 32% | 29% |
| (0.104, 0.166] | 157 | 45% | 46% | 5% |
| (0.166, 0.76] | 157 | 46% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
