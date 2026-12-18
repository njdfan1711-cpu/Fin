# Scalp signal analysis (fixed exits)

_430 tagged trades, 55 trading days (2026-10-01 to 2026-12-17). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 430 | 41% (37-46) | +0.22 | -0.99 | -426 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 83 | +101 | +1.22 | 347 | -527 | -1.52 | -101 |
| skip first 30 min | 8 | -48 | -6.05 | 422 | -377 | -0.89 | +48 |
| skip when SPY is down on the day | 202 | -212 | -1.05 | 228 | -214 | -0.94 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 243 | -192 | -0.79 | +233 |
| skip when SPY fell over the last 15 min | 136 | -139 | -1.02 | 294 | -287 | -0.98 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 106 | -102 | -0.96 | 324 | -324 | -1.00 | +102 |
| skip stock not beating SPY over 15 min | 69 | -103 | -1.49 | 361 | -323 | -0.90 | +103 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -280 | -3.30 | 345 | -145 | -0.42 | +280 |
| skip volume spikes above 5x average | 86 | -189 | -2.20 | 344 | -236 | -0.69 | +189 |
| skip when the stop is inside normal noise (range > stop) | 75 | -41 | -0.54 | 355 | -385 | -1.09 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 78 | -4 | -0.06 | 352 | -421 | -1.20 | +4 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -391 | -2.37 | 265 | -34 | -0.13 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | +0.46 | -0.98 | -50 |  |
| 60-240 | 189 | 40% (33-47) | +0.04 | -0.97 | -184 |  |
| 240-375 | 107 | 31% (23-40) | -1.27 | -2.74 | -293 | ▼ |
| 375-390 | 83 | 57% (46-67) | +2.40 | +1.22 | +101 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 68 | 44% (33-56) | +0.65 | -1.15 | -78 |  |
| 0 to 0.2 | 92 | 40% (31-50) | +0.38 | -0.77 | -71 |  |
| > 0.2 | 136 | 43% (35-51) | +0.18 | -1.05 | -143 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 243 | 41% (35-47) | +0.36 | -0.79 | -192 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 144 | 41% (33-49) | +0.07 | -0.85 | -123 |  |
| (0.12, 0.368] | 143 | 42% (34-50) | +0.23 | -0.98 | -140 |  |
| (0.368, 5.591] | 143 | 41% (33-49) | +0.36 | -1.13 | -162 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 141 | 48% (40-56) | +0.93 | -0.11 | -15 |  |
| (0.144, 0.464] | 140 | 37% (30-45) | -0.07 | -1.43 | -201 |  |
| (0.464, 4.846] | 141 | 40% (33-49) | +0.11 | -1.15 | -161 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.461] | 144 | 42% (35-51) | +0.32 | -0.94 | -135 |  |
| (-0.461, 0.398] | 143 | 42% (34-50) | +0.28 | -0.74 | -106 |  |
| (0.398, 9.926] | 143 | 39% (32-47) | +0.06 | -1.29 | -184 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 145 | 39% (32-47) | -0.27 | -1.35 | -196 |  |
| (0.0584, 0.134] | 142 | 45% (37-53) | +0.56 | -0.60 | -85 |  |
| (0.134, 0.924] | 143 | 39% (32-47) | +0.38 | -1.02 | -145 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 144 | 45% (37-53) | +0.60 | -0.30 | -43 |  |
| (0.225, 0.352] | 143 | 39% (32-47) | -0.13 | -1.53 | -219 |  |
| (0.352, 2.663] | 143 | 39% (32-47) | +0.18 | -1.14 | -164 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 144 | 40% (33-48) | +0.25 | -0.97 | -139 |  |
| (2.377, 3.339] | 143 | 49% (41-57) | +1.07 | -0.16 | -23 |  |
| (3.339, 19.488] | 143 | 34% (27-42) | -0.66 | -1.84 | -263 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 144 | 46% (38-54) | +0.29 | -0.42 | -61 |  |
| (0.106, 0.171] | 143 | 39% (32-47) | +0.03 | -0.99 | -142 |  |
| (0.171, 0.76] | 143 | 38% (31-47) | +0.33 | -1.56 | -223 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.695] | 102 | 29% (21-39) | -1.32 | -2.06 | -210 | ▼ |
| (-0.695, 0.675] | 101 | 55% (46-65) | +1.82 | +1.19 | +120 | ▲ |
| (0.675, 14.989] | 101 | 44% (34-53) | +0.66 | -0.07 | -7 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.555] | 104 | 44% (35-54) | +0.03 | -0.59 | -61 |  |
| (0.555, 0.889] | 103 | 47% (37-56) | +0.91 | +0.23 | +23 |  |
| (0.889, 3.799] | 104 | 37% (28-46) | +0.02 | -0.81 | -84 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.893] | 104 | 44% (35-54) | +0.26 | -0.35 | -37 |  |
| (0.893, 1.589] | 103 | 44% (35-53) | +0.59 | -0.08 | -8 |  |
| (1.589, 9.058] | 104 | 39% (31-49) | +0.10 | -0.74 | -77 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 104 | 39% (31-49) | -0.13 | -0.70 | -73 |  |
| (0.397, 0.63] | 103 | 48% (38-57) | +0.70 | -0.01 | -1 |  |
| (0.63, 4.001] | 104 | 40% (31-50) | +0.38 | -0.46 | -47 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.20%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 212, target 116, time_stop 79, eod 23

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 144 | 39% | 18% | 38% |
| (0.106, 0.171] | 143 | 52% | 27% | 13% |
| (0.171, 0.76] | 143 | 57% | 36% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
