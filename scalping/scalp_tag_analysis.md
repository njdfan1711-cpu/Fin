# Scalp signal analysis (fixed exits)

_344 tagged trades, 42 trading days (2026-10-01 to 2026-11-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 344 | 39% (34-44) | -0.03 | -1.37 | -471 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | -6 | -0.10 | 281 | -465 | -1.65 | +6 |
| skip first 30 min | 5 | -27 | -5.42 | 339 | -444 | -1.31 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 187 | -283 | -1.51 | +188 |
| skip when SPY is below its VWAP | 143 | -204 | -1.42 | 201 | -267 | -1.33 | +204 |
| skip when SPY fell over the last 15 min | 112 | -115 | -1.03 | 232 | -356 | -1.53 | +115 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 85 | -184 | -2.16 | 259 | -288 | -1.11 | +184 |
| skip stock not beating SPY over 15 min | 54 | -101 | -1.87 | 290 | -370 | -1.28 | +101 |
| skip afternoon entries (2:00-3:45 PM) | 73 | -232 | -3.17 | 271 | -239 | -0.88 | +232 |
| skip volume spikes above 5x average | 74 | -170 | -2.30 | 270 | -301 | -1.12 | +170 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 292 | -415 | -1.42 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 56 | -53 | -0.94 | 288 | -418 | -1.45 | +53 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -383 | -2.63 | 198 | -88 | -0.44 | +383 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 147 | 38% (31-46) | -0.25 | -1.36 | -199 |  |
| 240-375 | 92 | 32% (23-42) | -1.22 | -2.81 | -258 |  |
| 375-390 | 63 | 48% (36-60) | +1.25 | -0.10 | -6 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 76 | 34% (25-45) | -0.33 | -1.58 | -120 |  |
| > 0.2 | 111 | 41% (33-51) | -0.08 | -1.47 | -163 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (33-49) | +0.03 | -1.42 | -204 |  |
| above VWAP | 201 | 38% (32-45) | -0.07 | -1.33 | -267 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 115 | 37% (28-46) | -0.43 | -1.42 | -163 |  |
| (0.115, 0.369] | 114 | 44% (35-53) | +0.44 | -0.93 | -106 |  |
| (0.369, 5.591] | 115 | 37% (29-47) | -0.11 | -1.76 | -203 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.125] | 113 | 46% (37-55) | +0.71 | -0.36 | -41 |  |
| (0.125, 0.445] | 113 | 40% (31-49) | +0.23 | -1.37 | -154 |  |
| (0.445, 4.846] | 113 | 34% (26-43) | -0.83 | -2.20 | -249 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.549] | 115 | 42% (33-51) | +0.14 | -1.23 | -142 |  |
| (-0.549, 0.332] | 114 | 38% (29-47) | +0.06 | -1.08 | -123 |  |
| (0.332, 9.926] | 115 | 38% (30-47) | -0.29 | -1.79 | -206 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 115 | 38% (30-47) | -0.48 | -1.68 | -193 |  |
| (0.056, 0.127] | 114 | 44% (35-53) | +0.45 | -0.80 | -91 |  |
| (0.127, 0.924] | 115 | 36% (27-45) | -0.06 | -1.63 | -188 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 115 | 42% (33-51) | +0.13 | -0.85 | -97 |  |
| (0.223, 0.351] | 114 | 40% (32-50) | +0.12 | -1.48 | -168 |  |
| (0.351, 2.663] | 115 | 36% (27-45) | -0.35 | -1.79 | -206 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.392] | 115 | 37% (28-46) | -0.18 | -1.48 | -170 |  |
| (2.392, 3.611] | 114 | 46% (38-56) | +0.80 | -0.59 | -67 |  |
| (3.611, 19.488] | 115 | 35% (27-44) | -0.71 | -2.03 | -234 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 115 | 44% (36-53) | +0.23 | -0.51 | -59 |  |
| (0.105, 0.167] | 114 | 37% (29-46) | -0.24 | -1.38 | -157 |  |
| (0.167, 0.76] | 115 | 37% (28-46) | -0.09 | -2.22 | -255 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.841] | 73 | 32% (22-43) | -1.03 | -1.82 | -133 |  |
| (-0.841, 0.669] | 72 | 47% (36-59) | +0.79 | +0.21 | +15 |  |
| (0.669, 14.989] | 73 | 42% (32-54) | +0.40 | -0.34 | -25 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.554] | 75 | 41% (31-53) | -0.17 | -0.78 | -58 |  |
| (0.554, 0.885] | 75 | 44% (33-55) | +0.31 | -0.42 | -31 |  |
| (0.885, 3.799] | 75 | 35% (25-46) | -0.23 | -1.04 | -78 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.894] | 75 | 40% (30-51) | -0.17 | -0.78 | -59 |  |
| (0.894, 1.631] | 75 | 44% (33-55) | +0.48 | -0.21 | -16 |  |
| (1.631, 9.058] | 75 | 36% (26-47) | -0.39 | -1.23 | -93 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.407] | 75 | 37% (27-49) | -0.30 | -0.88 | -66 |  |
| (0.407, 0.624] | 75 | 48% (37-59) | +0.71 | -0.03 | -2 |  |
| (0.624, 4.001] | 75 | 35% (25-46) | -0.49 | -1.32 | -99 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 176, target 87, time_stop 65, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 115 | 39% | 17% | 38% |
| (0.105, 0.167] | 114 | 55% | 26% | 11% |
| (0.167, 0.76] | 115 | 59% | 32% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
