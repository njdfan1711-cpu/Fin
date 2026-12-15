# Scalp signal analysis (fixed exits)

_409 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 409 | 40% (35-45) | +0.11 | -1.13 | -463 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 327 | -562 | -1.72 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 401 | -415 | -1.03 | +48 |
| skip when SPY is down on the day | 187 | -246 | -1.31 | 222 | -217 | -0.98 | +246 |
| skip when SPY is below its VWAP | 175 | -246 | -1.41 | 234 | -217 | -0.93 | +246 |
| skip when SPY fell over the last 15 min | 132 | -148 | -1.12 | 277 | -315 | -1.14 | +148 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 100 | -103 | -1.03 | 309 | -360 | -1.17 | +103 |
| skip stock not beating SPY over 15 min | 64 | -108 | -1.69 | 345 | -355 | -1.03 | +108 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 325 | -188 | -0.58 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 324 | -264 | -0.81 | +199 |
| skip when the stop is inside normal noise (range > stop) | 74 | -34 | -0.46 | 335 | -429 | -1.28 | +34 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 73 | -36 | -0.49 | 336 | -427 | -1.27 | +36 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -397 | -2.45 | 247 | -66 | -0.27 | +397 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | +0.26 | -1.20 | -60 |  |
| 60-240 | 172 | 38% (31-46) | -0.14 | -1.19 | -205 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 122 | 37% (29-46) | -0.26 | -1.20 | -146 |  |
| -0.2 to 0 | 65 | 42% (30-54) | +0.32 | -1.53 | -99 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 175 | 40% (33-47) | -0.08 | -1.41 | -246 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 137 | 39% (32-48) | -0.02 | -1.01 | -139 |  |
| (0.122, 0.37] | 136 | 40% (33-49) | +0.02 | -1.20 | -163 |  |
| (0.37, 5.591] | 136 | 40% (33-49) | +0.31 | -1.18 | -161 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.137] | 134 | 47% (39-55) | +0.87 | -0.14 | -18 |  |
| (0.137, 0.461] | 133 | 36% (28-45) | -0.27 | -1.72 | -228 |  |
| (0.461, 4.846] | 134 | 40% (32-48) | +0.03 | -1.25 | -168 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.467] | 137 | 43% (35-51) | +0.37 | -0.92 | -126 |  |
| (-0.467, 0.4] | 136 | 39% (31-47) | +0.02 | -1.02 | -139 |  |
| (0.4, 9.926] | 136 | 38% (30-47) | -0.08 | -1.46 | -198 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 137 | 39% (31-47) | -0.34 | -1.45 | -199 |  |
| (0.0579, 0.134] | 136 | 43% (35-52) | +0.34 | -0.83 | -113 |  |
| (0.134, 0.924] | 136 | 38% (30-47) | +0.32 | -1.12 | -152 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 137 | 43% (35-51) | +0.40 | -0.52 | -72 |  |
| (0.221, 0.352] | 136 | 39% (31-47) | -0.09 | -1.60 | -217 |  |
| (0.352, 2.663] | 136 | 38% (30-47) | +0.01 | -1.28 | -174 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 137 | 39% (31-47) | -0.00 | -1.23 | -169 |  |
| (2.381, 3.466] | 136 | 47% (39-55) | +1.03 | -0.24 | -32 |  |
| (3.466, 19.488] | 136 | 35% (27-43) | -0.72 | -1.93 | -262 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 137 | 45% (36-53) | +0.20 | -0.51 | -70 |  |
| (0.106, 0.173] | 136 | 39% (31-47) | +0.05 | -1.02 | -138 |  |
| (0.173, 0.76] | 136 | 37% (29-45) | +0.06 | -1.87 | -254 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.876] | 95 | 29% (21-39) | -1.24 | -2.00 | -190 | ▼ |
| (-0.876, 0.638] | 94 | 50% (40-60) | +1.24 | +0.61 | +57 |  |
| (0.638, 14.989] | 94 | 45% (35-55) | +0.71 | -0.02 | -1 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 97 | 42% (33-52) | -0.06 | -0.67 | -65 |  |
| (0.556, 0.899] | 96 | 44% (34-54) | +0.46 | -0.25 | -24 |  |
| (0.899, 3.799] | 97 | 37% (28-47) | +0.09 | -0.72 | -70 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.921] | 97 | 41% (32-51) | -0.03 | -0.65 | -63 |  |
| (0.921, 1.61] | 96 | 43% (33-53) | +0.42 | -0.24 | -23 |  |
| (1.61, 9.058] | 97 | 39% (30-49) | +0.11 | -0.75 | -73 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 97 | 38% (29-48) | -0.27 | -0.84 | -82 |  |
| (0.4, 0.644] | 96 | 46% (36-56) | +0.60 | -0.13 | -12 |  |
| (0.644, 4.001] | 97 | 39% (30-49) | +0.16 | -0.67 | -65 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 205, target 108, time_stop 74, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 137 | 39% | 18% | 38% |
| (0.106, 0.173] | 136 | 53% | 28% | 12% |
| (0.173, 0.76] | 136 | 58% | 34% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
