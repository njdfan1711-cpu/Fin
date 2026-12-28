# Scalp signal analysis (fixed exits)

_451 tagged trades, 61 trading days (2026-10-01 to 2026-12-28). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 451 | 41% (37-46) | +0.23 | -0.95 | -430 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +123 | +1.34 | 359 | -553 | -1.54 | -123 |
| skip first 30 min | 9 | -55 | -6.11 | 442 | -375 | -0.85 | +55 |
| skip when SPY is down on the day | 207 | -198 | -0.96 | 244 | -232 | -0.95 | +198 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 264 | -196 | -0.74 | +233 |
| skip when SPY fell over the last 15 min | 139 | -143 | -1.03 | 312 | -287 | -0.92 | +143 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 111 | -89 | -0.81 | 340 | -340 | -1.00 | +89 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 377 | -316 | -0.84 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 87 | -294 | -3.38 | 364 | -136 | -0.37 | +294 |
| skip volume spikes above 5x average | 88 | -201 | -2.29 | 363 | -229 | -0.63 | +201 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 374 | -404 | -1.08 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 83 | +7 | +0.08 | 368 | -437 | -1.19 | -7 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 172 | -380 | -2.21 | 279 | -50 | -0.18 | +380 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 54 | 41% (29-54) | +0.26 | -1.13 | -61 |  |
| 60-240 | 195 | 40% (33-47) | +0.04 | -0.96 | -188 |  |
| 240-375 | 110 | 31% (23-40) | -1.31 | -2.76 | -304 | ▼ |
| 375-390 | 92 | 58% (47-67) | +2.49 | +1.34 | +123 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 72 | 44% (34-56) | +0.72 | -1.03 | -74 |  |
| 0 to 0.2 | 98 | 42% (33-52) | +0.51 | -0.62 | -60 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 264 | 42% (36-48) | +0.37 | -0.74 | -196 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 151 | 40% (33-48) | +0.03 | -0.88 | -133 |  |
| (0.115, 0.366] | 150 | 41% (33-49) | +0.03 | -1.16 | -175 |  |
| (0.366, 5.591] | 150 | 43% (36-51) | +0.64 | -0.82 | -123 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 148 | 47% (39-55) | +0.87 | -0.15 | -22 |  |
| (0.143, 0.462] | 147 | 38% (31-46) | -0.11 | -1.42 | -209 |  |
| (0.462, 4.846] | 147 | 41% (34-50) | +0.28 | -0.97 | -143 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.436] | 151 | 44% (37-52) | +0.60 | -0.69 | -105 |  |
| (-0.436, 0.394] | 150 | 42% (34-50) | +0.17 | -0.77 | -116 |  |
| (0.394, 9.926] | 150 | 38% (31-46) | -0.07 | -1.40 | -209 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 151 | 40% (32-48) | -0.25 | -1.32 | -199 |  |
| (0.0578, 0.134] | 150 | 44% (36-52) | +0.45 | -0.70 | -104 |  |
| (0.134, 0.924] | 150 | 41% (33-49) | +0.52 | -0.84 | -127 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 151 | 44% (37-52) | +0.41 | -0.49 | -73 |  |
| (0.221, 0.346] | 150 | 40% (33-48) | -0.01 | -1.33 | -199 |  |
| (0.346, 2.663] | 150 | 40% (33-48) | +0.30 | -1.05 | -157 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 151 | 40% (32-48) | +0.11 | -1.08 | -163 |  |
| (2.378, 3.31] | 150 | 51% (43-59) | +1.30 | +0.08 | +12 | ▲ |
| (3.31, 19.488] | 150 | 34% (27-42) | -0.70 | -1.86 | -279 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 151 | 46% (39-54) | +0.33 | -0.37 | -56 |  |
| (0.104, 0.167] | 150 | 38% (31-46) | -0.08 | -1.10 | -165 |  |
| (0.167, 0.76] | 150 | 40% (33-48) | +0.45 | -1.39 | -208 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 109 | 31% (23-40) | -1.03 | -1.80 | -196 | ▼ |
| (-0.648, 0.658] | 108 | 55% (45-64) | +1.66 | +1.05 | +113 | ▲ |
| (0.658, 14.989] | 108 | 44% (35-53) | +0.56 | -0.17 | -18 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.532] | 111 | 45% (36-54) | +0.09 | -0.52 | -58 |  |
| (0.532, 0.857] | 110 | 43% (34-52) | +0.33 | -0.36 | -40 |  |
| (0.857, 3.799] | 111 | 41% (32-50) | +0.57 | -0.26 | -29 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.877] | 111 | 42% (34-52) | +0.08 | -0.52 | -57 |  |
| (0.877, 1.522] | 110 | 45% (36-55) | +0.61 | -0.06 | -7 |  |
| (1.522, 9.058] | 111 | 41% (32-50) | +0.30 | -0.56 | -62 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 111 | 41% (33-51) | +0.11 | -0.48 | -53 |  |
| (0.383, 0.617] | 110 | 45% (36-54) | +0.20 | -0.51 | -57 |  |
| (0.617, 4.001] | 111 | 42% (34-52) | +0.68 | -0.15 | -17 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 219, target 121, time_stop 85, eod 26

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 151 | 38% | 18% | 38% |
| (0.104, 0.167] | 150 | 53% | 27% | 13% |
| (0.167, 0.76] | 150 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
