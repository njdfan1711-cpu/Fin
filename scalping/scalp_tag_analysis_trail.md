# Scalp signal analysis (trail exits)

_436 tagged trades, 57 trading days (2026-10-01 to 2026-12-21). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 436 | 47% (42-51) | -0.33 | -1.53 | -669 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 87 | +141 | +1.63 | 349 | -810 | -2.32 | -141 |
| skip first 30 min | 9 | -50 | -5.58 | 427 | -618 | -1.45 | +50 |
| skip when SPY is down on the day | 203 | -393 | -1.94 | 233 | -276 | -1.18 | +393 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 249 | -285 | -1.15 | +383 |
| skip when SPY fell over the last 15 min | 138 | -229 | -1.66 | 298 | -440 | -1.48 | +229 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 107 | -125 | -1.17 | 329 | -544 | -1.65 | +125 |
| skip stock not beating SPY over 15 min | 72 | -139 | -1.93 | 364 | -530 | -1.46 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -272 | -3.20 | 351 | -396 | -1.13 | +272 |
| skip volume spikes above 5x average | 86 | -265 | -3.08 | 350 | -404 | -1.15 | +265 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 359 | -643 | -1.79 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 79 | -15 | -0.19 | 357 | -654 | -1.83 | +15 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 167 | -468 | -2.81 | 269 | -200 | -0.74 | +468 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 190 | 44% (37-51) | -0.90 | -1.91 | -363 |  |
| 240-375 | 107 | 43% (34-52) | -1.34 | -2.81 | -300 |  |
| 375-390 | 87 | 61% (50-71) | +2.79 | +1.63 | +141 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 69 | 45% (34-57) | -0.81 | -2.58 | -178 |  |
| 0 to 0.2 | 94 | 45% (35-55) | -0.15 | -1.30 | -122 |  |
| > 0.2 | 139 | 49% (41-57) | +0.12 | -1.11 | -154 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 249 | 48% (42-54) | -0.01 | -1.15 | -285 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 146 | 46% (38-54) | -0.25 | -1.17 | -170 |  |
| (0.115, 0.368] | 145 | 52% (44-60) | -0.14 | -1.34 | -195 |  |
| (0.368, 5.591] | 145 | 41% (34-50) | -0.61 | -2.10 | -304 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 143 | 52% (44-60) | +0.33 | -0.71 | -101 |  |
| (0.142, 0.464] | 142 | 42% (34-50) | -0.95 | -2.30 | -327 |  |
| (0.464, 4.846] | 142 | 47% (39-55) | -0.09 | -1.34 | -190 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.461] | 146 | 49% (41-57) | -0.34 | -1.60 | -233 |  |
| (-0.461, 0.4] | 145 | 49% (41-57) | +0.06 | -0.96 | -139 |  |
| (0.4, 9.926] | 145 | 42% (34-50) | -0.71 | -2.04 | -296 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 147 | 44% (36-52) | -0.91 | -1.99 | -292 |  |
| (0.0584, 0.136] | 144 | 50% (42-58) | +0.29 | -0.87 | -126 |  |
| (0.136, 0.924] | 145 | 46% (38-54) | -0.35 | -1.73 | -251 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 146 | 47% (39-55) | -0.06 | -0.96 | -140 |  |
| (0.225, 0.352] | 145 | 49% (41-57) | -0.43 | -1.83 | -265 |  |
| (0.352, 2.663] | 145 | 44% (36-52) | -0.50 | -1.82 | -264 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 146 | 48% (40-56) | +0.05 | -1.15 | -169 |  |
| (2.377, 3.335] | 145 | 54% (46-62) | +0.35 | -0.88 | -127 |  |
| (3.335, 19.488] | 145 | 37% (30-45) | -1.40 | -2.57 | -373 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 146 | 48% (40-56) | -0.05 | -0.76 | -111 |  |
| (0.106, 0.171] | 145 | 49% (41-57) | -0.56 | -1.58 | -229 |  |
| (0.171, 0.76] | 145 | 43% (35-51) | -0.39 | -2.27 | -329 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 105 | 44% (35-53) | -1.12 | -1.89 | -198 |  |
| (-0.648, 0.675] | 102 | 61% (51-70) | +1.11 | +0.50 | +51 | ▲ |
| (0.675, 14.989] | 103 | 52% (43-62) | -0.40 | -1.12 | -116 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 106 | 50% (41-59) | -0.35 | -0.96 | -101 |  |
| (0.553, 0.889] | 105 | 57% (48-66) | -0.14 | -0.83 | -87 | ▲ |
| (0.889, 3.799] | 106 | 49% (40-58) | -0.12 | -0.96 | -101 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.893] | 106 | 51% (42-60) | -0.66 | -1.27 | -135 |  |
| (0.893, 1.568] | 105 | 52% (43-62) | +0.04 | -0.63 | -66 |  |
| (1.568, 9.058] | 106 | 53% (43-62) | +0.01 | -0.84 | -89 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.396] | 106 | 48% (39-58) | -0.39 | -0.97 | -102 |  |
| (0.396, 0.63] | 105 | 58% (49-67) | -0.35 | -1.07 | -112 | ▲ |
| (0.63, 4.001] | 106 | 50% (41-59) | +0.13 | -0.71 | -75 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 193, stop 181, time_stop 48, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 146 | 35% | 34% | 28% |
| (0.106, 0.171] | 145 | 43% | 49% | 3% |
| (0.171, 0.76] | 145 | 46% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
