# Scalp signal analysis (fixed exits)

_368 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 368 | 39% (34-44) | -0.10 | -1.39 | -510 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 71 | +8 | +0.12 | 297 | -518 | -1.75 | -8 |
| skip first 30 min | 5 | -27 | -5.42 | 363 | -483 | -1.33 | +27 |
| skip when SPY is down on the day | 167 | -231 | -1.38 | 201 | -279 | -1.39 | +231 |
| skip when SPY is below its VWAP | 150 | -223 | -1.48 | 218 | -288 | -1.32 | +223 |
| skip when SPY fell over the last 15 min | 119 | -123 | -1.03 | 249 | -387 | -1.55 | +123 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 91 | -208 | -2.29 | 277 | -302 | -1.09 | +208 |
| skip stock not beating SPY over 15 min | 58 | -100 | -1.73 | 310 | -410 | -1.32 | +100 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -251 | -3.30 | 292 | -259 | -0.89 | +251 |
| skip volume spikes above 5x average | 77 | -179 | -2.32 | 291 | -331 | -1.14 | +179 |
| skip when the stop is inside normal noise (range > stop) | 56 | -56 | -1.00 | 312 | -454 | -1.46 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 62 | -50 | -0.80 | 306 | -460 | -1.50 | +50 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -388 | -2.57 | 217 | -122 | -0.56 | +388 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 159 | 37% (30-45) | -0.36 | -1.43 | -228 |  |
| 240-375 | 96 | 30% (22-40) | -1.41 | -2.95 | -283 |  |
| 375-390 | 71 | 49% (38-61) | +1.38 | +0.12 | +8 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 108 | 36% (28-46) | -0.34 | -1.29 | -139 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 150 | 40% (33-48) | -0.07 | -1.48 | -223 |  |
| above VWAP | 218 | 38% (32-45) | -0.11 | -1.32 | -288 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.121] | 123 | 37% (29-46) | -0.32 | -1.30 | -160 |  |
| (0.121, 0.369] | 122 | 42% (33-51) | +0.24 | -1.08 | -131 |  |
| (0.369, 5.591] | 123 | 37% (29-46) | -0.19 | -1.78 | -219 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 121 | 48% (39-57) | +1.04 | -0.01 | -1 | ▲ |
| (0.135, 0.448] | 121 | 37% (29-46) | -0.22 | -1.75 | -212 |  |
| (0.448, 4.846] | 121 | 33% (25-42) | -0.90 | -2.24 | -271 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.574] | 123 | 42% (34-51) | +0.19 | -1.13 | -139 |  |
| (-0.574, 0.283] | 122 | 37% (29-46) | -0.07 | -1.18 | -144 |  |
| (0.283, 9.926] | 123 | 37% (29-46) | -0.41 | -1.85 | -227 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 124 | 38% (30-47) | -0.53 | -1.67 | -207 |  |
| (0.0561, 0.128] | 121 | 42% (34-51) | +0.24 | -0.97 | -117 |  |
| (0.128, 0.924] | 123 | 37% (29-45) | +0.00 | -1.51 | -186 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.22] | 123 | 41% (33-50) | +0.15 | -0.80 | -98 |  |
| (0.22, 0.35] | 122 | 39% (31-48) | -0.07 | -1.54 | -187 |  |
| (0.35, 2.663] | 123 | 36% (28-45) | -0.37 | -1.83 | -225 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.405] | 123 | 36% (28-45) | -0.32 | -1.66 | -204 |  |
| (2.405, 3.475] | 122 | 47% (38-56) | +0.87 | -0.40 | -49 |  |
| (3.475, 19.488] | 123 | 34% (26-43) | -0.82 | -2.09 | -257 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 123 | 41% (33-50) | -0.06 | -0.77 | -95 |  |
| (0.104, 0.167] | 122 | 38% (30-47) | -0.25 | -1.37 | -168 |  |
| (0.167, 0.76] | 123 | 37% (29-46) | +0.02 | -2.01 | -248 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 81 | 28% (20-39) | -1.40 | -2.18 | -177 |  |
| (-0.912, 0.669] | 80 | 48% (37-58) | +0.85 | +0.27 | +21 |  |
| (0.669, 14.989] | 81 | 43% (33-54) | +0.40 | -0.33 | -26 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 83 | 40% (30-51) | -0.32 | -0.92 | -76 |  |
| (0.544, 0.859] | 83 | 42% (32-53) | +0.08 | -0.64 | -53 |  |
| (0.859, 3.799] | 83 | 36% (27-47) | -0.13 | -0.93 | -77 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 83 | 41% (31-52) | +0.04 | -0.58 | -48 |  |
| (0.923, 1.692] | 83 | 39% (29-49) | -0.28 | -0.95 | -79 |  |
| (1.692, 9.058] | 83 | 39% (29-49) | -0.13 | -0.96 | -80 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 83 | 36% (27-47) | -0.55 | -1.11 | -93 |  |
| (0.408, 0.625] | 83 | 47% (37-58) | +0.67 | -0.06 | -5 |  |
| (0.625, 4.001] | 83 | 35% (26-46) | -0.49 | -1.31 | -109 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 187, target 92, time_stop 69, eod 20

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 123 | 41% | 17% | 37% |
| (0.104, 0.167] | 122 | 55% | 25% | 12% |
| (0.167, 0.76] | 123 | 57% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
