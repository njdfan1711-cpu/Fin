# Scalp signal analysis (fixed exits)

_347 tagged trades, 44 trading days (2026-10-01 to 2026-12-02). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 347 | 39% (34-44) | -0.08 | -1.41 | -490 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | -6 | -0.10 | 284 | -484 | -1.71 | +6 |
| skip first 30 min | 5 | -27 | -5.42 | 342 | -463 | -1.35 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 190 | -303 | -1.59 | +188 |
| skip when SPY is below its VWAP | 143 | -204 | -1.42 | 204 | -287 | -1.41 | +204 |
| skip when SPY fell over the last 15 min | 112 | -115 | -1.03 | 235 | -375 | -1.60 | +115 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 86 | -190 | -2.21 | 261 | -300 | -1.15 | +190 |
| skip stock not beating SPY over 15 min | 55 | -107 | -1.95 | 292 | -383 | -1.31 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -238 | -3.22 | 273 | -252 | -0.92 | +238 |
| skip volume spikes above 5x average | 74 | -170 | -2.30 | 273 | -320 | -1.17 | +170 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 295 | -435 | -1.47 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 57 | -59 | -1.04 | 290 | -431 | -1.49 | +59 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -383 | -2.63 | 201 | -107 | -0.53 | +383 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 149 | 38% (30-46) | -0.32 | -1.43 | -212 |  |
| 240-375 | 93 | 31% (23-41) | -1.27 | -2.84 | -264 |  |
| 375-390 | 63 | 48% (36-60) | +1.25 | -0.10 | -6 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 78 | 33% (24-44) | -0.48 | -1.71 | -133 |  |
| > 0.2 | 112 | 41% (32-50) | -0.13 | -1.51 | -169 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (33-49) | +0.03 | -1.42 | -204 |  |
| above VWAP | 204 | 38% (31-45) | -0.16 | -1.41 | -287 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 116 | 36% (28-45) | -0.47 | -1.46 | -169 |  |
| (0.115, 0.369] | 115 | 43% (35-53) | +0.38 | -0.97 | -112 |  |
| (0.369, 5.591] | 116 | 37% (29-46) | -0.16 | -1.80 | -209 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.125] | 114 | 46% (37-55) | +0.65 | -0.41 | -47 |  |
| (0.125, 0.445] | 114 | 39% (31-49) | +0.18 | -1.41 | -161 |  |
| (0.445, 4.846] | 114 | 33% (25-42) | -0.88 | -2.24 | -255 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.533] | 116 | 42% (34-51) | +0.21 | -1.15 | -134 |  |
| (-0.533, 0.332] | 115 | 37% (28-46) | -0.12 | -1.25 | -144 |  |
| (0.332, 9.926] | 116 | 38% (30-47) | -0.34 | -1.83 | -212 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 117 | 38% (29-47) | -0.57 | -1.75 | -205 |  |
| (0.0561, 0.128] | 114 | 44% (35-53) | +0.47 | -0.77 | -88 |  |
| (0.128, 0.924] | 116 | 35% (27-44) | -0.14 | -1.70 | -197 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 116 | 42% (34-51) | +0.22 | -0.75 | -87 |  |
| (0.223, 0.351] | 115 | 39% (31-48) | -0.08 | -1.67 | -192 |  |
| (0.351, 2.663] | 116 | 35% (27-44) | -0.40 | -1.82 | -211 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.392] | 116 | 36% (28-45) | -0.23 | -1.52 | -177 |  |
| (2.392, 3.574] | 115 | 46% (37-55) | +0.74 | -0.64 | -73 |  |
| (3.574, 19.488] | 116 | 34% (26-44) | -0.76 | -2.07 | -240 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 116 | 43% (34-52) | +0.08 | -0.66 | -76 |  |
| (0.105, 0.167] | 115 | 37% (28-46) | -0.33 | -1.47 | -168 |  |
| (0.167, 0.76] | 116 | 37% (29-46) | -0.00 | -2.12 | -246 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 75 | 31% (21-42) | -1.17 | -1.95 | -146 |  |
| (-0.793, 0.695] | 72 | 47% (36-59) | +0.79 | +0.22 | +16 |  |
| (0.695, 14.989] | 74 | 42% (31-53) | +0.31 | -0.43 | -32 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.55] | 76 | 41% (30-52) | -0.25 | -0.85 | -65 |  |
| (0.55, 0.871] | 76 | 42% (32-53) | +0.11 | -0.62 | -47 |  |
| (0.871, 3.799] | 76 | 36% (26-47) | -0.18 | -0.98 | -75 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.889] | 76 | 38% (28-49) | -0.36 | -0.96 | -73 |  |
| (0.889, 1.617] | 76 | 45% (34-56) | +0.49 | -0.20 | -15 |  |
| (1.617, 9.058] | 76 | 36% (26-47) | -0.46 | -1.30 | -99 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 76 | 37% (27-48) | -0.38 | -0.96 | -73 |  |
| (0.408, 0.624] | 76 | 47% (37-58) | +0.62 | -0.11 | -8 |  |
| (0.624, 4.001] | 76 | 34% (25-45) | -0.57 | -1.39 | -106 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 179, target 87, time_stop 65, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 116 | 41% | 17% | 37% |
| (0.105, 0.167] | 115 | 56% | 25% | 12% |
| (0.167, 0.76] | 116 | 59% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
