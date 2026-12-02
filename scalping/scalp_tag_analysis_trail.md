# Scalp signal analysis (trail exits)

_345 tagged trades, 43 trading days (2026-10-01 to 2026-12-01). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 345 | 44% (39-49) | -0.68 | -2.02 | -696 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | +17 | +0.28 | 282 | -714 | -2.53 | -17 |
| skip first 30 min | 5 | -22 | -4.48 | 340 | -674 | -1.98 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 188 | -366 | -1.95 | +330 |
| skip when SPY is below its VWAP | 143 | -339 | -2.37 | 202 | -357 | -1.77 | +339 |
| skip when SPY fell over the last 15 min | 113 | -211 | -1.87 | 232 | -485 | -2.09 | +211 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 85 | -232 | -2.73 | 260 | -464 | -1.78 | +232 |
| skip stock not beating SPY over 15 min | 54 | -131 | -2.42 | 291 | -566 | -1.94 | +131 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -265 | -3.58 | 271 | -431 | -1.59 | +265 |
| skip volume spikes above 5x average | 74 | -250 | -3.38 | 271 | -446 | -1.65 | +250 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 293 | -611 | -2.09 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 57 | -88 | -1.54 | 288 | -609 | -2.11 | +88 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -451 | -3.09 | 199 | -245 | -1.23 | +451 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 147 | 42% (34-50) | -1.10 | -2.21 | -325 |  |
| 240-375 | 93 | 40% (30-50) | -1.57 | -3.14 | -292 |  |
| 375-390 | 63 | 52% (40-64) | +1.63 | +0.28 | +17 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 76 | 37% (27-48) | -1.47 | -2.72 | -207 |  |
| > 0.2 | 112 | 46% (37-56) | -0.04 | -1.42 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (34-49) | -0.92 | -2.37 | -339 |  |
| above VWAP | 202 | 46% (39-52) | -0.52 | -1.77 | -357 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 115 | 41% (32-50) | -0.62 | -1.61 | -185 |  |
| (0.116, 0.369] | 115 | 53% (44-62) | -0.11 | -1.47 | -169 | ▲ |
| (0.369, 5.591] | 115 | 37% (29-47) | -1.32 | -2.97 | -342 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 114 | 50% (41-59) | +0.22 | -0.85 | -96 |  |
| (0.124, 0.444] | 113 | 43% (35-53) | -0.85 | -2.45 | -277 |  |
| (0.444, 4.846] | 113 | 39% (30-48) | -1.29 | -2.66 | -301 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.543] | 115 | 47% (38-56) | -0.57 | -1.94 | -223 |  |
| (-0.543, 0.339] | 115 | 45% (36-54) | -0.20 | -1.33 | -153 |  |
| (0.339, 9.926] | 115 | 39% (31-48) | -1.28 | -2.78 | -320 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 115 | 43% (34-52) | -1.07 | -2.26 | -260 |  |
| (0.0561, 0.127] | 116 | 49% (40-58) | +0.09 | -1.14 | -132 |  |
| (0.127, 0.924] | 114 | 39% (31-49) | -1.09 | -2.67 | -304 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 115 | 44% (36-53) | -0.18 | -1.16 | -133 |  |
| (0.223, 0.351] | 115 | 48% (39-57) | -0.53 | -2.12 | -244 |  |
| (0.351, 2.663] | 115 | 39% (31-48) | -1.34 | -2.78 | -320 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 115 | 44% (36-53) | -0.55 | -1.85 | -213 |  |
| (2.395, 3.61] | 115 | 51% (42-60) | +0.57 | -0.80 | -92 |  |
| (3.61, 19.488] | 115 | 36% (27-45) | -2.08 | -3.40 | -391 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 115 | 46% (37-55) | -0.14 | -0.87 | -100 |  |
| (0.105, 0.167] | 115 | 46% (37-55) | -0.82 | -1.96 | -225 |  |
| (0.167, 0.76] | 115 | 39% (31-48) | -1.10 | -3.23 | -371 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.817] | 73 | 45% (34-57) | -1.21 | -2.00 | -146 |  |
| (-0.817, 0.681] | 73 | 52% (41-63) | -0.13 | -0.70 | -51 |  |
| (0.681, 14.989] | 73 | 53% (42-64) | -0.53 | -1.28 | -93 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 76 | 47% (37-58) | -0.79 | -1.39 | -106 |  |
| (0.552, 0.884] | 75 | 56% (45-67) | -0.33 | -1.06 | -80 | ▲ |
| (0.884, 3.799] | 75 | 47% (36-58) | -0.95 | -1.76 | -132 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.896] | 76 | 50% (39-61) | -1.01 | -1.63 | -124 |  |
| (0.896, 1.624] | 75 | 48% (37-59) | -0.77 | -1.45 | -109 |  |
| (1.624, 9.058] | 75 | 52% (41-63) | -0.29 | -1.13 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 76 | 45% (34-56) | -0.89 | -1.47 | -111 |  |
| (0.408, 0.624] | 75 | 61% (50-72) | -0.09 | -0.82 | -61 | ▲ |
| (0.624, 4.001] | 75 | 44% (33-55) | -1.09 | -1.92 | -144 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 44%
- Exit mix: stop 150, trail_stop 148, time_stop 37, eod 10

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 115 | 36% | 33% | 27% |
| (0.105, 0.167] | 115 | 45% | 48% | 3% |
| (0.167, 0.76] | 115 | 50% | 48% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
