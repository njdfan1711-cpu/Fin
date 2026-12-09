# Scalp signal analysis (fixed exits)

_377 tagged trades, 49 trading days (2026-10-01 to 2026-12-09). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 377 | 39% (34-44) | -0.01 | -1.29 | -485 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +18 | +0.25 | 305 | -503 | -1.65 | -18 |
| skip first 30 min | 5 | -27 | -5.42 | 372 | -458 | -1.23 | +27 |
| skip when SPY is down on the day | 174 | -214 | -1.23 | 203 | -271 | -1.33 | +214 |
| skip when SPY is below its VWAP | 157 | -206 | -1.31 | 220 | -279 | -1.27 | +206 |
| skip when SPY fell over the last 15 min | 121 | -121 | -1.00 | 256 | -364 | -1.42 | +121 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 93 | -205 | -2.20 | 284 | -280 | -0.99 | +205 |
| skip stock not beating SPY over 15 min | 60 | -97 | -1.62 | 317 | -388 | -1.22 | +97 |
| skip afternoon entries (2:00-3:45 PM) | 78 | -258 | -3.31 | 299 | -227 | -0.76 | +258 |
| skip volume spikes above 5x average | 79 | -176 | -2.23 | 298 | -309 | -1.04 | +176 |
| skip when the stop is inside normal noise (range > stop) | 57 | -63 | -1.11 | 320 | -422 | -1.32 | +63 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.69%) | 65 | -56 | -0.86 | 312 | -429 | -1.38 | +56 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 155 | -395 | -2.55 | 222 | -91 | -0.41 | +395 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 165 | 38% (31-46) | -0.18 | -1.25 | -206 |  |
| 240-375 | 98 | 30% (21-39) | -1.43 | -2.96 | -290 |  |
| 375-390 | 72 | 50% (39-61) | +1.50 | +0.25 | +18 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 37% (29-46) | -0.22 | -1.16 | -132 |  |
| -0.2 to 0 | 60 | 43% (32-56) | +0.56 | -1.37 | -82 |  |
| 0 to 0.2 | 82 | 37% (27-47) | -0.16 | -1.35 | -111 |  |
| > 0.2 | 121 | 41% (33-50) | +0.01 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 157 | 41% (33-49) | +0.06 | -1.31 | -206 |  |
| above VWAP | 220 | 38% (32-45) | -0.06 | -1.27 | -279 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 126 | 39% (31-48) | -0.08 | -1.04 | -131 |  |
| (0.118, 0.369] | 125 | 42% (33-50) | +0.26 | -1.05 | -131 |  |
| (0.369, 5.591] | 126 | 37% (29-46) | -0.20 | -1.77 | -223 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 124 | 48% (40-57) | +1.12 | +0.10 | +12 | ▲ |
| (0.135, 0.445] | 124 | 38% (30-47) | -0.05 | -1.56 | -194 |  |
| (0.445, 4.846] | 124 | 33% (25-42) | -0.91 | -2.23 | -276 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.574] | 126 | 43% (35-52) | +0.34 | -0.97 | -123 |  |
| (-0.574, 0.289] | 125 | 36% (28-45) | -0.16 | -1.26 | -158 |  |
| (0.289, 9.926] | 126 | 39% (31-48) | -0.20 | -1.62 | -205 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 127 | 39% (31-47) | -0.41 | -1.55 | -197 |  |
| (0.0561, 0.127] | 125 | 42% (34-51) | +0.30 | -0.90 | -112 |  |
| (0.127, 0.924] | 125 | 37% (29-46) | +0.09 | -1.41 | -176 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.217] | 126 | 42% (34-51) | +0.32 | -0.63 | -79 |  |
| (0.217, 0.346] | 125 | 40% (32-49) | +0.03 | -1.42 | -178 |  |
| (0.346, 2.663] | 126 | 36% (28-44) | -0.37 | -1.81 | -228 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.41] | 126 | 37% (29-45) | -0.22 | -1.54 | -195 |  |
| (2.41, 3.475] | 125 | 46% (38-55) | +0.90 | -0.36 | -45 |  |
| (3.475, 19.488] | 126 | 35% (27-44) | -0.70 | -1.95 | -245 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 126 | 43% (35-52) | +0.16 | -0.55 | -69 |  |
| (0.104, 0.166] | 125 | 38% (30-46) | -0.20 | -1.28 | -160 |  |
| (0.166, 0.76] | 126 | 37% (29-46) | +0.01 | -2.03 | -256 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 84 | 30% (21-40) | -1.18 | -1.95 | -163 |  |
| (-0.912, 0.669] | 83 | 48% (38-59) | +0.98 | +0.39 | +33 |  |
| (0.669, 14.989] | 84 | 43% (33-54) | +0.43 | -0.31 | -26 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 86 | 42% (32-52) | +0.02 | -0.59 | -50 |  |
| (0.544, 0.855] | 86 | 41% (31-51) | -0.04 | -0.76 | -65 |  |
| (0.855, 3.799] | 86 | 37% (28-48) | +0.03 | -0.77 | -66 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.935] | 86 | 42% (32-52) | +0.11 | -0.50 | -43 |  |
| (0.935, 1.711] | 86 | 41% (31-51) | +0.05 | -0.62 | -53 |  |
| (1.711, 9.058] | 86 | 37% (28-48) | -0.16 | -0.99 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 86 | 37% (28-48) | -0.27 | -0.85 | -73 |  |
| (0.397, 0.616] | 86 | 47% (36-57) | +0.58 | -0.14 | -12 |  |
| (0.616, 4.001] | 86 | 36% (27-47) | -0.30 | -1.12 | -96 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 190, target 96, time_stop 71, eod 20

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 126 | 40% | 18% | 37% |
| (0.104, 0.166] | 125 | 54% | 26% | 13% |
| (0.166, 0.76] | 126 | 57% | 33% | 6% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
