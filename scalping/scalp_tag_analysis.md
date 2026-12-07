# Scalp signal analysis (fixed exits)

_370 tagged trades, 47 trading days (2026-10-01 to 2026-12-07). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 370 | 39% (34-44) | -0.08 | -1.37 | -507 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 71 | +8 | +0.12 | 299 | -515 | -1.72 | -8 |
| skip first 30 min | 5 | -27 | -5.42 | 365 | -479 | -1.31 | +27 |
| skip when SPY is down on the day | 169 | -227 | -1.34 | 201 | -279 | -1.39 | +227 |
| skip when SPY is below its VWAP | 152 | -219 | -1.44 | 218 | -288 | -1.32 | +219 |
| skip when SPY fell over the last 15 min | 119 | -123 | -1.03 | 251 | -384 | -1.53 | +123 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 91 | -208 | -2.29 | 279 | -298 | -1.07 | +208 |
| skip stock not beating SPY over 15 min | 59 | -106 | -1.81 | 311 | -400 | -1.29 | +106 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -251 | -3.30 | 294 | -255 | -0.87 | +251 |
| skip volume spikes above 5x average | 78 | -169 | -2.17 | 292 | -337 | -1.16 | +169 |
| skip when the stop is inside normal noise (range > stop) | 56 | -56 | -1.00 | 314 | -451 | -1.43 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 63 | -57 | -0.90 | 307 | -450 | -1.46 | +57 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -388 | -2.57 | 219 | -119 | -0.54 | +388 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 161 | 37% (30-45) | -0.32 | -1.39 | -224 |  |
| 240-375 | 96 | 30% (22-40) | -1.41 | -2.95 | -283 |  |
| 375-390 | 71 | 49% (38-61) | +1.38 | +0.12 | +8 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 110 | 36% (28-46) | -0.30 | -1.23 | -136 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 152 | 40% (33-48) | -0.04 | -1.44 | -219 |  |
| above VWAP | 218 | 38% (32-45) | -0.11 | -1.32 | -288 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 124 | 38% (30-47) | -0.24 | -1.20 | -149 |  |
| (0.117, 0.368] | 123 | 41% (33-50) | +0.19 | -1.13 | -138 |  |
| (0.368, 5.591] | 123 | 37% (29-46) | -0.19 | -1.78 | -219 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.128] | 122 | 48% (39-56) | +0.98 | -0.06 | -7 |  |
| (0.128, 0.446] | 121 | 38% (30-47) | -0.09 | -1.61 | -195 |  |
| (0.446, 4.846] | 122 | 33% (25-42) | -0.95 | -2.28 | -278 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 124 | 42% (34-51) | +0.14 | -1.17 | -145 |  |
| (-0.572, 0.285] | 124 | 36% (28-45) | -0.12 | -1.23 | -152 |  |
| (0.285, 9.926] | 122 | 39% (30-47) | -0.27 | -1.72 | -210 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 125 | 38% (30-46) | -0.57 | -1.71 | -214 |  |
| (0.0561, 0.127] | 122 | 43% (34-51) | +0.33 | -0.88 | -107 |  |
| (0.127, 0.924] | 123 | 37% (29-45) | +0.00 | -1.51 | -186 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 124 | 41% (33-50) | +0.11 | -0.84 | -104 |  |
| (0.219, 0.349] | 123 | 40% (32-49) | +0.01 | -1.44 | -178 |  |
| (0.349, 2.663] | 123 | 36% (28-45) | -0.37 | -1.83 | -225 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.408] | 124 | 36% (28-45) | -0.30 | -1.63 | -202 |  |
| (2.408, 3.502] | 123 | 46% (38-55) | +0.87 | -0.40 | -50 |  |
| (3.502, 19.488] | 123 | 34% (26-43) | -0.81 | -2.07 | -255 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 124 | 41% (33-50) | -0.11 | -0.83 | -103 |  |
| (0.105, 0.167] | 123 | 38% (30-47) | -0.16 | -1.27 | -156 |  |
| (0.167, 0.76] | 123 | 37% (29-46) | +0.02 | -2.01 | -247 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.92] | 82 | 29% (21-40) | -1.26 | -2.04 | -167 |  |
| (-0.92, 0.658] | 81 | 47% (36-58) | +0.77 | +0.19 | +15 |  |
| (0.658, 14.989] | 81 | 43% (33-54) | +0.40 | -0.33 | -26 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 84 | 39% (30-50) | -0.38 | -0.98 | -83 |  |
| (0.546, 0.861] | 83 | 42% (32-53) | +0.08 | -0.64 | -53 |  |
| (0.861, 3.799] | 84 | 37% (27-48) | -0.01 | -0.80 | -67 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.921] | 84 | 40% (31-51) | -0.03 | -0.65 | -54 |  |
| (0.921, 1.68] | 83 | 40% (30-51) | -0.09 | -0.75 | -62 |  |
| (1.68, 9.058] | 84 | 38% (28-49) | -0.20 | -1.03 | -86 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 84 | 37% (27-48) | -0.41 | -0.98 | -82 |  |
| (0.406, 0.624] | 83 | 47% (37-58) | +0.67 | -0.07 | -6 |  |
| (0.624, 4.001] | 84 | 35% (25-45) | -0.55 | -1.37 | -115 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 188, target 93, time_stop 69, eod 20

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 124 | 41% | 17% | 37% |
| (0.105, 0.167] | 123 | 54% | 26% | 12% |
| (0.167, 0.76] | 123 | 57% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
