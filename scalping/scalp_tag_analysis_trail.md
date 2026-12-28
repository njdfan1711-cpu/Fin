# Scalp signal analysis (trail exits)

_451 tagged trades, 61 trading days (2026-10-01 to 2026-12-28). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 451 | 47% (42-51) | -0.31 | -1.50 | -677 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +157 | +1.71 | 359 | -835 | -2.33 | -157 |
| skip first 30 min | 9 | -50 | -5.58 | 442 | -627 | -1.42 | +50 |
| skip when SPY is down on the day | 207 | -377 | -1.82 | 244 | -301 | -1.23 | +377 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 264 | -294 | -1.11 | +383 |
| skip when SPY fell over the last 15 min | 140 | -242 | -1.73 | 311 | -435 | -1.40 | +242 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 111 | -118 | -1.06 | 340 | -560 | -1.65 | +118 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 377 | -531 | -1.41 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 87 | -286 | -3.29 | 364 | -391 | -1.08 | +286 |
| skip volume spikes above 5x average | 88 | -277 | -3.14 | 363 | -401 | -1.10 | +277 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 374 | -652 | -1.74 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 83 | -25 | -0.30 | 368 | -653 | -1.77 | +25 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 172 | -461 | -2.68 | 279 | -217 | -0.78 | +461 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 54 | 41% (29-54) | -1.40 | -2.79 | -151 |  |
| 60-240 | 195 | 44% (37-51) | -0.91 | -1.91 | -373 |  |
| 240-375 | 110 | 43% (34-52) | -1.38 | -2.83 | -311 |  |
| 375-390 | 92 | 61% (51-70) | +2.86 | +1.71 | +157 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 72 | 46% (35-57) | -0.51 | -2.25 | -162 |  |
| 0 to 0.2 | 98 | 46% (36-56) | -0.13 | -1.25 | -123 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 264 | 48% (43-54) | +0.00 | -1.11 | -294 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 151 | 46% (38-54) | -0.28 | -1.19 | -179 |  |
| (0.115, 0.366] | 150 | 51% (43-59) | -0.16 | -1.35 | -203 |  |
| (0.366, 5.591] | 150 | 43% (36-51) | -0.51 | -1.97 | -295 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 148 | 52% (44-60) | +0.29 | -0.73 | -108 |  |
| (0.143, 0.462] | 147 | 44% (36-52) | -0.95 | -2.27 | -333 |  |
| (0.462, 4.846] | 147 | 47% (39-55) | -0.01 | -1.26 | -186 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.436] | 151 | 50% (42-58) | -0.19 | -1.49 | -224 |  |
| (-0.436, 0.394] | 150 | 49% (41-57) | -0.02 | -0.96 | -144 |  |
| (0.394, 9.926] | 150 | 41% (34-49) | -0.74 | -2.06 | -309 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 151 | 44% (37-52) | -0.95 | -2.01 | -303 |  |
| (0.0578, 0.134] | 150 | 49% (41-57) | +0.20 | -0.94 | -141 |  |
| (0.134, 0.924] | 150 | 47% (40-55) | -0.19 | -1.55 | -233 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 151 | 46% (39-54) | -0.09 | -0.98 | -148 |  |
| (0.221, 0.346] | 150 | 50% (42-58) | -0.29 | -1.61 | -241 |  |
| (0.346, 2.663] | 150 | 44% (36-52) | -0.57 | -1.92 | -288 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 151 | 48% (40-56) | -0.04 | -1.23 | -185 |  |
| (2.378, 3.31] | 150 | 56% (48-64) | +0.54 | -0.67 | -101 | ▲ |
| (3.31, 19.488] | 150 | 37% (29-45) | -1.45 | -2.61 | -391 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 151 | 49% (41-57) | -0.01 | -0.71 | -108 |  |
| (0.104, 0.167] | 150 | 48% (40-56) | -0.62 | -1.64 | -246 |  |
| (0.167, 0.76] | 150 | 43% (36-51) | -0.32 | -2.16 | -323 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 109 | 44% (35-53) | -0.98 | -1.75 | -190 |  |
| (-0.648, 0.658] | 108 | 60% (51-69) | +1.00 | +0.39 | +42 | ▲ |
| (0.658, 14.989] | 108 | 53% (43-62) | -0.41 | -1.14 | -123 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.532] | 111 | 50% (41-60) | -0.47 | -1.08 | -120 |  |
| (0.532, 0.857] | 110 | 55% (46-64) | -0.12 | -0.81 | -89 |  |
| (0.857, 3.799] | 111 | 50% (41-60) | +0.03 | -0.80 | -89 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.877] | 111 | 50% (41-60) | -0.74 | -1.34 | -149 |  |
| (0.877, 1.522] | 110 | 53% (43-62) | +0.04 | -0.63 | -70 |  |
| (1.522, 9.058] | 111 | 53% (44-62) | +0.14 | -0.72 | -80 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 111 | 50% (40-59) | -0.14 | -0.73 | -81 |  |
| (0.383, 0.617] | 110 | 56% (47-65) | -0.52 | -1.23 | -136 | ▲ |
| (0.617, 4.001] | 111 | 50% (41-60) | +0.10 | -0.74 | -82 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 196, stop 186, time_stop 52, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 151 | 34% | 32% | 28% |
| (0.104, 0.167] | 150 | 44% | 47% | 5% |
| (0.167, 0.76] | 150 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
