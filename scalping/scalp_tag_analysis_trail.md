# Scalp signal analysis (trail exits)

_456 tagged trades, 63 trading days (2026-10-01 to 2026-12-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 456 | 47% (42-51) | -0.33 | -1.51 | -687 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +157 | +1.71 | 364 | -845 | -2.32 | -157 |
| skip first 30 min | 10 | -57 | -5.66 | 446 | -630 | -1.41 | +57 |
| skip when SPY is down on the day | 211 | -380 | -1.80 | 245 | -307 | -1.25 | +380 |
| skip when SPY is below its VWAP | 191 | -387 | -2.02 | 265 | -301 | -1.13 | +387 |
| skip when SPY fell over the last 15 min | 143 | -246 | -1.72 | 313 | -441 | -1.41 | +246 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 112 | -117 | -1.04 | 344 | -570 | -1.66 | +117 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 382 | -541 | -1.42 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 89 | -292 | -3.28 | 367 | -396 | -1.08 | +292 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 367 | -404 | -1.10 | +283 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 379 | -661 | -1.75 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 84 | -32 | -0.38 | 372 | -655 | -1.76 | +32 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 173 | -460 | -2.66 | 283 | -227 | -0.80 | +460 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 56 | 41% (29-54) | -1.38 | -2.73 | -153 |  |
| 60-240 | 196 | 44% (37-51) | -0.91 | -1.91 | -375 |  |
| 240-375 | 112 | 43% (34-52) | -1.39 | -2.83 | -317 |  |
| 375-390 | 92 | 61% (51-70) | +2.86 | +1.71 | +157 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 138 | 46% (38-55) | -0.70 | -1.61 | -222 |  |
| -0.2 to 0 | 73 | 47% (36-58) | -0.44 | -2.16 | -158 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 191 | 45% (38-52) | -0.75 | -2.02 | -387 |  |
| above VWAP | 265 | 48% (42-54) | -0.02 | -1.13 | -301 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 152 | 46% (38-54) | -0.26 | -1.16 | -176 |  |
| (0.118, 0.367] | 152 | 51% (43-58) | -0.23 | -1.42 | -216 |  |
| (0.367, 5.591] | 152 | 43% (36-51) | -0.49 | -1.94 | -295 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 149 | 52% (44-60) | +0.26 | -0.75 | -112 |  |
| (0.142, 0.461] | 148 | 43% (36-51) | -0.96 | -2.27 | -336 |  |
| (0.461, 4.846] | 149 | 48% (40-56) | +0.03 | -1.22 | -182 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.435] | 152 | 49% (42-57) | -0.20 | -1.49 | -226 |  |
| (-0.435, 0.388] | 152 | 49% (41-57) | -0.08 | -1.01 | -154 |  |
| (0.388, 9.926] | 152 | 42% (35-50) | -0.71 | -2.02 | -307 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 152 | 44% (36-52) | -0.98 | -2.05 | -311 |  |
| (0.0576, 0.134] | 152 | 49% (41-57) | +0.19 | -0.94 | -142 |  |
| (0.134, 0.924] | 152 | 47% (40-55) | -0.19 | -1.54 | -234 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 152 | 46% (38-54) | -0.13 | -1.02 | -154 |  |
| (0.221, 0.346] | 152 | 50% (42-58) | -0.33 | -1.64 | -249 |  |
| (0.346, 2.663] | 152 | 44% (36-52) | -0.53 | -1.87 | -284 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 152 | 48% (40-56) | -0.01 | -1.19 | -181 |  |
| (2.378, 3.309] | 152 | 55% (47-63) | +0.48 | -0.73 | -111 | ▲ |
| (3.309, 19.488] | 152 | 37% (30-45) | -1.45 | -2.60 | -395 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 152 | 49% (41-57) | -0.02 | -0.73 | -110 |  |
| (0.104, 0.167] | 152 | 48% (40-56) | -0.62 | -1.64 | -249 |  |
| (0.167, 0.76] | 152 | 43% (36-51) | -0.33 | -2.15 | -328 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.629] | 110 | 44% (35-53) | -1.02 | -1.79 | -197 |  |
| (-0.629, 0.658] | 111 | 59% (50-68) | +0.95 | +0.34 | +37 | ▲ |
| (0.658, 14.989] | 109 | 53% (44-62) | -0.39 | -1.12 | -122 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.531] | 113 | 50% (41-59) | -0.53 | -1.13 | -128 |  |
| (0.531, 0.855] | 112 | 55% (46-64) | -0.17 | -0.87 | -97 |  |
| (0.855, 3.799] | 112 | 51% (42-60) | +0.09 | -0.74 | -83 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.868] | 113 | 50% (41-59) | -0.84 | -1.43 | -162 |  |
| (0.868, 1.502] | 112 | 53% (43-62) | +0.07 | -0.60 | -67 |  |
| (1.502, 9.058] | 112 | 54% (44-63) | +0.16 | -0.71 | -79 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 113 | 49% (40-58) | -0.25 | -0.83 | -94 |  |
| (0.382, 0.613] | 112 | 57% (48-66) | -0.41 | -1.12 | -125 | ▲ |
| (0.613, 4.001] | 112 | 50% (41-59) | +0.04 | -0.79 | -89 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 197, stop 188, time_stop 54, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 152 | 34% | 32% | 29% |
| (0.104, 0.167] | 152 | 44% | 47% | 5% |
| (0.167, 0.76] | 152 | 46% | 51% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
