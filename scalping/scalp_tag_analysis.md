# Scalp signal analysis (fixed exits)

_446 tagged trades, 59 trading days (2026-10-01 to 2026-12-23). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 446 | 42% (37-46) | +0.27 | -0.92 | -410 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +125 | +1.37 | 355 | -535 | -1.51 | -125 |
| skip first 30 min | 9 | -55 | -6.11 | 437 | -355 | -0.81 | +55 |
| skip when SPY is down on the day | 207 | -198 | -0.96 | 239 | -212 | -0.89 | +198 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 259 | -177 | -0.68 | +233 |
| skip when SPY fell over the last 15 min | 138 | -136 | -0.99 | 308 | -274 | -0.89 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 109 | -76 | -0.70 | 337 | -334 | -0.99 | +76 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 374 | -303 | -0.81 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -287 | -3.34 | 360 | -123 | -0.34 | +287 |
| skip volume spikes above 5x average | 88 | -201 | -2.29 | 358 | -209 | -0.58 | +201 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 369 | -385 | -1.04 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 82 | +14 | +0.17 | 364 | -424 | -1.17 | -14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 170 | -371 | -2.18 | 276 | -39 | -0.14 | +371 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 194 | 40% (34-47) | +0.07 | -0.94 | -182 |  |
| 240-375 | 109 | 31% (23-40) | -1.27 | -2.72 | -297 | ▼ |
| 375-390 | 91 | 58% (48-68) | +2.52 | +1.37 | +125 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 72 | 44% (34-56) | +0.72 | -1.03 | -74 |  |
| 0 to 0.2 | 98 | 42% (33-52) | +0.51 | -0.62 | -60 |  |
| > 0.2 | 141 | 43% (35-51) | +0.14 | -1.08 | -152 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 259 | 42% (36-48) | +0.44 | -0.68 | -177 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 149 | 41% (33-49) | +0.08 | -0.83 | -123 |  |
| (0.118, 0.367] | 148 | 41% (34-49) | +0.11 | -1.09 | -161 |  |
| (0.367, 5.591] | 149 | 43% (35-51) | +0.62 | -0.84 | -125 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 146 | 48% (40-56) | +0.92 | -0.10 | -15 |  |
| (0.144, 0.463] | 145 | 38% (30-46) | -0.08 | -1.41 | -204 |  |
| (0.463, 4.846] | 146 | 42% (34-50) | +0.32 | -0.93 | -136 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.457] | 149 | 44% (37-52) | +0.57 | -0.68 | -101 |  |
| (-0.457, 0.397] | 148 | 43% (35-51) | +0.32 | -0.69 | -102 |  |
| (0.397, 9.926] | 149 | 38% (31-46) | -0.07 | -1.39 | -207 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 149 | 40% (32-48) | -0.24 | -1.31 | -195 |  |
| (0.0578, 0.134] | 148 | 45% (37-53) | +0.60 | -0.53 | -79 |  |
| (0.134, 0.924] | 149 | 40% (33-48) | +0.45 | -0.92 | -137 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 149 | 45% (37-53) | +0.51 | -0.39 | -57 |  |
| (0.223, 0.349] | 148 | 40% (32-48) | -0.04 | -1.36 | -202 |  |
| (0.349, 2.663] | 149 | 40% (33-48) | +0.34 | -1.01 | -151 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.382] | 149 | 40% (32-48) | +0.13 | -1.06 | -158 |  |
| (2.382, 3.325] | 148 | 51% (43-59) | +1.39 | +0.17 | +25 | ▲ |
| (3.325, 19.488] | 149 | 34% (27-42) | -0.70 | -1.86 | -277 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 149 | 46% (38-54) | +0.33 | -0.37 | -55 |  |
| (0.104, 0.167] | 148 | 39% (31-47) | -0.01 | -1.04 | -153 |  |
| (0.167, 0.76] | 149 | 40% (33-48) | +0.49 | -1.36 | -202 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 108 | 31% (23-41) | -0.98 | -1.75 | -189 | ▼ |
| (-0.648, 0.658] | 105 | 56% (47-65) | +1.82 | +1.21 | +127 | ▲ |
| (0.658, 14.989] | 107 | 43% (34-52) | +0.55 | -0.18 | -20 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.538] | 109 | 46% (37-55) | +0.17 | -0.44 | -48 |  |
| (0.538, 0.868] | 109 | 44% (35-53) | +0.59 | -0.09 | -10 |  |
| (0.868, 3.799] | 109 | 39% (31-49) | +0.39 | -0.44 | -48 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 109 | 43% (34-52) | +0.17 | -0.44 | -47 |  |
| (0.884, 1.556] | 109 | 46% (37-55) | +0.71 | +0.05 | +5 |  |
| (1.556, 9.058] | 109 | 40% (32-50) | +0.27 | -0.59 | -64 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.386] | 109 | 42% (33-52) | +0.22 | -0.37 | -40 |  |
| (0.386, 0.62] | 109 | 46% (37-55) | +0.43 | -0.28 | -30 |  |
| (0.62, 4.001] | 109 | 41% (32-51) | +0.51 | -0.33 | -36 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.19%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 217, target 121, time_stop 83, eod 25

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 149 | 38% | 18% | 38% |
| (0.104, 0.167] | 148 | 53% | 27% | 13% |
| (0.167, 0.76] | 149 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
