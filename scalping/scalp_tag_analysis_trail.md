# Scalp signal analysis (trail exits)

_395 tagged trades, 51 trading days (2026-10-01 to 2026-12-11). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 395 | 46% (41-51) | -0.44 | -1.69 | -669 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 81 | +104 | +1.29 | 314 | -774 | -2.46 | -104 |
| skip first 30 min | 6 | -29 | -4.84 | 389 | -640 | -1.65 | +29 |
| skip when SPY is down on the day | 181 | -377 | -2.08 | 214 | -292 | -1.37 | +377 |
| skip when SPY is below its VWAP | 163 | -365 | -2.24 | 232 | -304 | -1.31 | +365 |
| skip when SPY fell over the last 15 min | 125 | -222 | -1.78 | 270 | -447 | -1.66 | +222 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 97 | -138 | -1.42 | 298 | -532 | -1.78 | +138 |
| skip stock not beating SPY over 15 min | 61 | -135 | -2.22 | 334 | -534 | -1.60 | +135 |
| skip afternoon entries (2:00-3:45 PM) | 81 | -274 | -3.39 | 314 | -395 | -1.26 | +274 |
| skip volume spikes above 5x average | 81 | -259 | -3.20 | 314 | -410 | -1.31 | +259 |
| skip when the stop is inside normal noise (range > stop) | 69 | -41 | -0.60 | 326 | -628 | -1.93 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 69 | -14 | -0.20 | 326 | -655 | -2.01 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -464 | -2.94 | 237 | -205 | -0.87 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 45 | 44% (31-59) | -0.89 | -2.39 | -108 |  |
| 60-240 | 168 | 42% (35-50) | -1.09 | -2.14 | -359 |  |
| 240-375 | 101 | 41% (32-50) | -1.52 | -3.04 | -307 |  |
| 375-390 | 81 | 59% (48-69) | +2.48 | +1.29 | +104 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 44% (36-53) | -0.77 | -1.71 | -200 |  |
| -0.2 to 0 | 64 | 45% (34-57) | -0.92 | -2.77 | -177 |  |
| 0 to 0.2 | 89 | 45% (35-55) | -0.22 | -1.38 | -123 |  |
| > 0.2 | 125 | 47% (39-56) | -0.05 | -1.36 | -170 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 163 | 42% (35-50) | -0.88 | -2.24 | -365 |  |
| above VWAP | 232 | 48% (42-54) | -0.13 | -1.31 | -304 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 132 | 44% (36-52) | -0.33 | -1.34 | -177 |  |
| (0.123, 0.373] | 131 | 52% (43-60) | -0.32 | -1.56 | -205 |  |
| (0.373, 5.591] | 132 | 41% (33-49) | -0.67 | -2.18 | -288 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 130 | 52% (44-61) | +0.31 | -0.77 | -100 |  |
| (0.146, 0.463] | 129 | 41% (33-50) | -1.10 | -2.51 | -324 |  |
| (0.463, 4.846] | 130 | 45% (36-53) | -0.37 | -1.67 | -217 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.516] | 132 | 48% (39-56) | -0.43 | -1.74 | -230 |  |
| (-0.516, 0.367] | 131 | 46% (38-54) | -0.31 | -1.36 | -179 |  |
| (0.367, 9.926] | 132 | 43% (35-52) | -0.59 | -1.97 | -261 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 132 | 43% (35-52) | -1.07 | -2.20 | -291 |  |
| (0.0571, 0.133] | 131 | 49% (40-57) | +0.15 | -1.01 | -132 |  |
| (0.133, 0.924] | 132 | 45% (36-53) | -0.40 | -1.87 | -247 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 132 | 45% (37-54) | -0.13 | -1.06 | -140 |  |
| (0.219, 0.354] | 131 | 47% (39-56) | -0.63 | -2.17 | -285 |  |
| (0.354, 2.663] | 132 | 44% (36-52) | -0.57 | -1.86 | -245 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 132 | 48% (40-57) | +0.08 | -1.16 | -153 |  |
| (2.38, 3.334] | 131 | 51% (43-60) | +0.01 | -1.29 | -168 |  |
| (3.334, 19.488] | 132 | 37% (29-46) | -1.42 | -2.64 | -348 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 132 | 48% (39-56) | -0.07 | -0.78 | -103 |  |
| (0.106, 0.17] | 131 | 47% (39-56) | -0.70 | -1.78 | -233 |  |
| (0.17, 0.76] | 132 | 42% (34-50) | -0.57 | -2.53 | -333 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.918] | 90 | 42% (33-53) | -1.30 | -2.06 | -186 |  |
| (-0.918, 0.622] | 89 | 57% (47-67) | +0.70 | +0.09 | +8 | ▲ |
| (0.622, 14.989] | 90 | 56% (45-65) | -0.23 | -0.96 | -87 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 92 | 49% (39-59) | -0.61 | -1.22 | -112 |  |
| (0.552, 0.892] | 92 | 57% (46-66) | -0.20 | -0.90 | -83 | ▲ |
| (0.892, 3.799] | 92 | 49% (39-59) | -0.23 | -1.04 | -96 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 92 | 52% (42-62) | -0.67 | -1.27 | -117 |  |
| (0.923, 1.652] | 92 | 49% (39-59) | -0.44 | -1.11 | -102 |  |
| (1.652, 9.058] | 92 | 53% (43-63) | +0.07 | -0.78 | -71 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.407] | 92 | 47% (37-57) | -0.69 | -1.26 | -116 |  |
| (0.407, 0.644] | 92 | 58% (47-67) | -0.45 | -1.18 | -109 | ▲ |
| (0.644, 4.001] | 92 | 50% (40-60) | +0.10 | -0.71 | -66 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 172, stop 165, time_stop 44, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 132 | 34% | 34% | 28% |
| (0.106, 0.17] | 131 | 44% | 47% | 4% |
| (0.17, 0.76] | 132 | 47% | 49% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
