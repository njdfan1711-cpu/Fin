# Scalp signal analysis (fixed exits)

_443 tagged trades, 58 trading days (2026-10-01 to 2026-12-22). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 443 | 42% (37-46) | +0.29 | -0.91 | -403 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +125 | +1.37 | 352 | -528 | -1.50 | -125 |
| skip first 30 min | 9 | -55 | -6.11 | 434 | -348 | -0.80 | +55 |
| skip when SPY is down on the day | 207 | -198 | -0.96 | 236 | -205 | -0.87 | +198 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 256 | -170 | -0.66 | +233 |
| skip when SPY fell over the last 15 min | 138 | -136 | -0.99 | 305 | -266 | -0.87 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 109 | -76 | -0.70 | 334 | -327 | -0.98 | +76 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 371 | -296 | -0.80 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -287 | -3.34 | 357 | -116 | -0.32 | +287 |
| skip volume spikes above 5x average | 87 | -196 | -2.25 | 356 | -207 | -0.58 | +196 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 366 | -377 | -1.03 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 81 | +20 | +0.25 | 362 | -423 | -1.17 | -20 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 169 | -365 | -2.16 | 274 | -37 | -0.14 | +365 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 191 | 40% (34-47) | +0.09 | -0.91 | -175 |  |
| 240-375 | 109 | 31% (23-40) | -1.27 | -2.72 | -297 | ▼ |
| 375-390 | 91 | 58% (48-68) | +2.52 | +1.37 | +125 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 72 | 44% (34-56) | +0.72 | -1.03 | -74 |  |
| 0 to 0.2 | 97 | 42% (33-52) | +0.53 | -0.59 | -58 |  |
| > 0.2 | 139 | 42% (35-51) | +0.17 | -1.06 | -147 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 256 | 42% (36-48) | +0.47 | -0.66 | -170 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 148 | 41% (33-49) | +0.06 | -0.85 | -126 |  |
| (0.115, 0.367] | 147 | 42% (34-50) | +0.18 | -1.02 | -150 |  |
| (0.367, 5.591] | 148 | 43% (35-51) | +0.62 | -0.85 | -126 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 145 | 48% (40-56) | +0.96 | -0.07 | -9 |  |
| (0.144, 0.464] | 144 | 38% (30-46) | -0.12 | -1.46 | -210 |  |
| (0.464, 4.846] | 145 | 42% (34-50) | +0.36 | -0.88 | -128 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.457] | 148 | 44% (36-52) | +0.56 | -0.69 | -102 |  |
| (-0.457, 0.397] | 147 | 43% (35-51) | +0.33 | -0.67 | -99 |  |
| (0.397, 9.926] | 148 | 39% (31-47) | -0.04 | -1.37 | -202 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0581] | 148 | 40% (32-48) | -0.23 | -1.30 | -192 |  |
| (0.0581, 0.135] | 147 | 45% (37-53) | +0.59 | -0.55 | -80 |  |
| (0.135, 0.924] | 148 | 41% (33-49) | +0.49 | -0.88 | -130 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 148 | 45% (37-53) | +0.60 | -0.30 | -44 |  |
| (0.225, 0.35] | 147 | 40% (33-48) | -0.02 | -1.35 | -198 |  |
| (0.35, 2.663] | 148 | 40% (32-48) | +0.27 | -1.09 | -161 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.382] | 148 | 39% (32-47) | +0.12 | -1.07 | -159 |  |
| (2.382, 3.325] | 147 | 52% (44-60) | +1.42 | +0.19 | +28 | ▲ |
| (3.325, 19.488] | 148 | 34% (27-42) | -0.67 | -1.83 | -271 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 148 | 46% (38-54) | +0.31 | -0.40 | -59 |  |
| (0.105, 0.168] | 147 | 39% (32-48) | +0.07 | -0.95 | -140 |  |
| (0.168, 0.76] | 148 | 40% (32-48) | +0.47 | -1.38 | -204 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 107 | 32% (24-41) | -0.95 | -1.71 | -183 | ▼ |
| (-0.648, 0.669] | 104 | 57% (47-66) | +1.89 | +1.28 | +134 | ▲ |
| (0.669, 14.989] | 106 | 42% (33-52) | +0.50 | -0.23 | -25 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 108 | 46% (37-56) | +0.26 | -0.35 | -38 |  |
| (0.546, 0.879] | 108 | 44% (35-54) | +0.65 | -0.04 | -5 |  |
| (0.879, 3.799] | 108 | 39% (30-48) | +0.30 | -0.53 | -57 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 108 | 44% (35-53) | +0.19 | -0.41 | -45 |  |
| (0.884, 1.556] | 108 | 45% (36-55) | +0.70 | +0.04 | +4 |  |
| (1.556, 9.058] | 108 | 41% (32-50) | +0.31 | -0.54 | -59 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.389] | 108 | 43% (34-52) | +0.23 | -0.36 | -39 |  |
| (0.389, 0.624] | 108 | 46% (37-56) | +0.57 | -0.15 | -16 |  |
| (0.624, 4.001] | 108 | 41% (32-50) | +0.42 | -0.41 | -45 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.19%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 216, target 121, time_stop 81, eod 25

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 148 | 39% | 18% | 37% |
| (0.105, 0.168] | 147 | 52% | 27% | 13% |
| (0.168, 0.76] | 148 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
