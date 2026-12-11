# Scalp signal analysis (trail exits)

_396 tagged trades, 51 trading days (2026-10-01 to 2026-12-11). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 396 | 46% (41-51) | -0.43 | -1.68 | -665 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 81 | +104 | +1.29 | 315 | -769 | -2.44 | -104 |
| skip first 30 min | 6 | -29 | -4.84 | 390 | -636 | -1.63 | +29 |
| skip when SPY is down on the day | 181 | -377 | -2.08 | 215 | -288 | -1.34 | +377 |
| skip when SPY is below its VWAP | 163 | -365 | -2.24 | 233 | -300 | -1.29 | +365 |
| skip when SPY fell over the last 15 min | 125 | -222 | -1.78 | 271 | -443 | -1.63 | +222 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 98 | -134 | -1.36 | 298 | -532 | -1.78 | +134 |
| skip stock not beating SPY over 15 min | 62 | -131 | -2.11 | 334 | -534 | -1.60 | +131 |
| skip afternoon entries (2:00-3:45 PM) | 81 | -274 | -3.39 | 315 | -391 | -1.24 | +274 |
| skip volume spikes above 5x average | 82 | -255 | -3.11 | 314 | -410 | -1.31 | +255 |
| skip when the stop is inside normal noise (range > stop) | 70 | -37 | -0.53 | 326 | -628 | -1.93 | +37 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 69 | -14 | -0.20 | 327 | -651 | -1.99 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -464 | -2.94 | 238 | -201 | -0.84 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 45 | 44% (31-59) | -0.89 | -2.39 | -108 |  |
| 60-240 | 169 | 43% (35-50) | -1.05 | -2.10 | -355 |  |
| 240-375 | 101 | 41% (32-50) | -1.52 | -3.04 | -307 |  |
| 375-390 | 81 | 59% (48-69) | +2.48 | +1.29 | +104 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 44% (36-53) | -0.77 | -1.71 | -200 |  |
| -0.2 to 0 | 64 | 45% (34-57) | -0.92 | -2.77 | -177 |  |
| 0 to 0.2 | 89 | 45% (35-55) | -0.22 | -1.38 | -123 |  |
| > 0.2 | 126 | 48% (39-56) | -0.02 | -1.31 | -165 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 163 | 42% (35-50) | -0.88 | -2.24 | -365 |  |
| above VWAP | 233 | 48% (42-54) | -0.11 | -1.29 | -300 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 132 | 45% (36-53) | -0.36 | -1.31 | -172 |  |
| (0.122, 0.372] | 132 | 52% (43-60) | -0.25 | -1.55 | -205 |  |
| (0.372, 5.591] | 132 | 41% (33-49) | -0.67 | -2.18 | -288 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 130 | 52% (44-61) | +0.31 | -0.77 | -100 |  |
| (0.146, 0.463] | 130 | 41% (33-49) | -1.14 | -2.56 | -332 |  |
| (0.463, 4.846] | 130 | 45% (37-54) | -0.28 | -1.57 | -204 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.506] | 132 | 48% (39-56) | -0.43 | -1.74 | -230 |  |
| (-0.506, 0.365] | 132 | 46% (38-55) | -0.27 | -1.32 | -174 |  |
| (0.365, 9.926] | 132 | 43% (35-52) | -0.59 | -1.97 | -261 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 132 | 43% (35-52) | -1.07 | -2.20 | -291 |  |
| (0.0571, 0.132] | 132 | 49% (41-58) | +0.19 | -0.97 | -128 |  |
| (0.132, 0.924] | 132 | 45% (36-53) | -0.40 | -1.87 | -247 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 132 | 45% (37-54) | -0.13 | -1.06 | -140 |  |
| (0.219, 0.353] | 132 | 48% (39-56) | -0.59 | -2.12 | -280 |  |
| (0.353, 2.663] | 132 | 44% (36-52) | -0.57 | -1.86 | -245 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 132 | 48% (40-57) | +0.08 | -1.16 | -153 |  |
| (2.381, 3.336] | 132 | 52% (43-60) | +0.02 | -1.26 | -167 |  |
| (3.336, 19.488] | 132 | 37% (29-46) | -1.40 | -2.62 | -346 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 132 | 48% (39-56) | -0.07 | -0.78 | -103 |  |
| (0.106, 0.171] | 132 | 47% (39-55) | -0.74 | -1.82 | -240 |  |
| (0.171, 0.76] | 132 | 42% (34-51) | -0.49 | -2.44 | -322 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.915] | 90 | 42% (33-53) | -1.30 | -2.06 | -186 |  |
| (-0.915, 0.62] | 90 | 58% (47-67) | +0.75 | +0.14 | +13 | ▲ |
| (0.62, 14.989] | 90 | 56% (45-65) | -0.23 | -0.96 | -87 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 93 | 48% (38-58) | -0.67 | -1.28 | -119 |  |
| (0.552, 0.897] | 93 | 56% (46-66) | -0.25 | -0.96 | -89 | ▲ |
| (0.897, 3.799] | 91 | 51% (40-61) | -0.06 | -0.86 | -78 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.925] | 93 | 53% (43-63) | -0.64 | -1.24 | -115 |  |
| (0.925, 1.644] | 92 | 49% (39-59) | -0.41 | -1.08 | -99 |  |
| (1.644, 9.058] | 92 | 53% (43-63) | +0.07 | -0.78 | -71 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 93 | 46% (36-56) | -0.75 | -1.32 | -123 |  |
| (0.408, 0.644] | 92 | 59% (48-68) | -0.33 | -1.06 | -98 | ▲ |
| (0.644, 4.001] | 92 | 50% (40-60) | +0.10 | -0.71 | -66 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 173, stop 165, time_stop 44, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 132 | 34% | 34% | 28% |
| (0.106, 0.171] | 132 | 45% | 47% | 4% |
| (0.171, 0.76] | 132 | 46% | 50% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
