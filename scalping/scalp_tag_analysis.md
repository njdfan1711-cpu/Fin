# Scalp signal analysis (fixed exits)

_345 tagged trades, 43 trading days (2026-10-01 to 2026-12-01). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 345 | 39% (34-44) | -0.05 | -1.38 | -477 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | -6 | -0.10 | 282 | -471 | -1.67 | +6 |
| skip first 30 min | 5 | -27 | -5.42 | 340 | -450 | -1.32 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 188 | -290 | -1.54 | +188 |
| skip when SPY is below its VWAP | 143 | -204 | -1.42 | 202 | -274 | -1.35 | +204 |
| skip when SPY fell over the last 15 min | 112 | -115 | -1.03 | 233 | -362 | -1.56 | +115 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 85 | -184 | -2.16 | 260 | -294 | -1.13 | +184 |
| skip stock not beating SPY over 15 min | 54 | -101 | -1.87 | 291 | -377 | -1.29 | +101 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -238 | -3.22 | 271 | -239 | -0.88 | +238 |
| skip volume spikes above 5x average | 74 | -170 | -2.30 | 271 | -307 | -1.13 | +170 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 293 | -422 | -1.44 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 57 | -43 | -0.76 | 288 | -434 | -1.51 | +43 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -383 | -2.63 | 199 | -94 | -0.47 | +383 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 147 | 38% (31-46) | -0.25 | -1.36 | -199 |  |
| 240-375 | 93 | 31% (23-41) | -1.27 | -2.84 | -264 |  |
| 375-390 | 63 | 48% (36-60) | +1.25 | -0.10 | -6 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 76 | 34% (25-45) | -0.33 | -1.58 | -120 |  |
| > 0.2 | 112 | 41% (32-50) | -0.13 | -1.51 | -169 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (33-49) | +0.03 | -1.42 | -204 |  |
| above VWAP | 202 | 38% (32-45) | -0.10 | -1.35 | -274 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 115 | 37% (28-46) | -0.43 | -1.42 | -163 |  |
| (0.116, 0.369] | 115 | 43% (35-53) | +0.38 | -0.97 | -112 |  |
| (0.369, 5.591] | 115 | 37% (29-47) | -0.11 | -1.76 | -203 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 114 | 46% (37-55) | +0.65 | -0.41 | -47 |  |
| (0.124, 0.444] | 113 | 40% (31-49) | +0.23 | -1.37 | -154 |  |
| (0.444, 4.846] | 113 | 34% (26-43) | -0.83 | -2.20 | -249 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.543] | 115 | 42% (33-51) | +0.14 | -1.23 | -142 |  |
| (-0.543, 0.339] | 115 | 38% (30-47) | +0.07 | -1.06 | -122 |  |
| (0.339, 9.926] | 115 | 37% (29-47) | -0.36 | -1.86 | -213 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 115 | 38% (30-47) | -0.48 | -1.68 | -193 |  |
| (0.0561, 0.127] | 116 | 43% (34-52) | +0.36 | -0.87 | -100 |  |
| (0.127, 0.924] | 114 | 36% (28-45) | -0.03 | -1.62 | -184 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 115 | 42% (33-51) | +0.13 | -0.85 | -97 |  |
| (0.223, 0.351] | 115 | 40% (32-49) | +0.07 | -1.52 | -175 |  |
| (0.351, 2.663] | 115 | 36% (27-45) | -0.35 | -1.78 | -205 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 115 | 37% (28-46) | -0.18 | -1.48 | -170 |  |
| (2.395, 3.61] | 115 | 46% (37-55) | +0.74 | -0.64 | -73 |  |
| (3.61, 19.488] | 115 | 35% (27-44) | -0.71 | -2.03 | -234 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 115 | 43% (35-53) | +0.13 | -0.60 | -69 |  |
| (0.105, 0.167] | 115 | 37% (29-47) | -0.19 | -1.33 | -153 |  |
| (0.167, 0.76] | 115 | 37% (28-46) | -0.09 | -2.22 | -255 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.817] | 73 | 32% (22-43) | -1.03 | -1.82 | -133 |  |
| (-0.817, 0.681] | 73 | 47% (36-58) | +0.70 | +0.12 | +9 |  |
| (0.681, 14.989] | 73 | 42% (32-54) | +0.40 | -0.34 | -25 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 76 | 41% (30-52) | -0.25 | -0.85 | -65 |  |
| (0.552, 0.884] | 75 | 44% (33-55) | +0.31 | -0.42 | -31 |  |
| (0.884, 3.799] | 75 | 35% (25-46) | -0.23 | -1.04 | -78 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.896] | 76 | 41% (30-52) | -0.04 | -0.65 | -50 |  |
| (0.896, 1.624] | 75 | 43% (32-54) | +0.26 | -0.42 | -31 |  |
| (1.624, 9.058] | 75 | 36% (26-47) | -0.39 | -1.23 | -93 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 76 | 37% (27-48) | -0.38 | -0.96 | -73 |  |
| (0.408, 0.624] | 75 | 48% (37-59) | +0.71 | -0.02 | -2 |  |
| (0.624, 4.001] | 75 | 35% (25-46) | -0.49 | -1.32 | -99 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 177, target 87, time_stop 65, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 115 | 40% | 17% | 37% |
| (0.105, 0.167] | 115 | 55% | 26% | 12% |
| (0.167, 0.76] | 115 | 59% | 32% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
