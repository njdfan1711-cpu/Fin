# Scalp signal analysis (fixed exits)

_436 tagged trades, 57 trading days (2026-10-01 to 2026-12-21). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 436 | 41% (37-46) | +0.25 | -0.95 | -415 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 87 | +119 | +1.36 | 349 | -534 | -1.53 | -119 |
| skip first 30 min | 9 | -55 | -6.11 | 427 | -360 | -0.84 | +55 |
| skip when SPY is down on the day | 203 | -212 | -1.04 | 233 | -203 | -0.87 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 249 | -182 | -0.73 | +233 |
| skip when SPY fell over the last 15 min | 137 | -130 | -0.95 | 299 | -285 | -0.95 | +130 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 107 | -95 | -0.88 | 329 | -321 | -0.97 | +95 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 364 | -309 | -0.85 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -280 | -3.30 | 351 | -135 | -0.38 | +280 |
| skip volume spikes above 5x average | 86 | -189 | -2.20 | 350 | -226 | -0.65 | +189 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 359 | -390 | -1.09 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 79 | +1 | +0.01 | 357 | -416 | -1.17 | -1 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 167 | -376 | -2.25 | 269 | -39 | -0.14 | +376 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 190 | 40% (33-47) | +0.04 | -0.97 | -184 |  |
| 240-375 | 107 | 31% (23-40) | -1.27 | -2.74 | -293 | ▼ |
| 375-390 | 87 | 57% (47-67) | +2.53 | +1.36 | +119 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 69 | 43% (32-55) | +0.64 | -1.14 | -79 |  |
| 0 to 0.2 | 94 | 41% (32-52) | +0.56 | -0.59 | -56 |  |
| > 0.2 | 139 | 42% (35-51) | +0.17 | -1.06 | -147 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 249 | 41% (35-48) | +0.41 | -0.73 | -182 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 146 | 40% (33-49) | +0.07 | -0.85 | -124 |  |
| (0.115, 0.368] | 145 | 42% (34-50) | +0.21 | -1.00 | -145 |  |
| (0.368, 5.591] | 145 | 41% (34-50) | +0.47 | -1.02 | -147 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 143 | 48% (40-56) | +0.93 | -0.11 | -15 |  |
| (0.142, 0.464] | 142 | 38% (30-46) | +0.02 | -1.34 | -190 |  |
| (0.464, 4.846] | 142 | 41% (33-49) | +0.16 | -1.09 | -155 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.461] | 146 | 43% (35-51) | +0.43 | -0.82 | -120 |  |
| (-0.461, 0.4] | 145 | 42% (34-50) | +0.35 | -0.67 | -97 |  |
| (0.4, 9.926] | 145 | 39% (31-47) | -0.03 | -1.36 | -198 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 147 | 39% (32-48) | -0.24 | -1.32 | -193 |  |
| (0.0584, 0.136] | 144 | 45% (37-53) | +0.63 | -0.53 | -77 |  |
| (0.136, 0.924] | 145 | 39% (32-47) | +0.38 | -1.00 | -145 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 146 | 45% (37-53) | +0.55 | -0.34 | -50 |  |
| (0.225, 0.352] | 145 | 39% (32-47) | -0.10 | -1.49 | -217 |  |
| (0.352, 2.663] | 145 | 40% (32-48) | +0.29 | -1.03 | -149 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 146 | 40% (32-48) | +0.20 | -1.00 | -146 |  |
| (2.377, 3.335] | 145 | 50% (42-58) | +1.17 | -0.06 | -9 | ▲ |
| (3.335, 19.488] | 145 | 34% (27-43) | -0.63 | -1.80 | -260 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 146 | 45% (37-53) | +0.25 | -0.46 | -68 |  |
| (0.106, 0.171] | 145 | 39% (32-47) | +0.06 | -0.96 | -140 |  |
| (0.171, 0.76] | 145 | 39% (32-47) | +0.44 | -1.43 | -208 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 105 | 30% (22-40) | -1.16 | -1.92 | -202 | ▼ |
| (-0.648, 0.675] | 102 | 56% (46-65) | +1.88 | +1.27 | +129 | ▲ |
| (0.675, 14.989] | 103 | 43% (34-52) | +0.59 | -0.14 | -14 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 106 | 44% (35-54) | +0.12 | -0.49 | -52 |  |
| (0.553, 0.889] | 105 | 46% (37-55) | +0.78 | +0.09 | +10 |  |
| (0.889, 3.799] | 106 | 38% (29-47) | +0.18 | -0.65 | -69 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.893] | 106 | 43% (34-53) | +0.20 | -0.41 | -44 |  |
| (0.893, 1.568] | 105 | 45% (36-54) | +0.75 | +0.09 | +9 |  |
| (1.568, 9.058] | 106 | 40% (31-49) | +0.13 | -0.73 | -77 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.396] | 106 | 40% (31-49) | -0.06 | -0.64 | -67 |  |
| (0.396, 0.63] | 105 | 47% (37-56) | +0.60 | -0.11 | -12 |  |
| (0.63, 4.001] | 106 | 42% (33-51) | +0.53 | -0.31 | -32 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.20%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 214, target 119, time_stop 80, eod 23

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 146 | 39% | 18% | 38% |
| (0.106, 0.171] | 145 | 52% | 28% | 12% |
| (0.171, 0.76] | 145 | 56% | 37% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
