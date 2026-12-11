# Scalp signal analysis (fixed exits)

_395 tagged trades, 51 trading days (2026-10-01 to 2026-12-11). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 395 | 40% (35-45) | +0.09 | -1.16 | -458 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 81 | +89 | +1.10 | 314 | -547 | -1.74 | -89 |
| skip first 30 min | 6 | -34 | -5.62 | 389 | -424 | -1.09 | +34 |
| skip when SPY is down on the day | 181 | -236 | -1.30 | 214 | -222 | -1.04 | +236 |
| skip when SPY is below its VWAP | 163 | -237 | -1.45 | 232 | -221 | -0.95 | +237 |
| skip when SPY fell over the last 15 min | 124 | -134 | -1.08 | 271 | -324 | -1.20 | +134 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 97 | -131 | -1.35 | 298 | -327 | -1.10 | +131 |
| skip stock not beating SPY over 15 min | 61 | -103 | -1.70 | 334 | -355 | -1.06 | +103 |
| skip afternoon entries (2:00-3:45 PM) | 81 | -279 | -3.44 | 314 | -179 | -0.57 | +279 |
| skip volume spikes above 5x average | 81 | -189 | -2.33 | 314 | -269 | -0.86 | +189 |
| skip when the stop is inside normal noise (range > stop) | 69 | -48 | -0.69 | 326 | -411 | -1.26 | +48 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 69 | -24 | -0.35 | 326 | -434 | -1.33 | +24 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -384 | -2.43 | 237 | -74 | -0.31 | +384 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 45 | 44% (31-59) | +0.92 | -0.58 | -26 |  |
| 60-240 | 168 | 38% (31-46) | -0.20 | -1.25 | -210 |  |
| 240-375 | 101 | 29% (21-38) | -1.56 | -3.08 | -311 | ▼ |
| 375-390 | 81 | 56% (45-66) | +2.29 | +1.10 | +89 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 37% (29-46) | -0.29 | -1.23 | -144 |  |
| -0.2 to 0 | 64 | 42% (31-54) | +0.42 | -1.44 | -92 |  |
| 0 to 0.2 | 89 | 42% (32-52) | +0.59 | -0.57 | -51 |  |
| > 0.2 | 125 | 41% (33-50) | -0.07 | -1.37 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 163 | 40% (33-48) | -0.10 | -1.45 | -237 |  |
| above VWAP | 232 | 40% (34-47) | +0.23 | -0.95 | -221 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 132 | 39% (31-48) | -0.04 | -1.05 | -138 |  |
| (0.123, 0.373] | 131 | 40% (32-49) | +0.05 | -1.19 | -155 |  |
| (0.373, 5.591] | 132 | 40% (32-49) | +0.26 | -1.25 | -165 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 130 | 48% (39-56) | +0.95 | -0.12 | -16 |  |
| (0.146, 0.463] | 129 | 36% (29-45) | -0.17 | -1.58 | -204 |  |
| (0.463, 4.846] | 130 | 38% (30-46) | -0.27 | -1.57 | -205 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.516] | 132 | 42% (34-51) | +0.30 | -1.01 | -133 |  |
| (-0.516, 0.367] | 131 | 37% (30-46) | -0.15 | -1.21 | -158 |  |
| (0.367, 9.926] | 132 | 40% (32-49) | +0.13 | -1.26 | -167 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 132 | 39% (31-47) | -0.37 | -1.50 | -198 |  |
| (0.0571, 0.133] | 131 | 44% (35-52) | +0.39 | -0.77 | -100 |  |
| (0.133, 0.924] | 132 | 38% (30-46) | +0.26 | -1.21 | -159 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 132 | 43% (35-52) | +0.39 | -0.54 | -71 |  |
| (0.219, 0.354] | 131 | 38% (30-47) | -0.18 | -1.72 | -225 |  |
| (0.354, 2.663] | 132 | 39% (31-47) | +0.06 | -1.23 | -162 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 132 | 39% (31-47) | +0.04 | -1.21 | -159 |  |
| (2.38, 3.334] | 131 | 47% (38-55) | +0.92 | -0.37 | -48 |  |
| (3.334, 19.488] | 132 | 35% (27-43) | -0.68 | -1.90 | -251 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 132 | 45% (36-53) | +0.30 | -0.41 | -54 |  |
| (0.106, 0.17] | 131 | 38% (30-47) | -0.13 | -1.21 | -159 |  |
| (0.17, 0.76] | 132 | 37% (29-46) | +0.11 | -1.85 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.918] | 90 | 29% (21-39) | -1.25 | -2.01 | -181 | ▼ |
| (-0.918, 0.622] | 89 | 51% (40-61) | +1.37 | +0.76 | +68 | ▲ |
| (0.622, 14.989] | 90 | 44% (35-55) | +0.55 | -0.18 | -16 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 92 | 42% (33-53) | +0.00 | -0.61 | -56 |  |
| (0.552, 0.892] | 92 | 43% (34-54) | +0.37 | -0.34 | -31 |  |
| (0.892, 3.799] | 92 | 37% (28-47) | +0.07 | -0.73 | -67 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 92 | 43% (34-54) | +0.29 | -0.32 | -29 |  |
| (0.923, 1.652] | 92 | 41% (32-52) | +0.26 | -0.41 | -38 |  |
| (1.652, 9.058] | 92 | 38% (29-48) | -0.10 | -0.95 | -87 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.407] | 92 | 38% (29-48) | -0.23 | -0.80 | -73 |  |
| (0.407, 0.644] | 92 | 46% (36-56) | +0.54 | -0.20 | -19 |  |
| (0.644, 4.001] | 92 | 39% (30-49) | +0.14 | -0.68 | -63 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 197, target 103, time_stop 73, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 132 | 39% | 18% | 38% |
| (0.106, 0.17] | 131 | 53% | 26% | 13% |
| (0.17, 0.76] | 132 | 58% | 34% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
