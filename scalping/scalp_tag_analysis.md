# Scalp signal analysis (fixed exits)

_390 tagged trades, 50 trading days (2026-10-01 to 2026-12-10). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 390 | 40% (36-45) | +0.13 | -1.13 | -440 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 81 | +89 | +1.10 | 309 | -528 | -1.71 | -89 |
| skip first 30 min | 5 | -27 | -5.42 | 385 | -413 | -1.07 | +27 |
| skip when SPY is down on the day | 180 | -228 | -1.27 | 210 | -211 | -1.01 | +228 |
| skip when SPY is below its VWAP | 162 | -230 | -1.42 | 228 | -210 | -0.92 | +230 |
| skip when SPY fell over the last 15 min | 123 | -133 | -1.08 | 267 | -307 | -1.15 | +133 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 96 | -124 | -1.29 | 294 | -316 | -1.07 | +124 |
| skip stock not beating SPY over 15 min | 61 | -103 | -1.70 | 329 | -336 | -1.02 | +103 |
| skip afternoon entries (2:00-3:45 PM) | 80 | -272 | -3.39 | 310 | -168 | -0.54 | +272 |
| skip volume spikes above 5x average | 80 | -182 | -2.28 | 310 | -257 | -0.83 | +182 |
| skip when the stop is inside normal noise (range > stop) | 66 | -27 | -0.41 | 324 | -412 | -1.27 | +27 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 68 | -17 | -0.24 | 322 | -423 | -1.31 | +17 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -384 | -2.43 | 232 | -56 | -0.24 | +384 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 44 | 45% (32-60) | +1.07 | -0.44 | -20 |  |
| 60-240 | 165 | 38% (31-46) | -0.18 | -1.25 | -206 |  |
| 240-375 | 100 | 29% (21-39) | -1.51 | -3.03 | -303 | ▼ |
| 375-390 | 81 | 56% (45-66) | +2.29 | +1.10 | +89 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 116 | 37% (29-46) | -0.24 | -1.18 | -137 |  |
| -0.2 to 0 | 64 | 42% (31-54) | +0.42 | -1.44 | -92 |  |
| 0 to 0.2 | 89 | 42% (32-52) | +0.59 | -0.57 | -51 |  |
| > 0.2 | 121 | 41% (33-50) | +0.01 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 162 | 40% (33-48) | -0.06 | -1.42 | -230 |  |
| above VWAP | 228 | 40% (34-47) | +0.27 | -0.92 | -210 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 130 | 39% (31-48) | -0.07 | -1.02 | -133 |  |
| (0.122, 0.372] | 130 | 41% (33-49) | +0.11 | -1.20 | -156 |  |
| (0.372, 5.591] | 130 | 41% (33-49) | +0.35 | -1.16 | -151 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 129 | 48% (40-57) | +1.00 | -0.07 | -9 |  |
| (0.143, 0.463] | 128 | 36% (28-45) | -0.24 | -1.67 | -214 |  |
| (0.463, 4.846] | 128 | 38% (30-47) | -0.18 | -1.48 | -189 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.53] | 130 | 42% (34-51) | +0.27 | -1.01 | -131 |  |
| (-0.53, 0.364] | 130 | 37% (29-45) | -0.13 | -1.23 | -160 |  |
| (0.364, 9.926] | 130 | 42% (33-50) | +0.26 | -1.14 | -148 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.057] | 131 | 39% (31-47) | -0.37 | -1.51 | -197 |  |
| (0.057, 0.129] | 129 | 43% (34-51) | +0.30 | -0.86 | -111 |  |
| (0.129, 0.924] | 130 | 39% (31-48) | +0.47 | -1.01 | -131 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 130 | 43% (35-52) | +0.37 | -0.56 | -73 |  |
| (0.219, 0.351] | 130 | 38% (31-47) | -0.13 | -1.62 | -210 |  |
| (0.351, 2.663] | 130 | 39% (31-48) | +0.15 | -1.20 | -156 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 130 | 38% (31-47) | +0.06 | -1.19 | -155 |  |
| (2.381, 3.334] | 130 | 47% (39-55) | +0.98 | -0.32 | -42 |  |
| (3.334, 19.488] | 130 | 35% (28-44) | -0.64 | -1.87 | -243 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 130 | 44% (36-52) | +0.24 | -0.48 | -62 |  |
| (0.106, 0.169] | 130 | 38% (31-47) | -0.17 | -1.26 | -163 |  |
| (0.169, 0.76] | 130 | 38% (31-47) | +0.32 | -1.65 | -214 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 88 | 30% (21-40) | -1.20 | -1.96 | -172 | ▼ |
| (-0.912, 0.644] | 88 | 51% (41-61) | +1.44 | +0.83 | +73 | ▲ |
| (0.644, 14.989] | 88 | 44% (34-55) | +0.60 | -0.13 | -12 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 91 | 42% (32-52) | -0.03 | -0.64 | -59 |  |
| (0.551, 0.889] | 91 | 44% (34-54) | +0.38 | -0.33 | -30 |  |
| (0.889, 3.799] | 89 | 38% (29-49) | +0.28 | -0.53 | -47 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.925] | 91 | 44% (34-54) | +0.35 | -0.26 | -23 |  |
| (0.925, 1.669] | 90 | 41% (32-51) | +0.24 | -0.44 | -39 |  |
| (1.669, 9.058] | 90 | 39% (29-49) | +0.03 | -0.81 | -73 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 91 | 37% (28-48) | -0.33 | -0.90 | -82 |  |
| (0.408, 0.644] | 90 | 47% (37-57) | +0.68 | -0.06 | -5 |  |
| (0.644, 4.001] | 90 | 40% (30-50) | +0.27 | -0.54 | -49 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 194, target 103, time_stop 71, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 130 | 39% | 18% | 37% |
| (0.106, 0.169] | 130 | 54% | 25% | 13% |
| (0.169, 0.76] | 130 | 56% | 35% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
