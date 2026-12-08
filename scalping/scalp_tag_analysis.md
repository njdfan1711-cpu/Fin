# Scalp signal analysis (fixed exits)

_375 tagged trades, 48 trading days (2026-10-01 to 2026-12-08). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 375 | 39% (34-44) | -0.04 | -1.32 | -494 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +18 | +0.25 | 303 | -512 | -1.69 | -18 |
| skip first 30 min | 5 | -27 | -5.42 | 370 | -467 | -1.26 | +27 |
| skip when SPY is down on the day | 174 | -214 | -1.23 | 201 | -279 | -1.39 | +214 |
| skip when SPY is below its VWAP | 156 | -215 | -1.38 | 219 | -279 | -1.27 | +215 |
| skip when SPY fell over the last 15 min | 120 | -130 | -1.08 | 255 | -364 | -1.43 | +130 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 93 | -205 | -2.20 | 282 | -289 | -1.02 | +205 |
| skip stock not beating SPY over 15 min | 60 | -97 | -1.62 | 315 | -396 | -1.26 | +97 |
| skip afternoon entries (2:00-3:45 PM) | 77 | -258 | -3.35 | 298 | -236 | -0.79 | +258 |
| skip volume spikes above 5x average | 79 | -176 | -2.23 | 296 | -318 | -1.07 | +176 |
| skip when the stop is inside normal noise (range > stop) | 57 | -63 | -1.11 | 318 | -431 | -1.35 | +63 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.70%) | 64 | -64 | -1.00 | 311 | -430 | -1.38 | +64 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 154 | -394 | -2.56 | 221 | -100 | -0.45 | +394 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 164 | 38% (31-45) | -0.24 | -1.31 | -215 |  |
| 240-375 | 97 | 30% (22-40) | -1.45 | -2.99 | -290 |  |
| 375-390 | 72 | 50% (39-61) | +1.50 | +0.25 | +18 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 37% (29-46) | -0.22 | -1.16 | -132 |  |
| -0.2 to 0 | 60 | 43% (32-56) | +0.56 | -1.37 | -82 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 156 | 40% (33-48) | +0.01 | -1.38 | -215 |  |
| above VWAP | 219 | 38% (32-45) | -0.06 | -1.27 | -279 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.119] | 125 | 38% (30-47) | -0.16 | -1.12 | -140 |  |
| (0.119, 0.37] | 125 | 42% (33-50) | +0.21 | -1.14 | -142 |  |
| (0.37, 5.591] | 125 | 38% (30-46) | -0.16 | -1.70 | -212 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 124 | 48% (40-57) | +1.09 | +0.06 | +7 | ▲ |
| (0.135, 0.446] | 123 | 37% (29-46) | -0.15 | -1.66 | -204 |  |
| (0.446, 4.846] | 123 | 33% (26-42) | -0.86 | -2.19 | -270 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.573] | 125 | 43% (35-52) | +0.34 | -0.98 | -122 |  |
| (-0.573, 0.287] | 125 | 36% (28-45) | -0.16 | -1.26 | -158 |  |
| (0.287, 9.926] | 125 | 38% (30-47) | -0.28 | -1.71 | -214 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 125 | 39% (31-48) | -0.33 | -1.48 | -185 |  |
| (0.0561, 0.127] | 126 | 41% (33-50) | +0.14 | -1.06 | -133 |  |
| (0.127, 0.924] | 124 | 37% (29-46) | +0.09 | -1.42 | -176 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 125 | 42% (33-50) | +0.25 | -0.71 | -88 |  |
| (0.218, 0.347] | 125 | 40% (32-49) | -0.03 | -1.48 | -184 |  |
| (0.347, 2.663] | 125 | 36% (28-45) | -0.33 | -1.77 | -221 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.412] | 125 | 37% (29-46) | -0.23 | -1.55 | -194 |  |
| (2.412, 3.448] | 125 | 46% (38-55) | +0.90 | -0.36 | -45 |  |
| (3.448, 19.488] | 125 | 34% (27-43) | -0.77 | -2.04 | -254 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 125 | 42% (34-51) | +0.09 | -0.62 | -78 |  |
| (0.104, 0.167] | 125 | 38% (30-46) | -0.25 | -1.37 | -171 |  |
| (0.167, 0.76] | 125 | 38% (30-46) | +0.06 | -1.96 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.915] | 83 | 30% (21-41) | -1.13 | -1.90 | -157 |  |
| (-0.915, 0.664] | 83 | 47% (37-58) | +0.80 | +0.21 | +18 |  |
| (0.664, 14.989] | 83 | 43% (33-54) | +0.43 | -0.31 | -26 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.545] | 86 | 41% (31-51) | -0.16 | -0.77 | -66 |  |
| (0.545, 0.856] | 85 | 42% (32-53) | +0.13 | -0.59 | -50 |  |
| (0.856, 3.799] | 85 | 36% (27-47) | -0.08 | -0.88 | -74 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.94] | 86 | 41% (31-51) | -0.06 | -0.68 | -58 |  |
| (0.94, 1.706] | 85 | 41% (31-52) | +0.12 | -0.55 | -47 |  |
| (1.706, 9.058] | 85 | 38% (28-48) | -0.16 | -1.00 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 86 | 37% (28-48) | -0.37 | -0.95 | -82 |  |
| (0.398, 0.618] | 85 | 47% (37-58) | +0.69 | -0.04 | -3 |  |
| (0.618, 4.001] | 85 | 35% (26-46) | -0.42 | -1.24 | -106 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 190, target 95, time_stop 70, eod 20

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 125 | 40% | 18% | 38% |
| (0.104, 0.167] | 125 | 55% | 26% | 12% |
| (0.167, 0.76] | 125 | 57% | 33% | 6% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
