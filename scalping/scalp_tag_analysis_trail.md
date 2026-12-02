# Scalp signal analysis (trail exits)

_348 tagged trades, 44 trading days (2026-10-01 to 2026-12-02). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 348 | 44% (39-49) | -0.67 | -2.00 | -697 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | +17 | +0.28 | 285 | -714 | -2.51 | -17 |
| skip first 30 min | 5 | -22 | -4.48 | 343 | -674 | -1.97 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 191 | -366 | -1.92 | +330 |
| skip when SPY is below its VWAP | 143 | -339 | -2.37 | 205 | -358 | -1.74 | +339 |
| skip when SPY fell over the last 15 min | 114 | -208 | -1.83 | 234 | -489 | -2.09 | +208 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 86 | -229 | -2.66 | 262 | -468 | -1.79 | +229 |
| skip stock not beating SPY over 15 min | 55 | -137 | -2.49 | 293 | -559 | -1.91 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -265 | -3.58 | 274 | -431 | -1.57 | +265 |
| skip volume spikes above 5x average | 74 | -250 | -3.38 | 274 | -447 | -1.63 | +250 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 296 | -612 | -2.07 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 57 | -85 | -1.49 | 291 | -612 | -2.10 | +85 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -451 | -3.09 | 202 | -245 | -1.21 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 150 | 43% (35-51) | -1.07 | -2.17 | -325 |  |
| 240-375 | 93 | 40% (30-50) | -1.57 | -3.14 | -292 |  |
| 375-390 | 63 | 52% (40-64) | +1.63 | +0.28 | +17 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 79 | 38% (28-49) | -1.40 | -2.63 | -207 |  |
| > 0.2 | 112 | 46% (37-56) | -0.04 | -1.42 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (34-49) | -0.92 | -2.37 | -339 |  |
| above VWAP | 205 | 46% (39-53) | -0.50 | -1.74 | -358 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 116 | 41% (32-50) | -0.67 | -1.65 | -192 |  |
| (0.116, 0.369] | 116 | 53% (44-62) | -0.08 | -1.43 | -166 | ▲ |
| (0.369, 5.591] | 116 | 38% (30-47) | -1.28 | -2.92 | -339 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 115 | 50% (41-59) | +0.24 | -0.82 | -94 |  |
| (0.124, 0.444] | 114 | 43% (34-52) | -0.90 | -2.48 | -283 |  |
| (0.444, 4.846] | 114 | 39% (31-49) | -1.24 | -2.61 | -297 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.543] | 116 | 47% (39-56) | -0.54 | -1.90 | -220 |  |
| (-0.543, 0.325] | 116 | 45% (36-54) | -0.23 | -1.35 | -157 |  |
| (0.325, 9.926] | 116 | 40% (31-49) | -1.26 | -2.75 | -319 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 116 | 43% (34-52) | -1.03 | -2.22 | -257 |  |
| (0.0561, 0.127] | 116 | 49% (40-58) | +0.09 | -1.14 | -132 |  |
| (0.127, 0.924] | 116 | 40% (31-49) | -1.09 | -2.65 | -308 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 116 | 45% (36-54) | -0.15 | -1.12 | -130 |  |
| (0.223, 0.351] | 116 | 47% (39-56) | -0.58 | -2.16 | -250 |  |
| (0.351, 2.663] | 116 | 40% (31-49) | -1.30 | -2.73 | -316 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 116 | 45% (36-54) | -0.51 | -1.81 | -210 |  |
| (2.395, 3.539] | 116 | 52% (43-61) | +0.60 | -0.77 | -89 |  |
| (3.539, 19.488] | 116 | 35% (27-44) | -2.11 | -3.43 | -397 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 116 | 47% (38-56) | -0.11 | -0.82 | -96 |  |
| (0.104, 0.167] | 116 | 46% (37-55) | -0.85 | -2.00 | -232 |  |
| (0.167, 0.76] | 116 | 40% (31-49) | -1.06 | -3.18 | -369 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 75 | 45% (35-57) | -1.24 | -2.02 | -151 |  |
| (-0.793, 0.694] | 73 | 52% (41-63) | -0.11 | -0.69 | -50 |  |
| (0.694, 14.989] | 74 | 54% (43-65) | -0.48 | -1.21 | -90 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.547] | 77 | 48% (37-59) | -0.74 | -1.34 | -103 |  |
| (0.547, 0.864] | 76 | 55% (44-66) | -0.37 | -1.09 | -83 | ▲ |
| (0.864, 3.799] | 76 | 47% (37-58) | -0.93 | -1.73 | -132 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.891] | 77 | 49% (38-60) | -1.12 | -1.72 | -133 |  |
| (0.891, 1.624] | 76 | 49% (38-60) | -0.67 | -1.35 | -103 |  |
| (1.624, 9.058] | 76 | 53% (42-63) | -0.24 | -1.08 | -82 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 77 | 44% (34-55) | -0.95 | -1.53 | -118 |  |
| (0.408, 0.624] | 76 | 62% (51-72) | -0.05 | -0.77 | -59 | ▲ |
| (0.624, 4.001] | 76 | 45% (34-56) | -1.03 | -1.85 | -141 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 44%
- Exit mix: stop 151, trail_stop 150, time_stop 37, eod 10

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 116 | 35% | 34% | 27% |
| (0.104, 0.167] | 116 | 46% | 47% | 3% |
| (0.167, 0.76] | 116 | 49% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
