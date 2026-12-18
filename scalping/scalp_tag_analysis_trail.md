# Scalp signal analysis (trail exits)

_432 tagged trades, 56 trading days (2026-10-01 to 2026-12-18). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 432 | 46% (42-51) | -0.42 | -1.62 | -700 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 84 | +109 | +1.30 | 348 | -810 | -2.33 | -109 |
| skip first 30 min | 9 | -50 | -5.58 | 423 | -650 | -1.54 | +50 |
| skip when SPY is down on the day | 202 | -392 | -1.94 | 230 | -308 | -1.34 | +392 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 245 | -317 | -1.30 | +383 |
| skip when SPY fell over the last 15 min | 137 | -241 | -1.76 | 295 | -460 | -1.56 | +241 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 106 | -141 | -1.33 | 326 | -560 | -1.72 | +141 |
| skip stock not beating SPY over 15 min | 71 | -151 | -2.12 | 361 | -550 | -1.52 | +151 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -272 | -3.20 | 347 | -428 | -1.23 | +272 |
| skip volume spikes above 5x average | 86 | -265 | -3.08 | 346 | -436 | -1.26 | +265 |
| skip when the stop is inside normal noise (range > stop) | 75 | -46 | -0.62 | 357 | -654 | -1.83 | +46 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 78 | -35 | -0.45 | 354 | -666 | -1.88 | +35 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -489 | -2.96 | 267 | -212 | -0.79 | +489 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 189 | 44% (37-51) | -0.91 | -1.92 | -363 |  |
| 240-375 | 107 | 43% (34-52) | -1.34 | -2.81 | -300 |  |
| 375-390 | 84 | 60% (49-69) | +2.47 | +1.30 | +109 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 68 | 46% (34-57) | -0.82 | -2.61 | -177 |  |
| 0 to 0.2 | 92 | 43% (34-54) | -0.40 | -1.55 | -143 |  |
| > 0.2 | 138 | 49% (40-57) | +0.03 | -1.20 | -166 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 245 | 48% (42-54) | -0.15 | -1.30 | -317 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 144 | 46% (38-54) | -0.34 | -1.26 | -181 |  |
| (0.116, 0.367] | 144 | 52% (44-60) | -0.15 | -1.36 | -195 |  |
| (0.367, 5.591] | 144 | 41% (33-49) | -0.76 | -2.25 | -324 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 141 | 52% (44-61) | +0.24 | -0.80 | -112 |  |
| (0.142, 0.463] | 141 | 43% (35-51) | -0.96 | -2.32 | -327 |  |
| (0.463, 4.846] | 141 | 46% (38-54) | -0.25 | -1.50 | -211 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.452] | 144 | 48% (40-56) | -0.51 | -1.76 | -254 |  |
| (-0.452, 0.4] | 144 | 49% (41-57) | +0.06 | -0.96 | -139 |  |
| (0.4, 9.926] | 144 | 42% (34-50) | -0.80 | -2.14 | -308 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0582] | 144 | 44% (36-52) | -0.99 | -2.08 | -300 |  |
| (0.0582, 0.135] | 144 | 49% (41-57) | +0.22 | -0.92 | -133 |  |
| (0.135, 0.924] | 144 | 46% (38-54) | -0.47 | -1.86 | -268 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 144 | 47% (39-55) | -0.07 | -0.97 | -140 |  |
| (0.224, 0.351] | 144 | 49% (41-57) | -0.54 | -1.93 | -279 |  |
| (0.351, 2.663] | 144 | 44% (36-52) | -0.64 | -1.95 | -281 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 145 | 48% (40-56) | +0.05 | -1.16 | -168 |  |
| (2.377, 3.366] | 143 | 54% (46-62) | +0.14 | -1.10 | -157 |  |
| (3.366, 19.488] | 144 | 37% (29-45) | -1.43 | -2.61 | -375 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 145 | 48% (40-56) | -0.05 | -0.77 | -111 |  |
| (0.106, 0.17] | 143 | 49% (41-57) | -0.61 | -1.64 | -234 |  |
| (0.17, 0.76] | 144 | 42% (34-50) | -0.59 | -2.47 | -356 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.663] | 102 | 42% (33-52) | -1.31 | -2.05 | -210 |  |
| (-0.663, 0.681] | 102 | 61% (51-70) | +0.92 | +0.29 | +30 | ▲ |
| (0.681, 14.989] | 102 | 53% (43-62) | -0.40 | -1.13 | -115 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.555] | 105 | 50% (41-60) | -0.46 | -1.07 | -112 |  |
| (0.555, 0.888] | 104 | 57% (47-66) | -0.15 | -0.84 | -87 | ▲ |
| (0.888, 3.799] | 104 | 48% (39-58) | -0.34 | -1.17 | -122 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.891] | 105 | 51% (42-61) | -0.67 | -1.28 | -134 |  |
| (0.891, 1.58] | 104 | 51% (41-60) | -0.24 | -0.91 | -94 |  |
| (1.58, 9.058] | 104 | 53% (43-62) | -0.05 | -0.90 | -93 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 105 | 49% (39-58) | -0.48 | -1.06 | -111 |  |
| (0.397, 0.628] | 104 | 58% (48-67) | -0.39 | -1.10 | -115 | ▲ |
| (0.628, 4.001] | 104 | 49% (40-59) | -0.09 | -0.92 | -96 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 190, stop 181, time_stop 47, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 145 | 35% | 34% | 28% |
| (0.106, 0.17] | 143 | 43% | 49% | 3% |
| (0.17, 0.76] | 144 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
