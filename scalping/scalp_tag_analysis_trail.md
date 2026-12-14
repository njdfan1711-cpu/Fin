# Scalp signal analysis (trail exits)

_402 tagged trades, 52 trading days (2026-10-01 to 2026-12-14). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 402 | 46% (41-51) | -0.43 | -1.67 | -672 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 320 | -786 | -2.46 | -114 |
| skip first 30 min | 6 | -29 | -4.84 | 396 | -643 | -1.62 | +29 |
| skip when SPY is down on the day | 181 | -377 | -2.08 | 221 | -295 | -1.33 | +377 |
| skip when SPY is below its VWAP | 168 | -366 | -2.18 | 234 | -306 | -1.31 | +366 |
| skip when SPY fell over the last 15 min | 129 | -224 | -1.74 | 273 | -448 | -1.64 | +224 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 99 | -140 | -1.41 | 303 | -532 | -1.76 | +140 |
| skip stock not beating SPY over 15 min | 63 | -138 | -2.19 | 339 | -534 | -1.57 | +138 |
| skip afternoon entries (2:00-3:45 PM) | 83 | -272 | -3.28 | 319 | -400 | -1.25 | +272 |
| skip volume spikes above 5x average | 83 | -260 | -3.14 | 319 | -411 | -1.29 | +260 |
| skip when the stop is inside normal noise (range > stop) | 71 | -27 | -0.38 | 331 | -645 | -1.95 | +27 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 71 | -11 | -0.15 | 331 | -661 | -2.00 | +11 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 159 | -471 | -2.96 | 243 | -201 | -0.83 | +471 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 46 | 43% (30-58) | -0.99 | -2.46 | -113 |  |
| 60-240 | 171 | 42% (35-50) | -1.11 | -2.15 | -368 |  |
| 240-375 | 103 | 42% (33-51) | -1.46 | -2.96 | -304 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 44% (36-53) | -0.77 | -1.71 | -200 |  |
| -0.2 to 0 | 64 | 45% (34-57) | -0.92 | -2.77 | -177 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 130 | 48% (40-57) | +0.05 | -1.22 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 168 | 43% (36-50) | -0.84 | -2.18 | -366 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 134 | 45% (37-53) | -0.39 | -1.33 | -178 |  |
| (0.122, 0.369] | 134 | 52% (44-61) | -0.16 | -1.41 | -189 |  |
| (0.369, 5.591] | 134 | 40% (32-49) | -0.75 | -2.28 | -305 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.139] | 132 | 52% (44-61) | +0.27 | -0.73 | -97 |  |
| (0.139, 0.46] | 132 | 41% (33-49) | -1.10 | -2.55 | -337 |  |
| (0.46, 4.846] | 132 | 45% (37-54) | -0.30 | -1.58 | -209 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.486] | 134 | 48% (39-56) | -0.46 | -1.76 | -236 |  |
| (-0.486, 0.384] | 134 | 47% (39-55) | -0.19 | -1.24 | -166 |  |
| (0.384, 9.926] | 134 | 43% (34-51) | -0.64 | -2.01 | -270 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 134 | 43% (34-51) | -1.14 | -2.27 | -304 |  |
| (0.0576, 0.132] | 134 | 50% (42-58) | +0.21 | -0.93 | -124 |  |
| (0.132, 0.924] | 134 | 45% (37-53) | -0.36 | -1.82 | -244 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 134 | 46% (37-54) | -0.09 | -1.02 | -136 |  |
| (0.219, 0.351] | 134 | 49% (40-57) | -0.55 | -2.01 | -269 |  |
| (0.351, 2.663] | 134 | 43% (35-52) | -0.65 | -1.99 | -267 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.386] | 134 | 49% (40-57) | +0.05 | -1.18 | -159 |  |
| (2.386, 3.436] | 134 | 52% (44-61) | +0.08 | -1.19 | -159 |  |
| (3.436, 19.488] | 134 | 37% (29-45) | -1.43 | -2.64 | -354 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 134 | 48% (39-56) | -0.10 | -0.81 | -108 |  |
| (0.106, 0.171] | 134 | 47% (39-55) | -0.75 | -1.82 | -244 |  |
| (0.171, 0.76] | 134 | 43% (34-51) | -0.44 | -2.38 | -319 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 92 | 42% (33-53) | -1.32 | -2.07 | -191 |  |
| (-0.912, 0.629] | 92 | 58% (47-67) | +0.70 | +0.09 | +8 | ▲ |
| (0.629, 14.989] | 92 | 55% (45-65) | -0.18 | -0.91 | -84 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 95 | 48% (39-58) | -0.70 | -1.31 | -124 |  |
| (0.552, 0.897] | 95 | 56% (46-65) | -0.28 | -0.99 | -94 |  |
| (0.897, 3.799] | 93 | 51% (41-60) | -0.01 | -0.81 | -75 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 95 | 51% (41-60) | -0.82 | -1.43 | -136 |  |
| (0.918, 1.613] | 94 | 52% (42-62) | -0.12 | -0.78 | -73 |  |
| (1.613, 9.058] | 94 | 52% (42-62) | -0.05 | -0.90 | -84 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 95 | 46% (37-56) | -0.73 | -1.31 | -125 |  |
| (0.397, 0.628] | 94 | 60% (49-69) | -0.23 | -0.95 | -89 | ▲ |
| (0.628, 4.001] | 94 | 49% (39-59) | -0.03 | -0.84 | -79 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 175, stop 168, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 134 | 34% | 34% | 28% |
| (0.106, 0.171] | 134 | 45% | 47% | 4% |
| (0.171, 0.76] | 134 | 46% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
