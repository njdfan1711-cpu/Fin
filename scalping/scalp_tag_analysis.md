# Scalp signal analysis (fixed exits)

_447 tagged trades, 60 trading days (2026-10-01 to 2026-12-24). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 447 | 42% (37-46) | +0.26 | -0.93 | -416 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 91 | +125 | +1.37 | 356 | -541 | -1.52 | -125 |
| skip first 30 min | 9 | -55 | -6.11 | 438 | -361 | -0.82 | +55 |
| skip when SPY is down on the day | 207 | -198 | -0.96 | 240 | -218 | -0.91 | +198 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 260 | -182 | -0.70 | +233 |
| skip when SPY fell over the last 15 min | 138 | -136 | -0.99 | 309 | -279 | -0.90 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 110 | -83 | -0.76 | 337 | -332 | -0.99 | +83 |
| skip stock not beating SPY over 15 min | 73 | -112 | -1.54 | 374 | -303 | -0.81 | +112 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -287 | -3.34 | 361 | -129 | -0.36 | +287 |
| skip volume spikes above 5x average | 88 | -201 | -2.29 | 359 | -214 | -0.60 | +201 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 370 | -390 | -1.05 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 82 | +14 | +0.17 | 365 | -430 | -1.18 | -14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 170 | -371 | -2.18 | 277 | -45 | -0.16 | +371 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 53 | 40% (28-53) | +0.23 | -1.17 | -62 |  |
| 60-240 | 194 | 40% (34-47) | +0.07 | -0.94 | -182 |  |
| 240-375 | 109 | 31% (23-40) | -1.27 | -2.72 | -297 | ▼ |
| 375-390 | 91 | 58% (48-68) | +2.52 | +1.37 | +125 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 72 | 44% (34-56) | +0.72 | -1.03 | -74 |  |
| 0 to 0.2 | 98 | 42% (33-52) | +0.51 | -0.62 | -60 |  |
| > 0.2 | 142 | 42% (34-50) | +0.11 | -1.11 | -157 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 260 | 42% (36-48) | +0.42 | -0.70 | -182 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 149 | 40% (33-48) | +0.02 | -0.89 | -132 |  |
| (0.116, 0.367] | 149 | 42% (34-50) | +0.14 | -1.06 | -158 |  |
| (0.367, 5.591] | 149 | 43% (35-51) | +0.62 | -0.84 | -125 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 146 | 47% (39-55) | +0.87 | -0.15 | -22 |  |
| (0.142, 0.462] | 146 | 38% (31-46) | -0.06 | -1.39 | -202 |  |
| (0.462, 4.846] | 146 | 42% (34-50) | +0.32 | -0.93 | -136 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.452] | 149 | 44% (37-52) | +0.57 | -0.68 | -101 |  |
| (-0.452, 0.395] | 149 | 42% (35-50) | +0.28 | -0.72 | -107 |  |
| (0.395, 9.926] | 149 | 38% (31-46) | -0.07 | -1.39 | -207 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 149 | 39% (31-47) | -0.33 | -1.40 | -209 |  |
| (0.0576, 0.134] | 149 | 46% (38-54) | +0.66 | -0.47 | -70 |  |
| (0.134, 0.924] | 149 | 40% (33-48) | +0.45 | -0.92 | -137 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 149 | 44% (37-52) | +0.41 | -0.49 | -73 |  |
| (0.223, 0.349] | 149 | 40% (33-48) | +0.03 | -1.29 | -192 |  |
| (0.349, 2.663] | 149 | 40% (33-48) | +0.34 | -1.01 | -151 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 149 | 40% (32-48) | +0.14 | -1.05 | -157 |  |
| (2.381, 3.318] | 149 | 51% (43-59) | +1.34 | +0.12 | +18 | ▲ |
| (3.318, 19.488] | 149 | 34% (27-42) | -0.70 | -1.86 | -277 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 149 | 46% (38-54) | +0.33 | -0.37 | -55 |  |
| (0.104, 0.167] | 149 | 38% (31-46) | -0.04 | -1.07 | -159 |  |
| (0.167, 0.76] | 149 | 40% (33-48) | +0.49 | -1.36 | -202 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 108 | 31% (23-41) | -0.98 | -1.75 | -189 | ▼ |
| (-0.648, 0.658] | 106 | 56% (46-65) | +1.75 | +1.14 | +121 | ▲ |
| (0.658, 14.989] | 107 | 43% (34-52) | +0.55 | -0.18 | -20 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.541] | 110 | 46% (37-56) | +0.26 | -0.35 | -39 |  |
| (0.541, 0.864] | 109 | 43% (34-52) | +0.45 | -0.23 | -25 |  |
| (0.864, 3.799] | 109 | 39% (31-49) | +0.39 | -0.44 | -48 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 110 | 43% (34-52) | +0.12 | -0.48 | -53 |  |
| (0.884, 1.545] | 109 | 46% (37-55) | +0.71 | +0.05 | +5 |  |
| (1.545, 9.058] | 109 | 40% (32-50) | +0.27 | -0.59 | -64 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.385] | 110 | 42% (33-51) | +0.17 | -0.42 | -46 |  |
| (0.385, 0.618] | 109 | 46% (37-55) | +0.43 | -0.28 | -30 |  |
| (0.618, 4.001] | 109 | 41% (32-51) | +0.51 | -0.33 | -36 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 217, target 121, time_stop 84, eod 25

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 149 | 38% | 18% | 38% |
| (0.104, 0.167] | 149 | 52% | 27% | 13% |
| (0.167, 0.76] | 149 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
