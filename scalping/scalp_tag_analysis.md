# Scalp signal analysis (fixed exits)

_445 tagged trades, 59 trading days (2026-10-01 to 2026-12-23). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 445 | 42% (37-46) | +0.28 | -0.91 | -405 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +125 | +1.37 | 354 | -530 | -1.50 | -125 |
| skip first 30 min | 9 | -55 | -6.11 | 436 | -350 | -0.80 | +55 |
| skip when SPY is down on the day | 207 | -198 | -0.96 | 238 | -207 | -0.87 | +198 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 258 | -171 | -0.66 | +233 |
| skip when SPY fell over the last 15 min | 138 | -136 | -0.99 | 307 | -268 | -0.87 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 109 | -76 | -0.70 | 336 | -328 | -0.98 | +76 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 373 | -298 | -0.80 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -287 | -3.34 | 359 | -118 | -0.33 | +287 |
| skip volume spikes above 5x average | 87 | -196 | -2.25 | 358 | -209 | -0.58 | +196 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 368 | -379 | -1.03 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 82 | +14 | +0.17 | 363 | -419 | -1.15 | -14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 169 | -365 | -2.16 | 276 | -39 | -0.14 | +365 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 193 | 40% (34-47) | +0.09 | -0.91 | -176 |  |
| 240-375 | 109 | 31% (23-40) | -1.27 | -2.72 | -297 | ▼ |
| 375-390 | 91 | 58% (48-68) | +2.52 | +1.37 | +125 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 72 | 44% (34-56) | +0.72 | -1.03 | -74 |  |
| 0 to 0.2 | 98 | 42% (33-52) | +0.51 | -0.62 | -60 |  |
| > 0.2 | 140 | 43% (35-51) | +0.18 | -1.05 | -147 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 258 | 42% (36-48) | +0.46 | -0.66 | -171 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 149 | 41% (33-49) | +0.08 | -0.83 | -123 |  |
| (0.117, 0.367] | 148 | 42% (34-50) | +0.22 | -0.99 | -146 |  |
| (0.367, 5.591] | 148 | 43% (35-51) | +0.56 | -0.91 | -135 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 146 | 48% (40-56) | +0.91 | -0.11 | -16 |  |
| (0.146, 0.463] | 145 | 38% (30-46) | -0.08 | -1.42 | -205 |  |
| (0.463, 4.846] | 145 | 42% (34-50) | +0.36 | -0.88 | -128 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.461] | 149 | 44% (37-52) | +0.57 | -0.68 | -101 |  |
| (-0.461, 0.394] | 148 | 43% (35-51) | +0.32 | -0.69 | -102 |  |
| (0.394, 9.926] | 148 | 39% (31-47) | -0.04 | -1.37 | -202 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 149 | 40% (32-48) | -0.24 | -1.31 | -195 |  |
| (0.0579, 0.134] | 148 | 45% (37-53) | +0.60 | -0.54 | -79 |  |
| (0.134, 0.924] | 148 | 41% (33-49) | +0.49 | -0.88 | -130 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 149 | 46% (38-54) | +0.60 | -0.29 | -43 |  |
| (0.225, 0.35] | 148 | 40% (32-48) | -0.03 | -1.36 | -201 |  |
| (0.35, 2.663] | 148 | 40% (32-48) | +0.27 | -1.09 | -161 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 149 | 40% (32-48) | +0.13 | -1.06 | -158 |  |
| (2.381, 3.31] | 148 | 51% (43-59) | +1.39 | +0.17 | +25 | ▲ |
| (3.31, 19.488] | 148 | 34% (27-42) | -0.67 | -1.83 | -271 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 150 | 46% (38-54) | +0.30 | -0.40 | -60 |  |
| (0.105, 0.168] | 147 | 39% (32-48) | +0.07 | -0.95 | -140 |  |
| (0.168, 0.76] | 148 | 40% (32-48) | +0.47 | -1.38 | -204 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 107 | 32% (24-41) | -0.95 | -1.71 | -183 | ▼ |
| (-0.648, 0.658] | 106 | 57% (47-66) | +1.85 | +1.24 | +132 | ▲ |
| (0.658, 14.989] | 106 | 42% (33-52) | +0.50 | -0.23 | -25 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.542] | 109 | 47% (38-56) | +0.31 | -0.31 | -33 |  |
| (0.542, 0.872] | 108 | 44% (35-53) | +0.50 | -0.18 | -20 |  |
| (0.872, 3.799] | 109 | 39% (31-49) | +0.39 | -0.44 | -48 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 109 | 43% (34-52) | +0.17 | -0.44 | -47 |  |
| (0.884, 1.54] | 108 | 45% (36-55) | +0.62 | -0.04 | -4 |  |
| (1.54, 9.058] | 109 | 41% (32-51) | +0.41 | -0.46 | -50 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.387] | 109 | 43% (34-52) | +0.27 | -0.31 | -34 |  |
| (0.387, 0.622] | 108 | 45% (36-55) | +0.42 | -0.29 | -31 |  |
| (0.622, 4.001] | 109 | 41% (32-51) | +0.51 | -0.33 | -36 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.19%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 216, target 121, time_stop 83, eod 25

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 150 | 38% | 18% | 38% |
| (0.105, 0.168] | 147 | 52% | 27% | 13% |
| (0.168, 0.76] | 148 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
