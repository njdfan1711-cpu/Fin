# Scalp signal analysis (fixed exits)

_376 tagged trades, 48 trading days (2026-10-01 to 2026-12-08). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 376 | 39% (34-44) | -0.03 | -1.31 | -494 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +18 | +0.25 | 304 | -512 | -1.69 | -18 |
| skip first 30 min | 5 | -27 | -5.42 | 371 | -467 | -1.26 | +27 |
| skip when SPY is down on the day | 174 | -214 | -1.23 | 202 | -280 | -1.39 | +214 |
| skip when SPY is below its VWAP | 156 | -215 | -1.38 | 220 | -279 | -1.27 | +215 |
| skip when SPY fell over the last 15 min | 120 | -130 | -1.08 | 256 | -364 | -1.42 | +130 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 93 | -205 | -2.20 | 283 | -289 | -1.02 | +205 |
| skip stock not beating SPY over 15 min | 60 | -97 | -1.62 | 316 | -397 | -1.26 | +97 |
| skip afternoon entries (2:00-3:45 PM) | 78 | -258 | -3.31 | 298 | -236 | -0.79 | +258 |
| skip volume spikes above 5x average | 79 | -176 | -2.23 | 297 | -318 | -1.07 | +176 |
| skip when the stop is inside normal noise (range > stop) | 57 | -63 | -1.11 | 319 | -431 | -1.35 | +63 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.69%) | 64 | -64 | -1.00 | 312 | -430 | -1.38 | +64 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 155 | -395 | -2.55 | 221 | -100 | -0.45 | +395 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 164 | 38% (31-45) | -0.24 | -1.31 | -215 |  |
| 240-375 | 98 | 30% (21-39) | -1.43 | -2.96 | -290 |  |
| 375-390 | 72 | 50% (39-61) | +1.50 | +0.25 | +18 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 37% (29-46) | -0.22 | -1.16 | -132 |  |
| -0.2 to 0 | 60 | 43% (32-56) | +0.56 | -1.37 | -82 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 121 | 41% (33-50) | +0.01 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 156 | 40% (33-48) | +0.01 | -1.38 | -215 |  |
| above VWAP | 220 | 38% (32-45) | -0.06 | -1.27 | -279 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 126 | 38% (30-47) | -0.20 | -1.17 | -147 |  |
| (0.12, 0.37] | 125 | 42% (33-50) | +0.26 | -1.08 | -135 |  |
| (0.37, 5.591] | 125 | 38% (30-46) | -0.16 | -1.70 | -212 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.137] | 124 | 48% (40-57) | +1.09 | +0.06 | +7 | ▲ |
| (0.137, 0.445] | 123 | 37% (29-46) | -0.10 | -1.61 | -198 |  |
| (0.445, 4.846] | 124 | 33% (25-42) | -0.91 | -2.23 | -276 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.576] | 126 | 43% (35-52) | +0.34 | -0.97 | -123 |  |
| (-0.576, 0.285] | 125 | 36% (28-45) | -0.16 | -1.26 | -158 |  |
| (0.285, 9.926] | 125 | 38% (30-47) | -0.28 | -1.71 | -214 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 127 | 39% (31-47) | -0.41 | -1.55 | -197 |  |
| (0.0561, 0.127] | 124 | 42% (34-51) | +0.23 | -0.98 | -121 |  |
| (0.127, 0.924] | 125 | 37% (29-46) | +0.09 | -1.41 | -176 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 126 | 42% (34-51) | +0.26 | -0.69 | -87 |  |
| (0.218, 0.346] | 125 | 39% (31-48) | -0.04 | -1.49 | -186 |  |
| (0.346, 2.663] | 125 | 36% (28-45) | -0.33 | -1.77 | -221 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.408] | 126 | 37% (29-45) | -0.22 | -1.54 | -195 |  |
| (2.408, 3.421] | 125 | 46% (38-55) | +0.90 | -0.36 | -45 |  |
| (3.421, 19.488] | 125 | 34% (27-43) | -0.77 | -2.04 | -254 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 126 | 42% (34-51) | +0.04 | -0.69 | -87 |  |
| (0.105, 0.166] | 125 | 38% (30-46) | -0.20 | -1.30 | -163 |  |
| (0.166, 0.76] | 125 | 38% (30-46) | +0.06 | -1.96 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 84 | 30% (21-40) | -1.18 | -1.95 | -163 |  |
| (-0.913, 0.675] | 83 | 47% (37-58) | +0.80 | +0.21 | +17 |  |
| (0.675, 14.989] | 83 | 43% (33-54) | +0.50 | -0.24 | -20 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 86 | 41% (31-51) | -0.16 | -0.77 | -66 |  |
| (0.546, 0.856] | 85 | 41% (31-52) | +0.03 | -0.69 | -59 |  |
| (0.856, 3.799] | 86 | 37% (28-48) | +0.03 | -0.77 | -66 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.942] | 86 | 41% (31-51) | -0.06 | -0.68 | -58 |  |
| (0.942, 1.717] | 85 | 41% (31-52) | +0.12 | -0.55 | -47 |  |
| (1.717, 9.058] | 86 | 37% (28-48) | -0.16 | -0.99 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 86 | 37% (28-48) | -0.37 | -0.95 | -82 |  |
| (0.4, 0.617] | 85 | 46% (36-56) | +0.58 | -0.15 | -13 |  |
| (0.617, 4.001] | 86 | 36% (27-47) | -0.30 | -1.12 | -96 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 190, target 95, time_stop 71, eod 20

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 126 | 40% | 17% | 37% |
| (0.105, 0.166] | 125 | 54% | 26% | 13% |
| (0.166, 0.76] | 125 | 57% | 33% | 6% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
