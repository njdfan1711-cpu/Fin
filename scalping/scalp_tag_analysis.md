# Scalp signal analysis (fixed exits)

_450 tagged trades, 60 trading days (2026-10-01 to 2026-12-24). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 450 | 42% (37-46) | +0.25 | -0.94 | -423 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +123 | +1.34 | 358 | -546 | -1.52 | -123 |
| skip first 30 min | 9 | -55 | -6.11 | 441 | -368 | -0.83 | +55 |
| skip when SPY is down on the day | 207 | -198 | -0.96 | 243 | -225 | -0.93 | +198 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 263 | -189 | -0.72 | +233 |
| skip when SPY fell over the last 15 min | 139 | -143 | -1.03 | 311 | -280 | -0.90 | +143 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 110 | -83 | -0.76 | 340 | -339 | -1.00 | +83 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 376 | -309 | -0.82 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -287 | -3.34 | 364 | -136 | -0.37 | +287 |
| skip volume spikes above 5x average | 88 | -201 | -2.29 | 362 | -221 | -0.61 | +201 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 373 | -397 | -1.06 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 83 | +7 | +0.08 | 367 | -430 | -1.17 | -7 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 171 | -373 | -2.18 | 279 | -50 | -0.18 | +373 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 54 | 41% (29-54) | +0.26 | -1.13 | -61 |  |
| 60-240 | 195 | 40% (33-47) | +0.04 | -0.96 | -188 |  |
| 240-375 | 109 | 31% (23-40) | -1.27 | -2.72 | -297 | ▼ |
| 375-390 | 92 | 58% (47-67) | +2.49 | +1.34 | +123 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 72 | 44% (34-56) | +0.72 | -1.03 | -74 |  |
| 0 to 0.2 | 98 | 42% (33-52) | +0.51 | -0.62 | -60 |  |
| > 0.2 | 145 | 42% (34-50) | +0.07 | -1.13 | -164 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 263 | 42% (36-48) | +0.40 | -0.72 | -189 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 150 | 41% (33-49) | +0.07 | -0.84 | -126 |  |
| (0.114, 0.366] | 150 | 41% (33-49) | +0.03 | -1.16 | -174 |  |
| (0.366, 5.591] | 150 | 43% (36-51) | +0.64 | -0.82 | -123 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 147 | 47% (39-55) | +0.86 | -0.16 | -24 |  |
| (0.142, 0.46] | 147 | 38% (31-46) | -0.15 | -1.47 | -216 |  |
| (0.46, 4.846] | 147 | 42% (34-50) | +0.38 | -0.87 | -128 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.44] | 150 | 45% (37-53) | +0.64 | -0.61 | -92 |  |
| (-0.44, 0.395] | 150 | 42% (34-50) | +0.18 | -0.81 | -121 |  |
| (0.395, 9.926] | 150 | 38% (31-46) | -0.07 | -1.40 | -209 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 150 | 39% (32-47) | -0.32 | -1.39 | -208 |  |
| (0.0576, 0.134] | 150 | 45% (37-53) | +0.55 | -0.59 | -88 |  |
| (0.134, 0.924] | 150 | 41% (33-49) | +0.52 | -0.84 | -127 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 150 | 45% (37-53) | +0.45 | -0.44 | -67 |  |
| (0.221, 0.347] | 150 | 40% (33-48) | -0.01 | -1.33 | -199 |  |
| (0.347, 2.663] | 150 | 40% (33-48) | +0.30 | -1.05 | -157 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 150 | 40% (33-48) | +0.15 | -1.04 | -156 |  |
| (2.379, 3.318] | 150 | 51% (43-59) | +1.30 | +0.08 | +12 | ▲ |
| (3.318, 19.488] | 150 | 34% (27-42) | -0.70 | -1.86 | -279 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 150 | 47% (39-55) | +0.37 | -0.33 | -49 |  |
| (0.104, 0.167] | 150 | 38% (31-46) | -0.08 | -1.10 | -165 |  |
| (0.167, 0.76] | 150 | 40% (33-48) | +0.45 | -1.39 | -208 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.638] | 108 | 31% (23-41) | -0.98 | -1.75 | -189 | ▼ |
| (-0.638, 0.658] | 108 | 55% (45-64) | +1.66 | +1.05 | +113 | ▲ |
| (0.658, 14.989] | 108 | 44% (35-53) | +0.56 | -0.17 | -18 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.533] | 112 | 46% (37-55) | +0.12 | -0.49 | -55 |  |
| (0.533, 0.857] | 109 | 43% (34-52) | +0.45 | -0.23 | -25 |  |
| (0.857, 3.799] | 110 | 40% (31-49) | +0.48 | -0.35 | -38 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.877] | 111 | 42% (34-52) | +0.08 | -0.52 | -57 |  |
| (0.877, 1.531] | 110 | 45% (36-55) | +0.61 | -0.06 | -7 |  |
| (1.531, 9.058] | 110 | 41% (32-50) | +0.36 | -0.50 | -55 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 111 | 41% (33-51) | +0.11 | -0.48 | -53 |  |
| (0.382, 0.618] | 110 | 45% (36-55) | +0.34 | -0.36 | -40 |  |
| (0.618, 4.001] | 110 | 42% (33-51) | +0.60 | -0.24 | -26 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 218, target 121, time_stop 85, eod 26

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 150 | 37% | 18% | 38% |
| (0.104, 0.167] | 150 | 53% | 27% | 13% |
| (0.167, 0.76] | 150 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
