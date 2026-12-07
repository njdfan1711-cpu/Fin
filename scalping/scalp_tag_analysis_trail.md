# Scalp signal analysis (trail exits)

_366 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 366 | 44% (39-49) | -0.68 | -1.97 | -722 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 69 | +33 | +0.48 | 297 | -755 | -2.54 | -33 |
| skip first 30 min | 5 | -22 | -4.48 | 361 | -700 | -1.94 | +22 |
| skip when SPY is down on the day | 165 | -357 | -2.17 | 201 | -365 | -1.82 | +357 |
| skip when SPY is below its VWAP | 148 | -342 | -2.31 | 218 | -380 | -1.74 | +342 |
| skip when SPY fell over the last 15 min | 120 | -217 | -1.81 | 246 | -505 | -2.05 | +217 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 90 | -236 | -2.63 | 276 | -486 | -1.76 | +236 |
| skip stock not beating SPY over 15 min | 58 | -136 | -2.34 | 308 | -586 | -1.90 | +136 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -270 | -3.55 | 290 | -453 | -1.56 | +270 |
| skip volume spikes above 5x average | 77 | -250 | -3.25 | 289 | -472 | -1.63 | +250 |
| skip when the stop is inside normal noise (range > stop) | 56 | -91 | -1.63 | 310 | -631 | -2.04 | +91 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 62 | -91 | -1.47 | 304 | -631 | -2.08 | +91 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -465 | -3.08 | 215 | -257 | -1.20 | +465 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 159 | 42% (34-49) | -1.16 | -2.24 | -357 |  |
| 240-375 | 96 | 40% (30-50) | -1.60 | -3.14 | -302 |  |
| 375-390 | 69 | 55% (43-66) | +1.77 | +0.48 | +33 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 106 | 44% (35-54) | -0.64 | -1.59 | -169 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 148 | 41% (34-49) | -0.89 | -2.31 | -342 |  |
| above VWAP | 218 | 46% (39-53) | -0.53 | -1.74 | -380 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.119] | 122 | 42% (33-51) | -0.58 | -1.55 | -189 |  |
| (0.119, 0.367] | 122 | 51% (42-60) | -0.30 | -1.62 | -197 |  |
| (0.367, 5.591] | 122 | 39% (31-48) | -1.15 | -2.75 | -336 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.133] | 121 | 52% (43-61) | +0.35 | -0.69 | -84 |  |
| (0.133, 0.446] | 120 | 42% (33-51) | -1.05 | -2.58 | -310 |  |
| (0.446, 4.846] | 120 | 39% (31-48) | -1.21 | -2.55 | -307 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.564] | 122 | 48% (39-56) | -0.45 | -1.78 | -217 |  |
| (-0.564, 0.285] | 122 | 43% (35-52) | -0.43 | -1.55 | -190 |  |
| (0.285, 9.926] | 122 | 41% (33-50) | -1.15 | -2.59 | -316 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 122 | 43% (34-51) | -1.12 | -2.28 | -278 |  |
| (0.0561, 0.127] | 122 | 48% (39-56) | -0.07 | -1.28 | -156 |  |
| (0.127, 0.924] | 122 | 42% (33-51) | -0.84 | -2.36 | -288 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 122 | 44% (36-53) | -0.23 | -1.18 | -144 |  |
| (0.221, 0.349] | 122 | 48% (39-56) | -0.52 | -1.99 | -243 |  |
| (0.349, 2.663] | 122 | 40% (32-49) | -1.28 | -2.75 | -335 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.402] | 122 | 44% (36-53) | -0.60 | -1.87 | -228 |  |
| (2.402, 3.502] | 122 | 52% (44-61) | +0.68 | -0.67 | -81 |  |
| (3.502, 19.488] | 122 | 35% (27-44) | -2.11 | -3.38 | -413 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 122 | 45% (37-54) | -0.25 | -0.96 | -118 |  |
| (0.104, 0.166] | 122 | 47% (38-56) | -0.82 | -1.90 | -232 |  |
| (0.166, 0.76] | 122 | 40% (32-49) | -0.96 | -3.05 | -372 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.887] | 80 | 41% (31-52) | -1.41 | -2.19 | -175 |  |
| (-0.887, 0.681] | 80 | 54% (43-64) | -0.01 | -0.60 | -48 |  |
| (0.681, 14.989] | 80 | 55% (44-65) | -0.44 | -1.16 | -93 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.541] | 83 | 46% (35-56) | -0.89 | -1.49 | -124 |  |
| (0.541, 0.855] | 82 | 55% (44-65) | -0.46 | -1.18 | -96 | ▲ |
| (0.855, 3.799] | 82 | 49% (38-59) | -0.69 | -1.50 | -123 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 83 | 51% (40-61) | -0.91 | -1.53 | -127 |  |
| (0.918, 1.685] | 82 | 45% (35-56) | -1.09 | -1.77 | -145 |  |
| (1.685, 9.058] | 82 | 54% (43-64) | -0.03 | -0.87 | -71 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 83 | 45% (34-55) | -0.91 | -1.47 | -122 |  |
| (0.408, 0.624] | 82 | 60% (49-70) | -0.25 | -0.98 | -81 | ▲ |
| (0.624, 4.001] | 82 | 45% (35-56) | -0.89 | -1.71 | -140 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: stop 157, trail_stop 156, time_stop 41, eod 12

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 122 | 35% | 33% | 28% |
| (0.104, 0.166] | 122 | 45% | 47% | 4% |
| (0.166, 0.76] | 122 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
