# Scalp signal analysis (fixed exits)

_379 tagged trades, 49 trading days (2026-10-01 to 2026-12-09). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 379 | 39% (34-44) | -0.04 | -1.32 | -498 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 72 | +18 | +0.25 | 307 | -517 | -1.68 | -18 |
| skip first 30 min | 5 | -27 | -5.42 | 374 | -471 | -1.26 | +27 |
| skip when SPY is down on the day | 176 | -228 | -1.29 | 203 | -271 | -1.33 | +228 |
| skip when SPY is below its VWAP | 159 | -219 | -1.38 | 220 | -279 | -1.27 | +219 |
| skip when SPY fell over the last 15 min | 121 | -121 | -1.00 | 258 | -377 | -1.46 | +121 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 94 | -228 | -2.42 | 285 | -271 | -0.95 | +228 |
| skip stock not beating SPY over 15 min | 60 | -97 | -1.62 | 319 | -401 | -1.26 | +97 |
| skip afternoon entries (2:00-3:45 PM) | 80 | -272 | -3.39 | 299 | -227 | -0.76 | +272 |
| skip volume spikes above 5x average | 79 | -176 | -2.23 | 300 | -322 | -1.07 | +176 |
| skip when the stop is inside normal noise (range > stop) | 59 | -76 | -1.29 | 320 | -422 | -1.32 | +76 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 65 | -70 | -1.08 | 314 | -428 | -1.36 | +70 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 156 | -401 | -2.57 | 223 | -97 | -0.44 | +401 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 165 | 38% (31-46) | -0.18 | -1.25 | -206 |  |
| 240-375 | 100 | 29% (21-39) | -1.51 | -3.03 | -303 | ▼ |
| 375-390 | 72 | 50% (39-61) | +1.50 | +0.25 | +18 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 114 | 37% (29-46) | -0.22 | -1.16 | -132 |  |
| -0.2 to 0 | 62 | 42% (30-54) | +0.36 | -1.54 | -95 |  |
| 0 to 0.2 | 82 | 37% (27-47) | -0.16 | -1.35 | -111 |  |
| > 0.2 | 121 | 41% (33-50) | +0.01 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 159 | 40% (33-48) | -0.01 | -1.38 | -219 |  |
| above VWAP | 220 | 38% (32-45) | -0.06 | -1.27 | -279 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 127 | 39% (31-47) | -0.13 | -1.09 | -138 |  |
| (0.12, 0.368] | 126 | 41% (33-50) | +0.21 | -1.09 | -137 |  |
| (0.368, 5.591] | 126 | 37% (29-46) | -0.20 | -1.77 | -223 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.137] | 125 | 49% (40-57) | +1.15 | +0.13 | +16 | ▲ |
| (0.137, 0.446] | 124 | 37% (29-46) | -0.14 | -1.65 | -204 |  |
| (0.446, 4.846] | 125 | 33% (25-41) | -0.94 | -2.26 | -283 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 127 | 43% (34-51) | +0.29 | -1.01 | -129 |  |
| (-0.572, 0.319] | 126 | 36% (28-44) | -0.21 | -1.31 | -165 |  |
| (0.319, 9.926] | 126 | 39% (31-48) | -0.20 | -1.63 | -205 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 127 | 39% (31-47) | -0.41 | -1.55 | -197 |  |
| (0.0561, 0.128] | 126 | 42% (34-51) | +0.25 | -0.94 | -119 |  |
| (0.128, 0.924] | 126 | 37% (29-45) | +0.05 | -1.45 | -183 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 127 | 43% (34-51) | +0.33 | -0.61 | -78 |  |
| (0.218, 0.349] | 126 | 39% (31-48) | -0.08 | -1.53 | -192 |  |
| (0.349, 2.663] | 126 | 36% (28-44) | -0.37 | -1.81 | -228 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.404] | 127 | 35% (28-44) | -0.33 | -1.65 | -210 |  |
| (2.404, 3.421] | 126 | 47% (38-56) | +0.91 | -0.35 | -43 |  |
| (3.421, 19.488] | 126 | 35% (27-44) | -0.70 | -1.95 | -245 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 127 | 43% (34-51) | +0.11 | -0.61 | -78 |  |
| (0.105, 0.167] | 126 | 38% (30-47) | -0.12 | -1.22 | -154 |  |
| (0.167, 0.76] | 126 | 37% (29-45) | -0.11 | -2.12 | -267 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 85 | 29% (21-40) | -1.23 | -2.00 | -170 |  |
| (-0.913, 0.658] | 84 | 48% (37-58) | +0.91 | +0.31 | +26 |  |
| (0.658, 14.989] | 84 | 43% (33-54) | +0.43 | -0.31 | -26 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 87 | 41% (32-52) | -0.05 | -0.65 | -57 |  |
| (0.546, 0.861] | 86 | 42% (32-52) | +0.13 | -0.59 | -50 |  |
| (0.861, 3.799] | 87 | 36% (26-46) | -0.20 | -1.01 | -87 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.942] | 87 | 41% (32-52) | +0.05 | -0.56 | -49 |  |
| (0.942, 1.699] | 86 | 40% (30-50) | -0.03 | -0.70 | -61 |  |
| (1.699, 9.058] | 87 | 38% (28-48) | -0.14 | -0.98 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 87 | 38% (28-48) | -0.26 | -0.83 | -73 |  |
| (0.4, 0.622] | 86 | 47% (36-57) | +0.69 | -0.04 | -3 |  |
| (0.622, 4.001] | 87 | 34% (25-45) | -0.54 | -1.37 | -119 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 192, target 96, time_stop 71, eod 20

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 127 | 40% | 18% | 37% |
| (0.105, 0.167] | 126 | 54% | 26% | 13% |
| (0.167, 0.76] | 126 | 58% | 32% | 6% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
