# Scalp signal analysis (trail exits)

_361 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 361 | 44% (39-49) | -0.67 | -1.97 | -712 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +24 | +0.36 | 294 | -737 | -2.51 | -24 |
| skip first 30 min | 5 | -22 | -4.48 | 356 | -690 | -1.94 | +22 |
| skip when SPY is down on the day | 160 | -347 | -2.17 | 201 | -365 | -1.82 | +347 |
| skip when SPY is below its VWAP | 145 | -345 | -2.38 | 216 | -367 | -1.70 | +345 |
| skip when SPY fell over the last 15 min | 118 | -204 | -1.73 | 243 | -509 | -2.09 | +204 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 89 | -240 | -2.69 | 272 | -473 | -1.74 | +240 |
| skip stock not beating SPY over 15 min | 57 | -130 | -2.29 | 304 | -582 | -1.91 | +130 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -270 | -3.55 | 285 | -443 | -1.55 | +270 |
| skip volume spikes above 5x average | 76 | -244 | -3.21 | 285 | -468 | -1.64 | +244 |
| skip when the stop is inside normal noise (range > stop) | 54 | -79 | -1.46 | 307 | -634 | -2.06 | +79 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 61 | -84 | -1.38 | 300 | -628 | -2.09 | +84 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 150 | -458 | -3.05 | 211 | -255 | -1.21 | +458 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 157 | 42% (35-50) | -1.11 | -2.19 | -343 |  |
| 240-375 | 95 | 40% (31-50) | -1.57 | -3.12 | -297 |  |
| 375-390 | 67 | 55% (43-67) | +1.67 | +0.36 | +24 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 101 | 46% (36-55) | -0.61 | -1.57 | -159 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 145 | 41% (34-50) | -0.94 | -2.38 | -345 |  |
| above VWAP | 216 | 46% (40-53) | -0.49 | -1.70 | -367 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 121 | 42% (34-51) | -0.55 | -1.52 | -184 |  |
| (0.117, 0.367] | 120 | 52% (43-60) | -0.21 | -1.55 | -186 |  |
| (0.367, 5.591] | 120 | 39% (31-48) | -1.25 | -2.86 | -343 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 119 | 51% (42-60) | +0.31 | -0.74 | -88 |  |
| (0.124, 0.444] | 118 | 43% (35-52) | -0.94 | -2.48 | -293 |  |
| (0.444, 4.846] | 119 | 39% (31-48) | -1.24 | -2.60 | -309 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.555] | 121 | 48% (39-57) | -0.51 | -1.83 | -222 |  |
| (-0.555, 0.285] | 120 | 43% (35-52) | -0.39 | -1.51 | -181 |  |
| (0.285, 9.926] | 120 | 42% (33-51) | -1.11 | -2.58 | -309 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 121 | 43% (35-52) | -1.09 | -2.25 | -272 |  |
| (0.0561, 0.128] | 120 | 48% (40-57) | +0.01 | -1.21 | -145 |  |
| (0.128, 0.924] | 120 | 42% (33-51) | -0.93 | -2.47 | -296 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 121 | 45% (36-54) | -0.19 | -1.15 | -139 |  |
| (0.221, 0.35] | 120 | 48% (39-56) | -0.62 | -2.16 | -259 |  |
| (0.35, 2.663] | 120 | 41% (32-50) | -1.21 | -2.61 | -314 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.397] | 121 | 45% (36-54) | -0.57 | -1.84 | -222 |  |
| (2.397, 3.502] | 120 | 52% (44-61) | +0.62 | -0.74 | -89 |  |
| (3.502, 19.488] | 120 | 36% (28-45) | -2.06 | -3.34 | -401 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 121 | 45% (37-54) | -0.22 | -0.93 | -112 |  |
| (0.104, 0.166] | 121 | 47% (38-56) | -0.77 | -1.87 | -226 |  |
| (0.166, 0.76] | 119 | 40% (32-49) | -1.02 | -3.14 | -374 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 80 | 42% (32-53) | -1.46 | -2.24 | -180 |  |
| (-0.793, 0.696] | 77 | 53% (42-64) | -0.03 | -0.62 | -47 |  |
| (0.696, 14.989] | 78 | 56% (45-67) | -0.30 | -1.02 | -80 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.542] | 81 | 47% (36-58) | -0.78 | -1.39 | -112 |  |
| (0.542, 0.851] | 80 | 55% (44-65) | -0.58 | -1.30 | -104 |  |
| (0.851, 3.799] | 81 | 49% (39-60) | -0.65 | -1.44 | -117 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.893] | 81 | 49% (39-60) | -1.06 | -1.67 | -135 |  |
| (0.893, 1.661] | 80 | 48% (37-58) | -0.82 | -1.50 | -120 |  |
| (1.661, 9.058] | 81 | 54% (44-65) | -0.14 | -0.97 | -78 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 81 | 46% (35-56) | -0.79 | -1.37 | -111 |  |
| (0.408, 0.622] | 80 | 60% (49-70) | -0.24 | -0.96 | -77 | ▲ |
| (0.622, 4.001] | 81 | 46% (35-56) | -0.97 | -1.80 | -146 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 155, stop 155, time_stop 40, eod 11

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 121 | 36% | 33% | 27% |
| (0.104, 0.166] | 121 | 45% | 47% | 4% |
| (0.166, 0.76] | 119 | 49% | 49% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
