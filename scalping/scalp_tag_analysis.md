# Scalp signal analysis (fixed exits)

_433 tagged trades, 56 trading days (2026-10-01 to 2026-12-18). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 433 | 41% (37-46) | +0.21 | -0.99 | -430 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 85 | +104 | +1.22 | 348 | -533 | -1.53 | -104 |
| skip first 30 min | 9 | -55 | -6.11 | 424 | -375 | -0.88 | +55 |
| skip when SPY is down on the day | 202 | -212 | -1.05 | 231 | -218 | -0.94 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 246 | -196 | -0.80 | +233 |
| skip when SPY fell over the last 15 min | 137 | -130 | -0.95 | 296 | -300 | -1.01 | +130 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 106 | -102 | -0.96 | 327 | -328 | -1.00 | +102 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 361 | -323 | -0.90 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -280 | -3.30 | 348 | -149 | -0.43 | +280 |
| skip volume spikes above 5x average | 86 | -189 | -2.20 | 347 | -240 | -0.69 | +189 |
| skip when the stop is inside normal noise (range > stop) | 75 | -41 | -0.54 | 358 | -389 | -1.09 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 79 | +5 | +0.07 | 354 | -435 | -1.23 | -5 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -391 | -2.37 | 268 | -38 | -0.14 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 189 | 40% (33-47) | +0.04 | -0.97 | -184 |  |
| 240-375 | 107 | 31% (23-40) | -1.27 | -2.74 | -293 | ▼ |
| 375-390 | 85 | 56% (46-67) | +2.39 | +1.22 | +104 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 68 | 44% (33-56) | +0.65 | -1.15 | -78 |  |
| 0 to 0.2 | 92 | 40% (31-50) | +0.38 | -0.77 | -71 |  |
| > 0.2 | 139 | 42% (35-51) | +0.17 | -1.06 | -147 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 246 | 41% (35-47) | +0.35 | -0.80 | -196 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 145 | 41% (33-49) | +0.07 | -0.85 | -123 |  |
| (0.115, 0.367] | 144 | 42% (34-50) | +0.20 | -1.01 | -146 |  |
| (0.367, 5.591] | 144 | 41% (33-49) | +0.37 | -1.12 | -161 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 142 | 48% (40-56) | +0.93 | -0.10 | -15 |  |
| (0.142, 0.463] | 141 | 38% (30-46) | -0.06 | -1.41 | -199 |  |
| (0.463, 4.846] | 141 | 40% (33-49) | +0.11 | -1.15 | -161 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.447] | 145 | 43% (35-51) | +0.39 | -0.87 | -126 |  |
| (-0.447, 0.401] | 144 | 42% (34-50) | +0.24 | -0.78 | -113 |  |
| (0.401, 9.926] | 144 | 39% (31-47) | +0.01 | -1.33 | -191 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 145 | 40% (32-48) | -0.22 | -1.30 | -189 |  |
| (0.0579, 0.134] | 144 | 44% (37-53) | +0.53 | -0.62 | -89 |  |
| (0.134, 0.924] | 144 | 39% (31-47) | +0.33 | -1.05 | -152 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 145 | 45% (37-53) | +0.56 | -0.34 | -50 |  |
| (0.225, 0.351] | 144 | 39% (31-47) | -0.17 | -1.57 | -226 |  |
| (0.351, 2.663] | 144 | 40% (32-48) | +0.25 | -1.07 | -154 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 145 | 40% (32-48) | +0.20 | -1.00 | -146 |  |
| (2.377, 3.339] | 144 | 49% (41-57) | +1.13 | -0.10 | -14 | ▲ |
| (3.339, 19.488] | 144 | 34% (27-42) | -0.70 | -1.87 | -270 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 145 | 46% (38-54) | +0.25 | -0.46 | -67 |  |
| (0.106, 0.169] | 144 | 40% (32-48) | +0.10 | -0.93 | -133 |  |
| (0.169, 0.76] | 144 | 38% (31-46) | +0.29 | -1.59 | -230 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 104 | 30% (22-39) | -1.25 | -2.01 | -209 | ▼ |
| (-0.648, 0.675] | 101 | 55% (46-65) | +1.82 | +1.20 | +121 | ▲ |
| (0.675, 14.989] | 102 | 43% (34-53) | +0.60 | -0.14 | -14 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 105 | 45% (36-54) | +0.12 | -0.49 | -51 |  |
| (0.553, 0.887] | 104 | 45% (36-55) | +0.69 | +0.00 | +0 |  |
| (0.887, 3.799] | 105 | 37% (29-47) | +0.11 | -0.71 | -75 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.893] | 105 | 44% (35-53) | +0.20 | -0.41 | -43 |  |
| (0.893, 1.568] | 104 | 44% (35-54) | +0.68 | +0.01 | +2 |  |
| (1.568, 9.058] | 105 | 39% (30-49) | +0.05 | -0.80 | -84 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.396] | 105 | 40% (31-50) | -0.06 | -0.64 | -67 |  |
| (0.396, 0.627] | 104 | 47% (38-57) | +0.66 | -0.05 | -6 |  |
| (0.627, 4.001] | 105 | 40% (31-50) | +0.32 | -0.51 | -54 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 214, target 117, time_stop 79, eod 23

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 145 | 39% | 18% | 38% |
| (0.106, 0.169] | 144 | 52% | 28% | 12% |
| (0.169, 0.76] | 144 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
