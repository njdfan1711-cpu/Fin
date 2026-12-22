# Scalp signal analysis (trail exits)

_440 tagged trades, 58 trading days (2026-10-01 to 2026-12-22). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 440 | 47% (42-51) | -0.32 | -1.52 | -668 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 88 | +145 | +1.65 | 352 | -814 | -2.31 | -145 |
| skip first 30 min | 9 | -50 | -5.58 | 431 | -618 | -1.43 | +50 |
| skip when SPY is down on the day | 206 | -397 | -1.92 | 234 | -272 | -1.16 | +397 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 253 | -285 | -1.13 | +383 |
| skip when SPY fell over the last 15 min | 139 | -235 | -1.69 | 301 | -433 | -1.44 | +235 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 108 | -125 | -1.15 | 332 | -544 | -1.64 | +125 |
| skip stock not beating SPY over 15 min | 72 | -139 | -1.93 | 368 | -530 | -1.44 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -279 | -3.24 | 354 | -390 | -1.10 | +279 |
| skip volume spikes above 5x average | 87 | -271 | -3.12 | 353 | -397 | -1.12 | +271 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 363 | -643 | -1.77 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 80 | -14 | -0.18 | 360 | -654 | -1.82 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 168 | -466 | -2.77 | 272 | -202 | -0.74 | +466 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 191 | 44% (37-51) | -0.89 | -1.90 | -363 |  |
| 240-375 | 109 | 43% (34-52) | -1.34 | -2.79 | -304 |  |
| 375-390 | 88 | 61% (51-71) | +2.80 | +1.65 | +145 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 71 | 45% (34-57) | -0.81 | -2.56 | -182 |  |
| 0 to 0.2 | 95 | 45% (36-55) | -0.11 | -1.24 | -118 |  |
| > 0.2 | 139 | 49% (41-57) | +0.12 | -1.11 | -154 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 253 | 49% (43-55) | +0.00 | -1.13 | -285 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 147 | 46% (38-54) | -0.22 | -1.13 | -166 |  |
| (0.115, 0.368] | 146 | 52% (44-60) | -0.16 | -1.36 | -199 |  |
| (0.368, 5.591] | 147 | 42% (34-50) | -0.59 | -2.06 | -303 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 144 | 53% (45-61) | +0.35 | -0.68 | -97 |  |
| (0.142, 0.464] | 143 | 43% (35-51) | -0.96 | -2.31 | -331 |  |
| (0.464, 4.846] | 144 | 47% (39-55) | -0.08 | -1.32 | -190 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.457] | 147 | 49% (41-57) | -0.34 | -1.58 | -233 |  |
| (-0.457, 0.397] | 146 | 49% (41-57) | +0.05 | -0.96 | -140 |  |
| (0.397, 9.926] | 147 | 42% (34-50) | -0.68 | -2.01 | -295 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0581] | 147 | 44% (36-52) | -0.92 | -2.00 | -294 |  |
| (0.0581, 0.136] | 146 | 49% (41-57) | +0.26 | -0.89 | -130 |  |
| (0.136, 0.924] | 147 | 47% (39-55) | -0.30 | -1.66 | -245 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 147 | 47% (39-55) | -0.02 | -0.92 | -135 |  |
| (0.223, 0.351] | 146 | 49% (41-57) | -0.44 | -1.82 | -266 |  |
| (0.351, 2.663] | 147 | 44% (36-52) | -0.51 | -1.82 | -268 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 147 | 48% (40-56) | +0.01 | -1.19 | -175 |  |
| (2.38, 3.334] | 146 | 55% (47-63) | +0.43 | -0.80 | -116 | ▲ |
| (3.334, 19.488] | 147 | 37% (30-45) | -1.40 | -2.57 | -377 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 147 | 49% (41-57) | +0.02 | -0.69 | -102 |  |
| (0.105, 0.169] | 146 | 49% (41-57) | -0.66 | -1.68 | -246 |  |
| (0.169, 0.76] | 147 | 43% (35-51) | -0.32 | -2.18 | -321 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 106 | 44% (35-54) | -1.11 | -1.87 | -198 |  |
| (-0.648, 0.669] | 103 | 61% (52-70) | +1.14 | +0.53 | +54 | ▲ |
| (0.669, 14.989] | 105 | 52% (43-62) | -0.41 | -1.14 | -120 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.547] | 108 | 52% (43-61) | -0.21 | -0.81 | -88 |  |
| (0.547, 0.885] | 106 | 56% (46-65) | -0.27 | -0.96 | -102 |  |
| (0.885, 3.799] | 107 | 50% (40-59) | -0.10 | -0.93 | -100 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.889] | 107 | 51% (42-61) | -0.60 | -1.21 | -130 |  |
| (0.889, 1.556] | 107 | 52% (43-62) | +0.00 | -0.66 | -71 |  |
| (1.556, 9.058] | 107 | 53% (44-62) | +0.02 | -0.83 | -89 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.393] | 107 | 49% (39-58) | -0.34 | -0.92 | -98 |  |
| (0.393, 0.625] | 107 | 59% (49-68) | -0.32 | -1.03 | -110 | ▲ |
| (0.625, 4.001] | 107 | 50% (40-59) | +0.08 | -0.76 | -81 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 194, stop 182, time_stop 49, eod 15

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 147 | 34% | 34% | 28% |
| (0.105, 0.169] | 146 | 44% | 48% | 4% |
| (0.169, 0.76] | 147 | 46% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
