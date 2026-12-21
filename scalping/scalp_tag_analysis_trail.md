# Scalp signal analysis (trail exits)

_433 tagged trades, 56 trading days (2026-10-01 to 2026-12-18). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 433 | 46% (42-51) | -0.39 | -1.59 | -689 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 85 | +121 | +1.42 | 348 | -810 | -2.33 | -121 |
| skip first 30 min | 9 | -50 | -5.58 | 424 | -638 | -1.51 | +50 |
| skip when SPY is down on the day | 202 | -392 | -1.94 | 231 | -296 | -1.28 | +392 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 246 | -305 | -1.24 | +383 |
| skip when SPY fell over the last 15 min | 138 | -229 | -1.66 | 295 | -460 | -1.56 | +229 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 106 | -141 | -1.33 | 327 | -548 | -1.67 | +141 |
| skip stock not beating SPY over 15 min | 72 | -139 | -1.93 | 361 | -550 | -1.52 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -272 | -3.20 | 348 | -416 | -1.20 | +272 |
| skip volume spikes above 5x average | 86 | -265 | -3.08 | 347 | -424 | -1.22 | +265 |
| skip when the stop is inside normal noise (range > stop) | 75 | -46 | -0.62 | 358 | -642 | -1.79 | +46 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 79 | -32 | -0.41 | 354 | -657 | -1.85 | +32 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -489 | -2.96 | 268 | -200 | -0.74 | +489 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 189 | 44% (37-51) | -0.91 | -1.92 | -363 |  |
| 240-375 | 107 | 43% (34-52) | -1.34 | -2.81 | -300 |  |
| 375-390 | 85 | 60% (49-70) | +2.59 | +1.42 | +121 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 68 | 46% (34-57) | -0.82 | -2.61 | -177 |  |
| 0 to 0.2 | 92 | 43% (34-54) | -0.40 | -1.55 | -143 |  |
| > 0.2 | 139 | 49% (41-57) | +0.12 | -1.11 | -154 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 246 | 48% (42-54) | -0.10 | -1.24 | -305 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 145 | 46% (38-54) | -0.25 | -1.17 | -170 |  |
| (0.115, 0.367] | 144 | 52% (44-60) | -0.15 | -1.36 | -195 |  |
| (0.367, 5.591] | 144 | 41% (33-49) | -0.76 | -2.25 | -324 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 142 | 53% (45-61) | +0.33 | -0.71 | -101 |  |
| (0.142, 0.463] | 141 | 43% (35-51) | -0.96 | -2.32 | -327 |  |
| (0.463, 4.846] | 141 | 46% (38-54) | -0.25 | -1.50 | -211 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.447] | 145 | 48% (40-56) | -0.49 | -1.74 | -253 |  |
| (-0.447, 0.401] | 144 | 49% (41-57) | +0.05 | -0.97 | -139 |  |
| (0.401, 9.926] | 144 | 42% (34-50) | -0.72 | -2.06 | -297 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 145 | 44% (36-52) | -0.90 | -1.98 | -288 |  |
| (0.0579, 0.134] | 144 | 49% (41-57) | +0.22 | -0.92 | -133 |  |
| (0.134, 0.924] | 144 | 46% (38-54) | -0.47 | -1.86 | -268 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 145 | 47% (39-55) | -0.06 | -0.96 | -139 |  |
| (0.225, 0.351] | 144 | 49% (41-57) | -0.46 | -1.86 | -268 |  |
| (0.351, 2.663] | 144 | 44% (36-52) | -0.64 | -1.95 | -281 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 145 | 48% (40-56) | +0.05 | -1.16 | -168 |  |
| (2.377, 3.339] | 144 | 54% (46-62) | +0.22 | -1.01 | -145 |  |
| (3.339, 19.488] | 144 | 37% (29-45) | -1.43 | -2.61 | -375 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 145 | 48% (40-56) | -0.05 | -0.77 | -111 |  |
| (0.106, 0.169] | 144 | 49% (41-57) | -0.52 | -1.54 | -222 |  |
| (0.169, 0.76] | 144 | 42% (34-50) | -0.59 | -2.47 | -356 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 104 | 43% (34-53) | -1.19 | -1.95 | -202 |  |
| (-0.648, 0.675] | 101 | 60% (51-69) | +0.96 | +0.34 | +35 | ▲ |
| (0.675, 14.989] | 102 | 53% (43-62) | -0.40 | -1.13 | -115 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 105 | 50% (41-60) | -0.35 | -0.96 | -101 |  |
| (0.553, 0.887] | 104 | 57% (47-66) | -0.16 | -0.85 | -89 | ▲ |
| (0.887, 3.799] | 105 | 49% (39-58) | -0.32 | -1.14 | -120 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.893] | 105 | 51% (42-61) | -0.67 | -1.28 | -134 |  |
| (0.893, 1.568] | 104 | 52% (42-61) | -0.12 | -0.79 | -82 |  |
| (1.568, 9.058] | 105 | 52% (43-62) | -0.04 | -0.89 | -94 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.396] | 105 | 49% (39-58) | -0.39 | -0.97 | -102 |  |
| (0.396, 0.627] | 104 | 59% (49-68) | -0.31 | -1.02 | -106 | ▲ |
| (0.627, 4.001] | 105 | 49% (39-58) | -0.14 | -0.97 | -102 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 191, stop 181, time_stop 47, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 145 | 35% | 34% | 28% |
| (0.106, 0.169] | 144 | 43% | 49% | 3% |
| (0.169, 0.76] | 144 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
