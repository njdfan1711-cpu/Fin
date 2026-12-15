# Scalp signal analysis (trail exits)

_414 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 414 | 46% (41-51) | -0.42 | -1.65 | -683 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 332 | -797 | -2.40 | -114 |
| skip first 30 min | 8 | -44 | -5.46 | 406 | -639 | -1.57 | +44 |
| skip when SPY is down on the day | 192 | -394 | -2.05 | 222 | -289 | -1.30 | +394 |
| skip when SPY is below its VWAP | 180 | -377 | -2.09 | 234 | -306 | -1.31 | +377 |
| skip when SPY fell over the last 15 min | 134 | -237 | -1.77 | 280 | -445 | -1.59 | +237 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 102 | -130 | -1.28 | 312 | -552 | -1.77 | +130 |
| skip stock not beating SPY over 15 min | 65 | -152 | -2.34 | 349 | -531 | -1.52 | +152 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 330 | -416 | -1.26 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 329 | -408 | -1.24 | +275 |
| skip when the stop is inside normal noise (range > stop) | 74 | -40 | -0.53 | 340 | -643 | -1.89 | +40 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 74 | -30 | -0.41 | 340 | -652 | -1.92 | +30 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -484 | -2.99 | 252 | -199 | -0.79 | +484 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | -1.37 | -2.83 | -141 |  |
| 60-240 | 177 | 43% (36-50) | -0.99 | -2.03 | -360 |  |
| 240-375 | 105 | 43% (34-52) | -1.34 | -2.82 | -296 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 127 | 45% (37-54) | -0.71 | -1.64 | -209 |  |
| -0.2 to 0 | 65 | 45% (33-57) | -0.99 | -2.84 | -185 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 180 | 43% (36-51) | -0.79 | -2.09 | -377 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 138 | 44% (36-53) | -0.35 | -1.35 | -186 |  |
| (0.123, 0.369] | 138 | 53% (45-61) | -0.14 | -1.31 | -181 |  |
| (0.369, 5.591] | 138 | 41% (33-49) | -0.76 | -2.28 | -315 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 136 | 52% (44-60) | +0.24 | -0.82 | -111 |  |
| (0.143, 0.46] | 135 | 41% (33-49) | -1.05 | -2.43 | -328 |  |
| (0.46, 4.846] | 135 | 47% (38-55) | -0.20 | -1.48 | -200 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 138 | 47% (39-55) | -0.53 | -1.82 | -251 |  |
| (-0.468, 0.398] | 138 | 48% (40-56) | -0.08 | -1.12 | -155 |  |
| (0.398, 9.926] | 138 | 43% (35-51) | -0.64 | -2.01 | -277 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 138 | 43% (35-51) | -1.11 | -2.22 | -307 |  |
| (0.0576, 0.134] | 138 | 49% (41-58) | +0.17 | -0.99 | -136 |  |
| (0.134, 0.924] | 138 | 46% (38-54) | -0.32 | -1.74 | -240 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 138 | 45% (37-53) | -0.17 | -1.09 | -151 |  |
| (0.223, 0.352] | 138 | 49% (41-58) | -0.42 | -1.86 | -256 |  |
| (0.352, 2.663] | 138 | 43% (35-52) | -0.66 | -2.00 | -276 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.386] | 138 | 49% (40-57) | +0.11 | -1.12 | -154 |  |
| (2.386, 3.436] | 138 | 53% (45-61) | +0.13 | -1.13 | -156 |  |
| (3.436, 19.488] | 138 | 36% (29-45) | -1.49 | -2.70 | -372 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 139 | 47% (39-56) | -0.09 | -0.81 | -112 |  |
| (0.106, 0.172] | 137 | 49% (41-57) | -0.55 | -1.60 | -219 |  |
| (0.172, 0.76] | 138 | 41% (33-50) | -0.62 | -2.55 | -351 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.868] | 96 | 43% (33-53) | -1.27 | -2.03 | -195 |  |
| (-0.868, 0.658] | 97 | 57% (47-66) | +0.66 | +0.03 | +3 | ▲ |
| (0.658, 14.989] | 95 | 56% (46-65) | -0.17 | -0.89 | -85 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.555] | 99 | 49% (40-59) | -0.54 | -1.15 | -114 |  |
| (0.555, 0.897] | 98 | 56% (46-66) | -0.21 | -0.91 | -89 | ▲ |
| (0.897, 3.799] | 98 | 49% (39-59) | -0.21 | -1.03 | -101 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 99 | 51% (41-60) | -0.73 | -1.35 | -134 |  |
| (0.918, 1.613] | 98 | 52% (42-62) | -0.15 | -0.82 | -80 |  |
| (1.613, 9.058] | 98 | 52% (42-62) | -0.07 | -0.91 | -90 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.405] | 99 | 48% (39-58) | -0.43 | -1.00 | -99 |  |
| (0.405, 0.644] | 98 | 57% (47-66) | -0.45 | -1.19 | -116 | ▲ |
| (0.644, 4.001] | 98 | 49% (39-59) | -0.07 | -0.90 | -88 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 181, stop 174, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 139 | 35% | 34% | 27% |
| (0.106, 0.172] | 137 | 43% | 49% | 4% |
| (0.172, 0.76] | 138 | 48% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
