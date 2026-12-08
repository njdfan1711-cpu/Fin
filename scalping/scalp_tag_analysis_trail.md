# Scalp signal analysis (trail exits)

_375 tagged trades, 48 trading days (2026-10-01 to 2026-12-08). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 375 | 44% (39-49) | -0.70 | -1.99 | -745 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +22 | +0.31 | 303 | -767 | -2.53 | -22 |
| skip first 30 min | 5 | -22 | -4.48 | 370 | -722 | -1.95 | +22 |
| skip when SPY is down on the day | 174 | -380 | -2.18 | 201 | -365 | -1.82 | +380 |
| skip when SPY is below its VWAP | 156 | -370 | -2.37 | 219 | -375 | -1.71 | +370 |
| skip when SPY fell over the last 15 min | 121 | -224 | -1.85 | 254 | -521 | -2.05 | +224 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 93 | -242 | -2.61 | 282 | -502 | -1.78 | +242 |
| skip stock not beating SPY over 15 min | 60 | -137 | -2.29 | 315 | -608 | -1.93 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 77 | -276 | -3.59 | 298 | -468 | -1.57 | +276 |
| skip volume spikes above 5x average | 79 | -254 | -3.22 | 296 | -491 | -1.66 | +254 |
| skip when the stop is inside normal noise (range > stop) | 57 | -98 | -1.73 | 318 | -647 | -2.03 | +98 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.70%) | 64 | -104 | -1.63 | 311 | -640 | -2.06 | +104 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 154 | -479 | -3.11 | 221 | -266 | -1.20 | +479 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 164 | 42% (35-50) | -1.14 | -2.21 | -362 |  |
| 240-375 | 97 | 39% (30-49) | -1.65 | -3.18 | -309 |  |
| 375-390 | 72 | 54% (43-65) | +1.56 | +0.31 | +22 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 44% (35-53) | -0.78 | -1.72 | -196 |  |
| -0.2 to 0 | 60 | 43% (32-56) | -1.13 | -3.06 | -184 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 120 | 48% (39-56) | -0.01 | -1.35 | -162 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 156 | 41% (34-49) | -0.98 | -2.37 | -370 |  |
| above VWAP | 219 | 46% (40-53) | -0.51 | -1.71 | -375 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.119] | 125 | 42% (34-51) | -0.54 | -1.50 | -188 |  |
| (0.119, 0.37] | 125 | 51% (43-60) | -0.32 | -1.66 | -208 |  |
| (0.37, 5.591] | 125 | 38% (30-47) | -1.25 | -2.79 | -349 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 124 | 52% (44-61) | +0.37 | -0.67 | -83 |  |
| (0.135, 0.446] | 123 | 41% (33-50) | -1.11 | -2.62 | -322 |  |
| (0.446, 4.846] | 123 | 39% (31-48) | -1.26 | -2.59 | -318 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.573] | 125 | 48% (39-57) | -0.42 | -1.74 | -217 |  |
| (-0.573, 0.287] | 125 | 42% (34-51) | -0.52 | -1.62 | -203 |  |
| (0.287, 9.926] | 125 | 42% (33-50) | -1.17 | -2.60 | -325 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 125 | 43% (35-52) | -1.09 | -2.24 | -279 |  |
| (0.0561, 0.127] | 126 | 47% (38-56) | -0.17 | -1.36 | -172 |  |
| (0.127, 0.924] | 124 | 42% (34-51) | -0.86 | -2.37 | -294 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 125 | 44% (36-53) | -0.26 | -1.21 | -151 |  |
| (0.218, 0.347] | 125 | 48% (39-57) | -0.53 | -1.98 | -247 |  |
| (0.347, 2.663] | 125 | 40% (32-49) | -1.33 | -2.77 | -347 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.412] | 125 | 45% (36-54) | -0.60 | -1.93 | -241 |  |
| (2.412, 3.448] | 125 | 51% (43-60) | +0.03 | -1.23 | -154 |  |
| (3.448, 19.488] | 125 | 36% (28-45) | -1.54 | -2.80 | -350 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 125 | 46% (37-54) | -0.24 | -0.95 | -119 |  |
| (0.104, 0.167] | 125 | 46% (38-55) | -0.88 | -2.00 | -249 |  |
| (0.167, 0.76] | 125 | 40% (32-49) | -0.99 | -3.01 | -376 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.915] | 83 | 42% (32-53) | -1.36 | -2.13 | -177 |  |
| (-0.915, 0.664] | 83 | 53% (42-63) | -0.09 | -0.68 | -56 |  |
| (0.664, 14.989] | 83 | 54% (44-65) | -0.55 | -1.28 | -106 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.545] | 86 | 47% (36-57) | -0.85 | -1.46 | -125 |  |
| (0.545, 0.856] | 85 | 55% (45-65) | -0.41 | -1.13 | -96 | ▲ |
| (0.856, 3.799] | 85 | 47% (37-58) | -0.90 | -1.70 | -144 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.94] | 86 | 50% (40-60) | -0.99 | -1.61 | -138 |  |
| (0.94, 1.706] | 85 | 47% (37-58) | -0.97 | -1.65 | -140 |  |
| (1.706, 9.058] | 85 | 52% (41-62) | -0.20 | -1.03 | -88 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 86 | 45% (35-56) | -0.90 | -1.49 | -128 |  |
| (0.398, 0.618] | 85 | 59% (48-69) | -0.31 | -1.04 | -88 | ▲ |
| (0.618, 4.001] | 85 | 45% (35-55) | -0.95 | -1.76 | -150 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: stop 161, trail_stop 160, time_stop 41, eod 13

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 125 | 35% | 34% | 27% |
| (0.104, 0.167] | 125 | 46% | 46% | 4% |
| (0.167, 0.76] | 125 | 48% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
