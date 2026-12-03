# Scalp signal analysis (trail exits)

_354 tagged trades, 45 trading days (2026-10-01 to 2026-12-03). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 354 | 44% (39-50) | -0.66 | -1.97 | -699 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 64 | +18 | +0.28 | 290 | -717 | -2.47 | -18 |
| skip first 30 min | 5 | -22 | -4.48 | 349 | -677 | -1.94 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 197 | -369 | -1.87 | +330 |
| skip when SPY is below its VWAP | 144 | -339 | -2.35 | 210 | -361 | -1.72 | +339 |
| skip when SPY fell over the last 15 min | 117 | -202 | -1.72 | 237 | -498 | -2.10 | +202 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 87 | -235 | -2.70 | 267 | -465 | -1.74 | +235 |
| skip stock not beating SPY over 15 min | 57 | -130 | -2.29 | 297 | -569 | -1.92 | +130 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -263 | -3.50 | 279 | -436 | -1.56 | +263 |
| skip volume spikes above 5x average | 76 | -244 | -3.21 | 278 | -455 | -1.64 | +244 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 302 | -614 | -2.03 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 59 | -90 | -1.53 | 295 | -609 | -2.06 | +90 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 147 | -448 | -3.05 | 207 | -251 | -1.21 | +448 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 154 | 43% (35-51) | -1.06 | -2.15 | -331 |  |
| 240-375 | 94 | 40% (31-51) | -1.52 | -3.08 | -290 |  |
| 375-390 | 64 | 53% (41-65) | +1.62 | +0.28 | +18 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 116 | 47% (38-56) | -0.07 | -1.43 | -166 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 42% (34-50) | -0.91 | -2.35 | -339 |  |
| above VWAP | 210 | 46% (40-53) | -0.49 | -1.72 | -361 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 118 | 42% (33-51) | -0.58 | -1.57 | -185 |  |
| (0.116, 0.367] | 118 | 53% (44-61) | -0.16 | -1.50 | -177 |  |
| (0.367, 5.591] | 118 | 39% (31-48) | -1.24 | -2.86 | -338 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.126] | 117 | 51% (42-60) | +0.30 | -0.75 | -88 |  |
| (0.126, 0.442] | 116 | 43% (34-52) | -0.96 | -2.51 | -292 |  |
| (0.442, 4.846] | 116 | 40% (31-49) | -1.19 | -2.56 | -297 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.573] | 118 | 48% (39-57) | -0.48 | -1.83 | -216 |  |
| (-0.573, 0.287] | 118 | 44% (35-53) | -0.30 | -1.42 | -168 |  |
| (0.287, 9.926] | 118 | 41% (32-50) | -1.20 | -2.67 | -315 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 118 | 43% (35-52) | -1.03 | -2.20 | -260 |  |
| (0.0561, 0.127] | 118 | 49% (40-58) | +0.05 | -1.17 | -137 |  |
| (0.127, 0.924] | 118 | 41% (32-50) | -1.01 | -2.56 | -302 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 118 | 45% (36-54) | -0.16 | -1.13 | -133 |  |
| (0.223, 0.351] | 118 | 48% (39-57) | -0.53 | -2.09 | -246 |  |
| (0.351, 2.663] | 118 | 40% (31-49) | -1.29 | -2.71 | -320 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 118 | 44% (35-53) | -0.59 | -1.88 | -222 |  |
| (2.395, 3.539] | 118 | 53% (44-61) | +0.63 | -0.73 | -86 |  |
| (3.539, 19.488] | 118 | 36% (28-45) | -2.02 | -3.32 | -391 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 118 | 47% (38-56) | -0.13 | -0.84 | -100 |  |
| (0.104, 0.166] | 119 | 47% (38-56) | -0.75 | -1.84 | -219 |  |
| (0.166, 0.76] | 117 | 39% (31-48) | -1.10 | -3.25 | -380 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 77 | 44% (34-55) | -1.35 | -2.12 | -163 |  |
| (-0.793, 0.681] | 75 | 55% (43-65) | +0.13 | -0.46 | -34 |  |
| (0.681, 14.989] | 76 | 54% (43-65) | -0.53 | -1.26 | -96 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.545] | 79 | 48% (37-59) | -0.74 | -1.34 | -106 |  |
| (0.545, 0.855] | 78 | 55% (44-66) | -0.53 | -1.25 | -98 |  |
| (0.855, 3.799] | 78 | 49% (38-60) | -0.69 | -1.50 | -117 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.896] | 79 | 51% (40-61) | -0.95 | -1.57 | -124 |  |
| (0.896, 1.644] | 78 | 46% (36-57) | -0.95 | -1.63 | -127 |  |
| (1.644, 9.058] | 78 | 55% (44-66) | -0.06 | -0.88 | -69 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 79 | 47% (36-58) | -0.75 | -1.33 | -105 |  |
| (0.408, 0.618] | 78 | 60% (49-70) | -0.18 | -0.90 | -70 | ▲ |
| (0.618, 4.001] | 78 | 45% (34-56) | -1.03 | -1.86 | -145 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 44%
- Exit mix: stop 153, trail_stop 152, time_stop 38, eod 11

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 118 | 36% | 34% | 26% |
| (0.104, 0.166] | 119 | 45% | 47% | 4% |
| (0.166, 0.76] | 117 | 50% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
