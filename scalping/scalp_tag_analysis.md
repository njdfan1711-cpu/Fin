# Scalp signal analysis (fixed exits)

_456 tagged trades, 63 trading days (2026-10-01 to 2026-12-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 456 | 41% (37-46) | +0.24 | -0.95 | -431 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +123 | +1.34 | 364 | -554 | -1.52 | -123 |
| skip first 30 min | 10 | -61 | -6.13 | 446 | -370 | -0.83 | +61 |
| skip when SPY is down on the day | 211 | -193 | -0.91 | 245 | -238 | -0.97 | +193 |
| skip when SPY is below its VWAP | 191 | -228 | -1.20 | 265 | -203 | -0.77 | +228 |
| skip when SPY fell over the last 15 min | 142 | -147 | -1.03 | 314 | -284 | -0.90 | +147 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 112 | -80 | -0.72 | 344 | -351 | -1.02 | +80 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 382 | -317 | -0.83 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 89 | -291 | -3.27 | 367 | -140 | -0.38 | +291 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 367 | -224 | -0.61 | +207 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 379 | -406 | -1.07 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 84 | -0 | -0.00 | 372 | -431 | -1.16 | +0 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 173 | -371 | -2.14 | 283 | -60 | -0.21 | +371 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 56 | 41% (29-54) | +0.22 | -1.13 | -63 |  |
| 60-240 | 196 | 40% (33-47) | +0.03 | -0.97 | -190 |  |
| 240-375 | 112 | 31% (23-40) | -1.25 | -2.69 | -301 | ▼ |
| 375-390 | 92 | 58% (47-67) | +2.49 | +1.34 | +123 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 138 | 39% (31-47) | +0.02 | -0.89 | -123 |  |
| -0.2 to 0 | 73 | 45% (34-57) | +0.77 | -0.96 | -70 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 191 | 41% (35-48) | +0.08 | -1.20 | -228 |  |
| above VWAP | 265 | 42% (36-48) | +0.35 | -0.77 | -203 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 152 | 41% (33-49) | +0.05 | -0.85 | -129 |  |
| (0.118, 0.367] | 152 | 40% (33-48) | -0.04 | -1.23 | -188 |  |
| (0.367, 5.591] | 152 | 43% (36-51) | +0.70 | -0.75 | -114 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 149 | 47% (39-55) | +0.84 | -0.18 | -26 |  |
| (0.142, 0.461] | 148 | 38% (30-46) | -0.16 | -1.47 | -218 |  |
| (0.461, 4.846] | 149 | 42% (35-50) | +0.41 | -0.84 | -126 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.435] | 152 | 44% (36-52) | +0.59 | -0.70 | -107 |  |
| (-0.435, 0.388] | 152 | 41% (34-49) | +0.05 | -0.88 | -134 |  |
| (0.388, 9.926] | 152 | 39% (31-47) | +0.06 | -1.25 | -190 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 152 | 39% (32-47) | -0.25 | -1.32 | -201 |  |
| (0.0576, 0.134] | 152 | 44% (36-52) | +0.42 | -0.71 | -107 |  |
| (0.134, 0.924] | 152 | 41% (33-49) | +0.54 | -0.81 | -123 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 152 | 44% (36-52) | +0.37 | -0.52 | -79 |  |
| (0.221, 0.346] | 152 | 40% (33-48) | +0.05 | -1.26 | -192 |  |
| (0.346, 2.663] | 152 | 40% (33-48) | +0.29 | -1.05 | -160 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 152 | 40% (33-48) | +0.19 | -0.99 | -151 |  |
| (2.378, 3.309] | 152 | 51% (43-58) | +1.28 | +0.07 | +11 | ▲ |
| (3.309, 19.488] | 152 | 34% (27-41) | -0.77 | -1.91 | -291 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 152 | 46% (38-54) | +0.32 | -0.39 | -59 |  |
| (0.104, 0.167] | 152 | 38% (31-46) | -0.08 | -1.10 | -167 |  |
| (0.167, 0.76] | 152 | 40% (33-48) | +0.47 | -1.35 | -206 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.629] | 110 | 31% (23-40) | -1.07 | -1.84 | -202 | ▼ |
| (-0.629, 0.658] | 111 | 54% (45-63) | +1.59 | +0.98 | +109 | ▲ |
| (0.658, 14.989] | 109 | 44% (35-53) | +0.65 | -0.08 | -9 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.531] | 113 | 44% (35-53) | +0.02 | -0.59 | -66 |  |
| (0.531, 0.855] | 112 | 43% (34-52) | +0.33 | -0.36 | -41 |  |
| (0.855, 3.799] | 112 | 41% (32-50) | +0.65 | -0.18 | -20 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.868] | 113 | 42% (33-51) | -0.07 | -0.66 | -75 |  |
| (0.868, 1.502] | 112 | 46% (37-55) | +0.67 | +0.00 | +0 |  |
| (1.502, 9.058] | 112 | 41% (32-50) | +0.39 | -0.47 | -53 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 113 | 41% (32-50) | +0.01 | -0.58 | -66 |  |
| (0.382, 0.613] | 112 | 46% (37-55) | +0.37 | -0.34 | -38 |  |
| (0.613, 4.001] | 112 | 42% (33-51) | +0.63 | -0.21 | -24 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 221, target 122, time_stop 87, eod 26

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 152 | 38% | 18% | 38% |
| (0.104, 0.167] | 152 | 53% | 26% | 14% |
| (0.167, 0.76] | 152 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
