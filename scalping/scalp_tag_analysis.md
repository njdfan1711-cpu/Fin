# Scalp signal analysis (fixed exits)

_360 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 360 | 39% (35-45) | -0.02 | -1.33 | -478 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +15 | +0.23 | 293 | -493 | -1.68 | -15 |
| skip first 30 min | 5 | -27 | -5.42 | 355 | -451 | -1.27 | +27 |
| skip when SPY is down on the day | 159 | -198 | -1.25 | 201 | -279 | -1.39 | +198 |
| skip when SPY is below its VWAP | 144 | -203 | -1.41 | 216 | -274 | -1.27 | +203 |
| skip when SPY fell over the last 15 min | 117 | -110 | -0.94 | 243 | -368 | -1.51 | +110 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 89 | -188 | -2.12 | 271 | -289 | -1.07 | +188 |
| skip stock not beating SPY over 15 min | 57 | -95 | -1.66 | 303 | -383 | -1.26 | +95 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -244 | -3.26 | 285 | -233 | -0.82 | +244 |
| skip volume spikes above 5x average | 76 | -173 | -2.27 | 284 | -305 | -1.07 | +173 |
| skip when the stop is inside normal noise (range > stop) | 54 | -44 | -0.81 | 306 | -434 | -1.42 | +44 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 60 | -38 | -0.63 | 300 | -440 | -1.47 | +38 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 149 | -374 | -2.51 | 211 | -104 | -0.49 | +374 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 157 | 38% (30-45) | -0.29 | -1.37 | -215 |  |
| 240-375 | 94 | 31% (22-41) | -1.32 | -2.88 | -271 |  |
| 375-390 | 67 | 51% (39-62) | +1.53 | +0.23 | +15 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 100 | 38% (29-48) | -0.10 | -1.07 | -107 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 41% (33-49) | +0.03 | -1.41 | -203 |  |
| above VWAP | 216 | 38% (32-45) | -0.06 | -1.27 | -274 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 120 | 38% (29-46) | -0.27 | -1.25 | -150 |  |
| (0.116, 0.367] | 120 | 42% (33-51) | +0.21 | -1.12 | -135 |  |
| (0.367, 5.591] | 120 | 39% (31-48) | -0.00 | -1.61 | -193 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 119 | 47% (38-56) | +0.88 | -0.17 | -20 |  |
| (0.124, 0.442] | 118 | 39% (31-48) | +0.05 | -1.49 | -176 |  |
| (0.442, 4.846] | 118 | 34% (26-43) | -0.80 | -2.16 | -255 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.56] | 120 | 42% (34-51) | +0.20 | -1.14 | -137 |  |
| (-0.56, 0.287] | 120 | 38% (29-46) | +0.05 | -1.06 | -127 |  |
| (0.287, 9.926] | 120 | 38% (30-47) | -0.31 | -1.78 | -213 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 121 | 39% (31-48) | -0.40 | -1.56 | -189 |  |
| (0.0561, 0.127] | 119 | 43% (34-52) | +0.32 | -0.89 | -106 |  |
| (0.127, 0.924] | 120 | 37% (29-46) | +0.02 | -1.52 | -183 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.222] | 120 | 42% (34-51) | +0.29 | -0.67 | -81 |  |
| (0.222, 0.351] | 120 | 39% (31-48) | -0.12 | -1.67 | -200 |  |
| (0.351, 2.663] | 120 | 37% (29-46) | -0.23 | -1.64 | -197 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 120 | 37% (29-46) | -0.20 | -1.47 | -177 |  |
| (2.395, 3.502] | 120 | 48% (39-56) | +0.96 | -0.40 | -48 |  |
| (3.502, 19.488] | 120 | 34% (26-43) | -0.82 | -2.11 | -253 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 120 | 42% (34-51) | +0.07 | -0.64 | -76 |  |
| (0.104, 0.166] | 121 | 38% (30-47) | -0.20 | -1.29 | -156 |  |
| (0.166, 0.76] | 119 | 38% (30-47) | +0.06 | -2.06 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 79 | 29% (20-40) | -1.34 | -2.12 | -167 |  |
| (-0.793, 0.697] | 77 | 48% (37-59) | +0.91 | +0.33 | +25 |  |
| (0.697, 14.989] | 78 | 45% (34-56) | +0.64 | -0.09 | -7 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.545] | 81 | 41% (31-52) | -0.19 | -0.79 | -64 |  |
| (0.545, 0.855] | 80 | 41% (31-52) | -0.09 | -0.81 | -65 |  |
| (0.855, 3.799] | 80 | 39% (29-50) | +0.23 | -0.56 | -45 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.891] | 81 | 40% (30-50) | -0.12 | -0.74 | -60 |  |
| (0.891, 1.644] | 80 | 42% (32-53) | +0.23 | -0.45 | -36 |  |
| (1.644, 9.058] | 80 | 39% (29-50) | -0.15 | -0.98 | -78 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 81 | 37% (27-48) | -0.43 | -1.00 | -81 |  |
| (0.408, 0.624] | 80 | 49% (38-60) | +0.89 | +0.17 | +13 |  |
| (0.624, 4.001] | 80 | 35% (25-46) | -0.50 | -1.33 | -106 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 183, target 91, time_stop 68, eod 18

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 120 | 40% | 18% | 38% |
| (0.104, 0.166] | 121 | 55% | 26% | 12% |
| (0.166, 0.76] | 119 | 58% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
