# Scalp signal analysis (trail exits)

_454 tagged trades, 63 trading days (2026-10-01 to 2026-12-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 454 | 47% (42-51) | -0.32 | -1.50 | -681 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +157 | +1.71 | 362 | -839 | -2.32 | -157 |
| skip first 30 min | 10 | -57 | -5.66 | 444 | -625 | -1.41 | +57 |
| skip when SPY is down on the day | 209 | -374 | -1.79 | 245 | -307 | -1.25 | +374 |
| skip when SPY is below its VWAP | 189 | -381 | -2.02 | 265 | -301 | -1.13 | +381 |
| skip when SPY fell over the last 15 min | 142 | -240 | -1.69 | 312 | -442 | -1.42 | +240 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 111 | -118 | -1.06 | 343 | -564 | -1.64 | +118 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 380 | -535 | -1.41 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 87 | -286 | -3.29 | 367 | -396 | -1.08 | +286 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 365 | -398 | -1.09 | +283 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 377 | -656 | -1.74 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 84 | -32 | -0.38 | 370 | -650 | -1.76 | +32 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 172 | -461 | -2.68 | 282 | -221 | -0.78 | +461 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 56 | 41% (29-54) | -1.38 | -2.73 | -153 |  |
| 60-240 | 196 | 44% (37-51) | -0.91 | -1.91 | -375 |  |
| 240-375 | 110 | 43% (34-52) | -1.38 | -2.83 | -311 |  |
| 375-390 | 92 | 61% (51-70) | +2.86 | +1.71 | +157 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 136 | 46% (38-55) | -0.68 | -1.59 | -217 |  |
| -0.2 to 0 | 73 | 47% (36-58) | -0.44 | -2.16 | -158 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 189 | 44% (38-52) | -0.74 | -2.02 | -381 |  |
| above VWAP | 265 | 48% (42-54) | -0.02 | -1.13 | -301 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 152 | 46% (38-54) | -0.26 | -1.16 | -176 |  |
| (0.117, 0.367] | 151 | 51% (43-59) | -0.19 | -1.39 | -210 |  |
| (0.367, 5.591] | 151 | 43% (35-51) | -0.51 | -1.96 | -296 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 148 | 52% (44-60) | +0.30 | -0.72 | -106 |  |
| (0.142, 0.46] | 148 | 43% (36-51) | -0.96 | -2.27 | -336 |  |
| (0.46, 4.846] | 148 | 47% (39-55) | +0.01 | -1.23 | -183 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.436] | 152 | 49% (42-57) | -0.20 | -1.49 | -226 |  |
| (-0.436, 0.385] | 151 | 49% (41-57) | -0.04 | -0.97 | -147 |  |
| (0.385, 9.926] | 151 | 42% (34-50) | -0.72 | -2.04 | -308 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 152 | 44% (36-52) | -0.95 | -2.01 | -305 |  |
| (0.0578, 0.134] | 151 | 48% (41-56) | +0.15 | -0.99 | -149 |  |
| (0.134, 0.924] | 151 | 48% (40-56) | -0.15 | -1.50 | -227 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 152 | 46% (38-54) | -0.13 | -1.02 | -155 |  |
| (0.221, 0.346] | 151 | 50% (42-58) | -0.30 | -1.61 | -243 |  |
| (0.346, 2.663] | 151 | 44% (37-52) | -0.54 | -1.88 | -284 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 152 | 48% (40-56) | -0.01 | -1.19 | -181 |  |
| (2.378, 3.31] | 151 | 56% (48-63) | +0.53 | -0.68 | -103 | ▲ |
| (3.31, 19.488] | 151 | 36% (29-44) | -1.48 | -2.63 | -397 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 152 | 49% (41-57) | -0.02 | -0.72 | -110 |  |
| (0.104, 0.167] | 151 | 48% (40-56) | -0.64 | -1.66 | -251 |  |
| (0.167, 0.76] | 151 | 44% (36-52) | -0.30 | -2.13 | -321 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.633] | 110 | 44% (35-53) | -1.02 | -1.79 | -197 |  |
| (-0.633, 0.658] | 110 | 60% (51-69) | +1.01 | +0.40 | +44 | ▲ |
| (0.658, 14.989] | 108 | 53% (43-62) | -0.41 | -1.14 | -123 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.532] | 112 | 50% (41-59) | -0.48 | -1.09 | -122 |  |
| (0.532, 0.856] | 111 | 55% (46-64) | -0.19 | -0.88 | -98 |  |
| (0.856, 3.799] | 112 | 51% (42-60) | +0.09 | -0.74 | -83 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.868] | 112 | 50% (41-59) | -0.79 | -1.39 | -156 |  |
| (0.868, 1.502] | 111 | 53% (44-62) | +0.12 | -0.54 | -60 |  |
| (1.502, 9.058] | 112 | 53% (43-62) | +0.09 | -0.77 | -87 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 112 | 49% (40-58) | -0.20 | -0.78 | -88 |  |
| (0.383, 0.615] | 111 | 57% (47-66) | -0.44 | -1.14 | -126 | ▲ |
| (0.615, 4.001] | 112 | 50% (41-59) | +0.04 | -0.79 | -89 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 196, stop 187, time_stop 54, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 152 | 34% | 32% | 29% |
| (0.104, 0.167] | 151 | 44% | 46% | 5% |
| (0.167, 0.76] | 151 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
