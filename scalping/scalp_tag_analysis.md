# Scalp signal analysis (fixed exits)

_425 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 425 | 41% (36-46) | +0.19 | -1.02 | -436 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 343 | -534 | -1.56 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 417 | -387 | -0.93 | +48 |
| skip when SPY is down on the day | 202 | -212 | -1.05 | 223 | -224 | -1.00 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 238 | -202 | -0.85 | +233 |
| skip when SPY fell over the last 15 min | 136 | -139 | -1.02 | 289 | -297 | -1.03 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 104 | -107 | -1.03 | 321 | -329 | -1.02 | +107 |
| skip stock not beating SPY over 15 min | 67 | -115 | -1.71 | 358 | -321 | -0.90 | +115 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 341 | -161 | -0.47 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 340 | -236 | -0.69 | +199 |
| skip when the stop is inside normal noise (range > stop) | 75 | -41 | -0.54 | 350 | -395 | -1.13 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 77 | -14 | -0.18 | 348 | -421 | -1.21 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -391 | -2.37 | 260 | -44 | -0.17 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | +0.46 | -0.98 | -50 |  |
| 60-240 | 187 | 40% (33-47) | +0.02 | -1.00 | -187 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 68 | 44% (33-56) | +0.65 | -1.15 | -78 |  |
| 0 to 0.2 | 92 | 40% (31-50) | +0.38 | -0.77 | -71 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 238 | 41% (35-47) | +0.31 | -0.85 | -202 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 142 | 40% (32-48) | -0.02 | -0.95 | -135 |  |
| (0.12, 0.368] | 141 | 42% (34-50) | +0.26 | -0.96 | -135 |  |
| (0.368, 5.591] | 142 | 41% (33-49) | +0.34 | -1.16 | -165 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 139 | 47% (39-56) | +0.85 | -0.20 | -28 |  |
| (0.145, 0.462] | 139 | 37% (30-46) | -0.03 | -1.39 | -193 |  |
| (0.462, 4.846] | 139 | 40% (33-49) | +0.07 | -1.20 | -167 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.465] | 142 | 42% (34-50) | +0.27 | -1.00 | -142 |  |
| (-0.465, 0.391] | 141 | 41% (33-49) | +0.17 | -0.86 | -122 |  |
| (0.391, 9.926] | 142 | 39% (32-48) | +0.14 | -1.21 | -172 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0581] | 142 | 39% (32-48) | -0.32 | -1.42 | -201 |  |
| (0.0581, 0.134] | 141 | 45% (37-53) | +0.54 | -0.62 | -87 |  |
| (0.134, 0.924] | 142 | 39% (31-47) | +0.36 | -1.04 | -147 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 142 | 44% (36-53) | +0.47 | -0.44 | -62 |  |
| (0.223, 0.352] | 141 | 39% (31-47) | -0.11 | -1.53 | -216 |  |
| (0.352, 2.663] | 142 | 39% (32-48) | +0.21 | -1.11 | -158 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 142 | 40% (32-48) | +0.21 | -1.01 | -143 |  |
| (2.378, 3.338] | 141 | 48% (40-56) | +1.00 | -0.25 | -35 |  |
| (3.338, 19.488] | 142 | 35% (27-43) | -0.63 | -1.81 | -257 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 142 | 46% (38-54) | +0.26 | -0.46 | -65 |  |
| (0.106, 0.171] | 141 | 39% (31-47) | +0.06 | -0.98 | -138 |  |
| (0.171, 0.76] | 142 | 38% (30-46) | +0.26 | -1.64 | -233 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.748] | 100 | 29% (21-39) | -1.38 | -2.13 | -213 | ▼ |
| (-0.748, 0.658] | 99 | 55% (45-64) | +1.76 | +1.13 | +112 | ▲ |
| (0.658, 14.989] | 100 | 44% (35-54) | +0.67 | -0.06 | -6 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 102 | 44% (35-54) | -0.02 | -0.64 | -65 |  |
| (0.556, 0.892] | 102 | 45% (36-55) | +0.73 | +0.04 | +4 |  |
| (0.892, 3.799] | 102 | 37% (28-47) | +0.13 | -0.70 | -71 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.911] | 102 | 44% (35-54) | +0.29 | -0.33 | -33 |  |
| (0.911, 1.597] | 102 | 44% (35-54) | +0.58 | -0.09 | -9 |  |
| (1.597, 9.058] | 102 | 38% (29-48) | -0.03 | -0.88 | -89 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 102 | 39% (30-49) | -0.17 | -0.75 | -77 |  |
| (0.398, 0.635] | 102 | 48% (39-58) | +0.83 | +0.11 | +11 |  |
| (0.635, 4.001] | 102 | 39% (30-49) | +0.19 | -0.65 | -66 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 210, target 114, time_stop 79, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 142 | 39% | 18% | 39% |
| (0.106, 0.171] | 141 | 52% | 28% | 13% |
| (0.171, 0.76] | 142 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
