# Scalp signal analysis (trail exits)

_411 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 411 | 46% (41-51) | -0.45 | -1.69 | -693 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 329 | -807 | -2.45 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 403 | -649 | -1.61 | +44 |
| skip when SPY is down on the day | 189 | -404 | -2.14 | 222 | -289 | -1.30 | +404 |
| skip when SPY is below its VWAP | 177 | -387 | -2.19 | 234 | -306 | -1.31 | +387 |
| skip when SPY fell over the last 15 min | 134 | -237 | -1.77 | 277 | -456 | -1.64 | +237 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 101 | -135 | -1.33 | 310 | -558 | -1.80 | +135 |
| skip stock not beating SPY over 15 min | 64 | -145 | -2.27 | 347 | -548 | -1.58 | +145 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 327 | -426 | -1.30 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 326 | -418 | -1.28 | +275 |
| skip when the stop is inside normal noise (range > stop) | 74 | -40 | -0.53 | 337 | -653 | -1.94 | +40 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 73 | -33 | -0.45 | 338 | -660 | -1.95 | +33 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -484 | -2.99 | 249 | -209 | -0.84 | +484 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | -1.37 | -2.83 | -141 |  |
| 60-240 | 174 | 43% (35-50) | -1.08 | -2.13 | -370 |  |
| 240-375 | 105 | 43% (34-52) | -1.34 | -2.82 | -296 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 124 | 44% (36-53) | -0.83 | -1.77 | -219 |  |
| -0.2 to 0 | 65 | 45% (33-57) | -0.99 | -2.84 | -185 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 177 | 43% (36-50) | -0.87 | -2.19 | -387 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 137 | 45% (36-53) | -0.31 | -1.31 | -180 |  |
| (0.123, 0.37] | 137 | 52% (44-60) | -0.32 | -1.53 | -209 |  |
| (0.37, 5.591] | 137 | 41% (33-49) | -0.73 | -2.22 | -304 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.141] | 135 | 52% (43-60) | +0.22 | -0.84 | -113 |  |
| (0.141, 0.46] | 134 | 41% (33-50) | -1.09 | -2.48 | -332 |  |
| (0.46, 4.846] | 134 | 46% (38-55) | -0.24 | -1.52 | -204 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 137 | 47% (39-56) | -0.49 | -1.78 | -244 |  |
| (-0.468, 0.4] | 137 | 47% (39-56) | -0.15 | -1.19 | -163 |  |
| (0.4, 9.926] | 137 | 42% (34-51) | -0.71 | -2.08 | -285 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 137 | 43% (35-51) | -1.06 | -2.17 | -298 |  |
| (0.0579, 0.134] | 137 | 49% (41-57) | +0.14 | -1.03 | -141 |  |
| (0.134, 0.924] | 137 | 45% (37-54) | -0.43 | -1.85 | -254 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.222] | 137 | 45% (37-54) | -0.13 | -1.05 | -144 |  |
| (0.222, 0.353] | 137 | 48% (40-56) | -0.60 | -2.10 | -288 |  |
| (0.353, 2.663] | 137 | 44% (36-52) | -0.62 | -1.90 | -261 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.386] | 137 | 48% (40-56) | +0.01 | -1.22 | -166 |  |
| (2.386, 3.436] | 137 | 53% (44-61) | +0.09 | -1.17 | -161 |  |
| (3.436, 19.488] | 137 | 36% (29-45) | -1.46 | -2.67 | -366 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 137 | 47% (39-56) | -0.15 | -0.87 | -119 |  |
| (0.106, 0.173] | 137 | 48% (40-56) | -0.62 | -1.69 | -231 |  |
| (0.173, 0.76] | 137 | 42% (34-50) | -0.58 | -2.50 | -343 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.868] | 95 | 42% (33-52) | -1.34 | -2.10 | -200 |  |
| (-0.868, 0.658] | 96 | 56% (46-66) | +0.53 | -0.10 | -9 | ▲ |
| (0.658, 14.989] | 94 | 56% (46-66) | -0.11 | -0.83 | -78 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.557] | 98 | 49% (39-59) | -0.63 | -1.24 | -122 |  |
| (0.557, 0.898] | 97 | 57% (47-66) | -0.21 | -0.92 | -89 | ▲ |
| (0.898, 3.799] | 97 | 48% (39-58) | -0.25 | -1.07 | -103 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.925] | 98 | 50% (40-60) | -0.90 | -1.52 | -149 |  |
| (0.925, 1.613] | 97 | 52% (42-61) | -0.18 | -0.85 | -82 |  |
| (1.613, 9.058] | 97 | 53% (43-62) | -0.01 | -0.86 | -83 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.405] | 98 | 48% (38-58) | -0.56 | -1.14 | -112 |  |
| (0.405, 0.644] | 97 | 57% (47-66) | -0.51 | -1.25 | -121 | ▲ |
| (0.644, 4.001] | 97 | 49% (40-59) | -0.01 | -0.84 | -82 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 179, stop 173, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 137 | 35% | 33% | 28% |
| (0.106, 0.173] | 137 | 44% | 49% | 3% |
| (0.173, 0.76] | 137 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
