# Scalp signal analysis (fixed exits)

_366 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 366 | 39% (34-44) | -0.07 | -1.36 | -499 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 69 | +20 | +0.29 | 297 | -518 | -1.75 | -20 |
| skip first 30 min | 5 | -27 | -5.42 | 361 | -472 | -1.31 | +27 |
| skip when SPY is down on the day | 165 | -219 | -1.33 | 201 | -279 | -1.39 | +219 |
| skip when SPY is below its VWAP | 148 | -211 | -1.43 | 218 | -288 | -1.32 | +211 |
| skip when SPY fell over the last 15 min | 119 | -123 | -1.03 | 247 | -376 | -1.52 | +123 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 90 | -203 | -2.26 | 276 | -296 | -1.07 | +203 |
| skip stock not beating SPY over 15 min | 58 | -100 | -1.73 | 308 | -398 | -1.29 | +100 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -251 | -3.30 | 290 | -248 | -0.85 | +251 |
| skip volume spikes above 5x average | 77 | -179 | -2.32 | 289 | -320 | -1.11 | +179 |
| skip when the stop is inside normal noise (range > stop) | 56 | -56 | -1.00 | 310 | -443 | -1.43 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 62 | -51 | -0.82 | 304 | -448 | -1.47 | +51 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -388 | -2.57 | 215 | -111 | -0.52 | +388 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 159 | 37% (30-45) | -0.36 | -1.43 | -228 |  |
| 240-375 | 96 | 30% (22-40) | -1.41 | -2.95 | -283 |  |
| 375-390 | 69 | 51% (39-62) | +1.57 | +0.29 | +20 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 106 | 37% (28-46) | -0.25 | -1.21 | -128 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 148 | 41% (33-49) | -0.00 | -1.43 | -211 |  |
| above VWAP | 218 | 38% (32-45) | -0.11 | -1.32 | -288 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.119] | 122 | 38% (30-47) | -0.28 | -1.25 | -153 |  |
| (0.119, 0.367] | 122 | 41% (33-50) | +0.17 | -1.15 | -140 |  |
| (0.367, 5.591] | 122 | 39% (30-47) | -0.10 | -1.69 | -206 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.133] | 121 | 48% (39-57) | +1.04 | -0.01 | -1 | ▲ |
| (0.133, 0.446] | 120 | 38% (29-46) | -0.17 | -1.71 | -205 |  |
| (0.446, 4.846] | 120 | 33% (26-42) | -0.87 | -2.22 | -266 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.564] | 122 | 43% (34-51) | +0.23 | -1.09 | -133 |  |
| (-0.564, 0.285] | 122 | 37% (29-46) | -0.07 | -1.19 | -145 |  |
| (0.285, 9.926] | 122 | 38% (30-47) | -0.36 | -1.80 | -220 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 122 | 39% (30-47) | -0.44 | -1.60 | -195 |  |
| (0.0561, 0.127] | 122 | 42% (33-51) | +0.19 | -1.02 | -124 |  |
| (0.127, 0.924] | 122 | 37% (29-46) | +0.05 | -1.47 | -180 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 122 | 42% (33-51) | +0.19 | -0.76 | -93 |  |
| (0.221, 0.349] | 122 | 39% (31-48) | -0.07 | -1.54 | -187 |  |
| (0.349, 2.663] | 122 | 36% (28-45) | -0.33 | -1.79 | -219 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.402] | 122 | 36% (28-45) | -0.28 | -1.55 | -189 |  |
| (2.402, 3.502] | 122 | 48% (39-56) | +0.98 | -0.37 | -45 |  |
| (3.502, 19.488] | 122 | 34% (26-42) | -0.90 | -2.17 | -265 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 122 | 42% (33-51) | -0.02 | -0.73 | -89 |  |
| (0.104, 0.166] | 122 | 38% (30-47) | -0.25 | -1.33 | -163 |  |
| (0.166, 0.76] | 122 | 38% (30-47) | +0.06 | -2.03 | -247 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.887] | 80 | 29% (20-39) | -1.36 | -2.15 | -172 |  |
| (-0.887, 0.681] | 80 | 48% (37-58) | +0.86 | +0.27 | +22 |  |
| (0.681, 14.989] | 80 | 44% (33-55) | +0.47 | -0.25 | -20 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.541] | 83 | 40% (30-51) | -0.32 | -0.92 | -76 |  |
| (0.541, 0.855] | 82 | 41% (31-52) | -0.03 | -0.75 | -61 |  |
| (0.855, 3.799] | 82 | 38% (28-49) | +0.11 | -0.70 | -58 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 83 | 41% (31-52) | +0.04 | -0.58 | -48 |  |
| (0.918, 1.685] | 82 | 39% (29-50) | -0.21 | -0.88 | -73 |  |
| (1.685, 9.058] | 82 | 39% (29-50) | -0.07 | -0.91 | -74 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 83 | 36% (27-47) | -0.55 | -1.11 | -93 |  |
| (0.408, 0.624] | 82 | 48% (37-58) | +0.75 | +0.01 | +1 |  |
| (0.624, 4.001] | 82 | 35% (26-46) | -0.44 | -1.26 | -103 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 186, target 92, time_stop 69, eod 19

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 122 | 40% | 17% | 38% |
| (0.104, 0.166] | 122 | 55% | 25% | 12% |
| (0.166, 0.76] | 122 | 57% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
