# Scalp signal analysis (trail exits)

_419 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 419 | 46% (41-51) | -0.43 | -1.65 | -690 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 337 | -805 | -2.39 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 411 | -647 | -1.57 | +44 |
| skip when SPY is down on the day | 197 | -401 | -2.04 | 222 | -289 | -1.30 | +401 |
| skip when SPY is below its VWAP | 185 | -385 | -2.08 | 234 | -306 | -1.31 | +385 |
| skip when SPY fell over the last 15 min | 137 | -241 | -1.76 | 282 | -450 | -1.59 | +241 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 103 | -137 | -1.33 | 316 | -554 | -1.75 | +137 |
| skip stock not beating SPY over 15 min | 66 | -151 | -2.28 | 353 | -540 | -1.53 | +151 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 335 | -424 | -1.27 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 334 | -415 | -1.24 | +275 |
| skip when the stop is inside normal noise (range > stop) | 74 | -40 | -0.53 | 345 | -651 | -1.89 | +40 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 75 | -29 | -0.38 | 344 | -662 | -1.92 | +29 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -484 | -2.99 | 257 | -207 | -0.80 | +484 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | -1.30 | -2.74 | -140 |  |
| 60-240 | 181 | 43% (36-50) | -1.01 | -2.04 | -369 |  |
| 240-375 | 105 | 43% (34-52) | -1.34 | -2.82 | -296 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 132 | 45% (37-54) | -0.72 | -1.64 | -217 |  |
| -0.2 to 0 | 65 | 45% (33-57) | -0.99 | -2.84 | -185 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 185 | 44% (37-51) | -0.79 | -2.08 | -385 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 140 | 44% (36-53) | -0.38 | -1.37 | -192 |  |
| (0.123, 0.368] | 139 | 53% (44-61) | -0.17 | -1.34 | -186 |  |
| (0.368, 5.591] | 140 | 41% (34-50) | -0.73 | -2.23 | -313 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 137 | 52% (44-60) | +0.20 | -0.86 | -118 |  |
| (0.142, 0.458] | 137 | 42% (34-51) | -0.95 | -2.31 | -316 |  |
| (0.458, 4.846] | 137 | 46% (38-54) | -0.28 | -1.55 | -213 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.465] | 140 | 47% (39-55) | -0.55 | -1.82 | -255 |  |
| (-0.465, 0.397] | 139 | 48% (40-56) | -0.07 | -1.10 | -153 |  |
| (0.397, 9.926] | 140 | 43% (35-51) | -0.66 | -2.02 | -283 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 140 | 44% (36-52) | -1.03 | -2.13 | -298 |  |
| (0.0578, 0.134] | 139 | 49% (41-57) | +0.18 | -0.98 | -136 |  |
| (0.134, 0.924] | 140 | 46% (38-54) | -0.43 | -1.84 | -257 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 140 | 46% (38-54) | -0.14 | -1.04 | -146 |  |
| (0.225, 0.352] | 139 | 48% (40-56) | -0.53 | -1.96 | -272 |  |
| (0.352, 2.663] | 140 | 44% (36-53) | -0.61 | -1.94 | -272 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 140 | 49% (40-57) | +0.08 | -1.13 | -159 |  |
| (2.38, 3.451] | 139 | 53% (44-61) | +0.09 | -1.17 | -163 |  |
| (3.451, 19.488] | 140 | 37% (30-45) | -1.44 | -2.64 | -369 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 140 | 48% (40-56) | -0.06 | -0.78 | -109 |  |
| (0.106, 0.171] | 139 | 48% (40-56) | -0.67 | -1.71 | -238 |  |
| (0.171, 0.76] | 140 | 42% (34-50) | -0.55 | -2.46 | -344 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 99 | 42% (33-52) | -1.34 | -2.09 | -207 |  |
| (-0.793, 0.658] | 96 | 58% (48-68) | +0.81 | +0.18 | +18 | ▲ |
| (0.658, 14.989] | 98 | 55% (45-65) | -0.26 | -0.98 | -96 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.557] | 100 | 50% (40-60) | -0.49 | -1.10 | -110 |  |
| (0.557, 0.897] | 101 | 55% (46-65) | -0.31 | -1.01 | -102 |  |
| (0.897, 3.799] | 99 | 49% (40-59) | -0.18 | -1.01 | -100 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 100 | 51% (41-61) | -0.70 | -1.32 | -132 |  |
| (0.923, 1.617] | 100 | 52% (42-62) | -0.19 | -0.85 | -85 |  |
| (1.617, 9.058] | 100 | 52% (42-62) | -0.10 | -0.94 | -94 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.402] | 100 | 48% (38-58) | -0.54 | -1.12 | -112 |  |
| (0.402, 0.635] | 100 | 58% (48-67) | -0.34 | -1.07 | -107 | ▲ |
| (0.635, 4.001] | 100 | 49% (39-59) | -0.11 | -0.93 | -93 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 184, stop 176, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 140 | 35% | 34% | 28% |
| (0.106, 0.171] | 139 | 44% | 49% | 3% |
| (0.171, 0.76] | 140 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
