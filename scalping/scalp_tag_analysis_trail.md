# Scalp signal analysis (trail exits)

_453 tagged trades, 63 trading days (2026-10-01 to 2026-12-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 453 | 47% (42-51) | -0.32 | -1.50 | -680 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +157 | +1.71 | 361 | -837 | -2.32 | -157 |
| skip first 30 min | 10 | -57 | -5.66 | 443 | -623 | -1.41 | +57 |
| skip when SPY is down on the day | 208 | -373 | -1.79 | 245 | -307 | -1.25 | +373 |
| skip when SPY is below its VWAP | 188 | -379 | -2.02 | 265 | -301 | -1.13 | +379 |
| skip when SPY fell over the last 15 min | 141 | -238 | -1.69 | 312 | -442 | -1.42 | +238 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 111 | -118 | -1.06 | 342 | -562 | -1.64 | +118 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 379 | -534 | -1.41 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 87 | -286 | -3.29 | 366 | -394 | -1.08 | +286 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 364 | -397 | -1.09 | +283 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 376 | -654 | -1.74 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 84 | -32 | -0.38 | 369 | -648 | -1.76 | +32 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 172 | -461 | -2.68 | 281 | -219 | -0.78 | +461 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 56 | 41% (29-54) | -1.38 | -2.73 | -153 |  |
| 60-240 | 195 | 44% (37-51) | -0.91 | -1.91 | -373 |  |
| 240-375 | 110 | 43% (34-52) | -1.38 | -2.83 | -311 |  |
| 375-390 | 92 | 61% (51-70) | +2.86 | +1.71 | +157 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 73 | 47% (36-58) | -0.44 | -2.16 | -158 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 188 | 45% (38-52) | -0.74 | -2.02 | -379 |  |
| above VWAP | 265 | 48% (42-54) | -0.02 | -1.13 | -301 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 151 | 46% (38-54) | -0.28 | -1.19 | -179 |  |
| (0.116, 0.366] | 151 | 51% (43-59) | -0.19 | -1.39 | -209 |  |
| (0.366, 5.591] | 151 | 44% (36-52) | -0.48 | -1.93 | -291 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 148 | 52% (44-60) | +0.30 | -0.72 | -106 |  |
| (0.142, 0.461] | 147 | 44% (36-52) | -0.96 | -2.28 | -334 |  |
| (0.461, 4.846] | 148 | 47% (39-55) | +0.01 | -1.23 | -183 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.435] | 151 | 50% (42-58) | -0.19 | -1.49 | -224 |  |
| (-0.435, 0.388] | 151 | 49% (41-57) | -0.04 | -0.97 | -147 |  |
| (0.388, 9.926] | 151 | 42% (34-50) | -0.72 | -2.04 | -308 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 151 | 44% (37-52) | -0.95 | -2.01 | -303 |  |
| (0.0579, 0.134] | 151 | 48% (41-56) | +0.15 | -0.99 | -149 |  |
| (0.134, 0.924] | 151 | 48% (40-56) | -0.15 | -1.50 | -227 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 151 | 46% (39-54) | -0.09 | -0.98 | -148 |  |
| (0.221, 0.347] | 151 | 50% (42-58) | -0.33 | -1.64 | -248 |  |
| (0.347, 2.663] | 151 | 44% (37-52) | -0.54 | -1.88 | -284 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 151 | 48% (40-56) | -0.02 | -1.21 | -182 |  |
| (2.378, 3.318] | 151 | 56% (48-64) | +0.55 | -0.66 | -100 | ▲ |
| (3.318, 19.488] | 151 | 36% (29-44) | -1.48 | -2.63 | -397 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 151 | 49% (41-57) | -0.01 | -0.71 | -108 |  |
| (0.104, 0.167] | 151 | 48% (40-56) | -0.64 | -1.66 | -251 |  |
| (0.167, 0.76] | 151 | 44% (36-52) | -0.30 | -2.13 | -321 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.638] | 109 | 44% (35-53) | -0.98 | -1.75 | -190 |  |
| (-0.638, 0.658] | 110 | 60% (51-69) | +0.97 | +0.36 | +39 | ▲ |
| (0.658, 14.989] | 108 | 53% (43-62) | -0.41 | -1.14 | -123 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.533] | 113 | 50% (41-59) | -0.49 | -1.11 | -126 |  |
| (0.533, 0.856] | 110 | 55% (46-64) | -0.11 | -0.78 | -86 |  |
| (0.856, 3.799] | 111 | 50% (41-60) | +0.03 | -0.80 | -89 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.869] | 112 | 50% (41-59) | -0.80 | -1.40 | -157 |  |
| (0.869, 1.502] | 111 | 53% (44-62) | +0.09 | -0.58 | -64 |  |
| (1.502, 9.058] | 111 | 53% (44-62) | +0.14 | -0.72 | -80 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 112 | 49% (40-58) | -0.20 | -0.78 | -88 |  |
| (0.382, 0.616] | 111 | 57% (47-66) | -0.48 | -1.18 | -131 | ▲ |
| (0.616, 4.001] | 111 | 50% (41-60) | +0.10 | -0.74 | -82 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 196, stop 187, time_stop 53, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 151 | 34% | 32% | 28% |
| (0.104, 0.167] | 151 | 44% | 46% | 5% |
| (0.167, 0.76] | 151 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
