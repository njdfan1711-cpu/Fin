# Scalp signal analysis (fixed exits)

_452 tagged trades, 62 trading days (2026-10-01 to 2026-12-29). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 452 | 42% (37-46) | +0.24 | -0.94 | -426 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +123 | +1.34 | 360 | -549 | -1.52 | -123 |
| skip first 30 min | 9 | -55 | -6.11 | 443 | -371 | -0.84 | +55 |
| skip when SPY is down on the day | 208 | -194 | -0.93 | 244 | -232 | -0.95 | +194 |
| skip when SPY is below its VWAP | 188 | -229 | -1.22 | 264 | -196 | -0.74 | +229 |
| skip when SPY fell over the last 15 min | 140 | -139 | -0.99 | 312 | -287 | -0.92 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 111 | -89 | -0.81 | 341 | -336 | -0.99 | +89 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 378 | -312 | -0.82 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 87 | -294 | -3.38 | 365 | -132 | -0.36 | +294 |
| skip volume spikes above 5x average | 88 | -201 | -2.29 | 364 | -224 | -0.62 | +201 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 375 | -400 | -1.07 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 83 | +7 | +0.08 | 369 | -433 | -1.17 | -7 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 172 | -380 | -2.21 | 280 | -46 | -0.16 | +380 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 55 | 42% (30-55) | +0.33 | -1.03 | -57 |  |
| 60-240 | 195 | 40% (33-47) | +0.04 | -0.96 | -188 |  |
| 240-375 | 110 | 31% (23-40) | -1.31 | -2.76 | -304 | ▼ |
| 375-390 | 92 | 58% (47-67) | +2.49 | +1.34 | +123 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 73 | 45% (34-57) | +0.77 | -0.96 | -70 |  |
| 0 to 0.2 | 98 | 42% (33-52) | +0.51 | -0.62 | -60 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 188 | 41% (35-49) | +0.06 | -1.22 | -229 |  |
| above VWAP | 264 | 42% (36-48) | +0.37 | -0.74 | -196 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 151 | 40% (33-48) | +0.03 | -0.88 | -133 |  |
| (0.115, 0.367] | 150 | 41% (33-49) | +0.03 | -1.16 | -175 |  |
| (0.367, 5.591] | 151 | 44% (36-52) | +0.67 | -0.78 | -118 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 148 | 47% (39-55) | +0.88 | -0.13 | -20 |  |
| (0.142, 0.461] | 147 | 38% (31-46) | -0.15 | -1.47 | -216 |  |
| (0.461, 4.846] | 148 | 42% (34-50) | +0.34 | -0.91 | -135 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.435] | 151 | 44% (37-52) | +0.60 | -0.69 | -105 |  |
| (-0.435, 0.391] | 150 | 42% (34-50) | +0.13 | -0.81 | -121 |  |
| (0.391, 9.926] | 151 | 38% (31-46) | -0.01 | -1.32 | -200 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 151 | 40% (32-48) | -0.25 | -1.32 | -199 |  |
| (0.0578, 0.134] | 150 | 44% (36-52) | +0.41 | -0.73 | -110 |  |
| (0.134, 0.924] | 151 | 41% (34-49) | +0.58 | -0.77 | -117 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.222] | 151 | 44% (37-52) | +0.41 | -0.49 | -73 |  |
| (0.222, 0.348] | 150 | 40% (33-48) | -0.01 | -1.33 | -199 |  |
| (0.348, 2.663] | 151 | 40% (33-48) | +0.33 | -1.01 | -153 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 151 | 40% (32-48) | +0.12 | -1.06 | -160 |  |
| (2.377, 3.31] | 150 | 51% (43-59) | +1.34 | +0.13 | +19 | ▲ |
| (3.31, 19.488] | 151 | 34% (27-42) | -0.73 | -1.89 | -285 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 151 | 46% (39-54) | +0.33 | -0.37 | -56 |  |
| (0.104, 0.167] | 150 | 38% (31-46) | -0.11 | -1.13 | -170 |  |
| (0.167, 0.76] | 151 | 40% (33-48) | +0.51 | -1.32 | -199 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.643] | 109 | 31% (23-40) | -1.03 | -1.80 | -196 | ▼ |
| (-0.643, 0.658] | 109 | 55% (46-64) | +1.69 | +1.07 | +117 | ▲ |
| (0.658, 14.989] | 108 | 44% (35-53) | +0.56 | -0.17 | -18 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.532] | 111 | 45% (36-54) | +0.09 | -0.52 | -58 |  |
| (0.532, 0.856] | 111 | 43% (34-53) | +0.37 | -0.32 | -35 |  |
| (0.856, 3.799] | 111 | 41% (32-50) | +0.57 | -0.26 | -29 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.874] | 111 | 42% (34-52) | +0.03 | -0.57 | -63 |  |
| (0.874, 1.512] | 111 | 46% (37-55) | +0.70 | +0.03 | +3 |  |
| (1.512, 9.058] | 111 | 41% (32-50) | +0.30 | -0.56 | -62 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 111 | 41% (33-51) | +0.11 | -0.48 | -53 |  |
| (0.383, 0.616] | 111 | 45% (36-54) | +0.24 | -0.47 | -52 |  |
| (0.616, 4.001] | 111 | 42% (34-52) | +0.68 | -0.15 | -17 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 219, target 121, time_stop 86, eod 26

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 151 | 38% | 18% | 38% |
| (0.104, 0.167] | 150 | 53% | 26% | 14% |
| (0.167, 0.76] | 151 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
