# Scalp signal analysis (fixed exits)

_432 tagged trades, 56 trading days (2026-10-01 to 2026-12-18). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 432 | 41% (36-46) | +0.19 | -1.02 | -439 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 84 | +95 | +1.13 | 348 | -533 | -1.53 | -95 |
| skip first 30 min | 9 | -55 | -6.11 | 423 | -384 | -0.91 | +55 |
| skip when SPY is down on the day | 202 | -212 | -1.05 | 230 | -227 | -0.99 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 245 | -205 | -0.84 | +233 |
| skip when SPY fell over the last 15 min | 136 | -139 | -1.02 | 296 | -300 | -1.01 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 106 | -102 | -0.96 | 326 | -337 | -1.03 | +102 |
| skip stock not beating SPY over 15 min | 71 | -116 | -1.63 | 361 | -323 | -0.90 | +116 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -280 | -3.30 | 347 | -158 | -0.46 | +280 |
| skip volume spikes above 5x average | 86 | -189 | -2.20 | 346 | -249 | -0.72 | +189 |
| skip when the stop is inside normal noise (range > stop) | 75 | -41 | -0.54 | 357 | -398 | -1.12 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 78 | -4 | -0.06 | 354 | -434 | -1.23 | +4 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -391 | -2.37 | 267 | -47 | -0.18 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 189 | 40% (33-47) | +0.04 | -0.97 | -184 |  |
| 240-375 | 107 | 31% (23-40) | -1.27 | -2.74 | -293 | ▼ |
| 375-390 | 84 | 56% (45-66) | +2.30 | +1.13 | +95 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 68 | 44% (33-56) | +0.65 | -1.15 | -78 |  |
| 0 to 0.2 | 92 | 40% (31-50) | +0.38 | -0.77 | -71 |  |
| > 0.2 | 138 | 42% (34-50) | +0.10 | -1.13 | -156 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 245 | 41% (35-47) | +0.31 | -0.84 | -205 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 144 | 40% (33-48) | +0.01 | -0.92 | -132 |  |
| (0.116, 0.367] | 144 | 42% (34-50) | +0.20 | -1.01 | -146 |  |
| (0.367, 5.591] | 144 | 41% (33-49) | +0.37 | -1.12 | -161 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 141 | 48% (39-56) | +0.87 | -0.17 | -24 |  |
| (0.142, 0.463] | 141 | 38% (30-46) | -0.06 | -1.41 | -199 |  |
| (0.463, 4.846] | 141 | 40% (33-49) | +0.11 | -1.15 | -161 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.452] | 144 | 42% (35-51) | +0.32 | -0.94 | -135 |  |
| (-0.452, 0.4] | 144 | 42% (35-51) | +0.35 | -0.67 | -97 |  |
| (0.4, 9.926] | 144 | 38% (31-46) | -0.10 | -1.44 | -207 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0582] | 144 | 40% (32-48) | -0.29 | -1.37 | -198 |  |
| (0.0582, 0.135] | 144 | 44% (37-53) | +0.53 | -0.62 | -89 |  |
| (0.135, 0.924] | 144 | 39% (31-47) | +0.33 | -1.05 | -152 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 144 | 44% (37-53) | +0.50 | -0.41 | -59 |  |
| (0.224, 0.351] | 144 | 39% (31-47) | -0.17 | -1.57 | -226 |  |
| (0.351, 2.663] | 144 | 40% (32-48) | +0.25 | -1.07 | -154 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 145 | 40% (32-48) | +0.20 | -1.00 | -146 |  |
| (2.377, 3.366] | 143 | 49% (41-57) | +1.07 | -0.16 | -23 |  |
| (3.366, 19.488] | 144 | 34% (27-42) | -0.70 | -1.87 | -270 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 145 | 46% (38-54) | +0.25 | -0.46 | -67 |  |
| (0.106, 0.17] | 143 | 39% (32-47) | +0.03 | -0.99 | -142 |  |
| (0.17, 0.76] | 144 | 38% (31-46) | +0.29 | -1.59 | -230 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.663] | 102 | 29% (21-39) | -1.32 | -2.06 | -210 | ▼ |
| (-0.663, 0.681] | 102 | 55% (45-64) | +1.74 | +1.11 | +114 | ▲ |
| (0.681, 14.989] | 102 | 43% (34-53) | +0.60 | -0.14 | -14 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.555] | 105 | 44% (35-53) | -0.03 | -0.64 | -67 |  |
| (0.555, 0.888] | 104 | 46% (37-56) | +0.84 | +0.16 | +17 |  |
| (0.888, 3.799] | 104 | 37% (28-46) | +0.02 | -0.81 | -84 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.891] | 105 | 44% (35-53) | +0.20 | -0.41 | -43 |  |
| (0.891, 1.58] | 104 | 43% (34-53) | +0.53 | -0.14 | -15 |  |
| (1.58, 9.058] | 104 | 39% (31-49) | +0.10 | -0.74 | -77 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 105 | 39% (30-49) | -0.18 | -0.76 | -80 |  |
| (0.397, 0.628] | 104 | 47% (38-57) | +0.64 | -0.08 | -8 |  |
| (0.628, 4.001] | 104 | 40% (31-50) | +0.38 | -0.46 | -47 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 214, target 116, time_stop 79, eod 23

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 145 | 39% | 18% | 38% |
| (0.106, 0.17] | 143 | 52% | 27% | 13% |
| (0.17, 0.76] | 144 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
