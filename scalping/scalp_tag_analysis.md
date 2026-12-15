# Scalp signal analysis (fixed exits)

_408 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 408 | 40% (35-45) | +0.08 | -1.16 | -472 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 326 | -570 | -1.75 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 400 | -423 | -1.06 | +48 |
| skip when SPY is down on the day | 186 | -254 | -1.37 | 222 | -217 | -0.98 | +254 |
| skip when SPY is below its VWAP | 174 | -255 | -1.46 | 234 | -217 | -0.93 | +255 |
| skip when SPY fell over the last 15 min | 132 | -148 | -1.12 | 276 | -324 | -1.17 | +148 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 100 | -118 | -1.18 | 308 | -354 | -1.15 | +118 |
| skip stock not beating SPY over 15 min | 64 | -108 | -1.69 | 344 | -364 | -1.06 | +108 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 324 | -197 | -0.61 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 323 | -272 | -0.84 | +199 |
| skip when the stop is inside normal noise (range > stop) | 73 | -42 | -0.58 | 335 | -429 | -1.28 | +42 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 72 | -45 | -0.62 | 336 | -427 | -1.27 | +45 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 161 | -406 | -2.52 | 247 | -66 | -0.27 | +406 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | +0.26 | -1.20 | -60 |  |
| 60-240 | 171 | 38% (31-45) | -0.20 | -1.25 | -214 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 121 | 36% (28-45) | -0.34 | -1.28 | -155 |  |
| -0.2 to 0 | 65 | 42% (30-54) | +0.32 | -1.53 | -99 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 174 | 40% (33-47) | -0.14 | -1.46 | -255 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 136 | 39% (31-47) | -0.09 | -1.04 | -141 |  |
| (0.122, 0.37] | 136 | 41% (33-50) | +0.14 | -1.14 | -155 |  |
| (0.37, 5.591] | 136 | 40% (32-48) | +0.20 | -1.29 | -176 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 134 | 47% (39-55) | +0.87 | -0.14 | -18 |  |
| (0.135, 0.46] | 133 | 36% (28-45) | -0.27 | -1.72 | -228 |  |
| (0.46, 4.846] | 133 | 39% (31-48) | -0.04 | -1.33 | -177 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 136 | 43% (35-51) | +0.30 | -1.00 | -135 |  |
| (-0.468, 0.398] | 136 | 39% (31-47) | +0.02 | -1.02 | -139 |  |
| (0.398, 9.926] | 136 | 38% (30-47) | -0.08 | -1.45 | -197 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 136 | 39% (31-47) | -0.30 | -1.42 | -193 |  |
| (0.0579, 0.134] | 136 | 43% (35-51) | +0.23 | -0.94 | -128 |  |
| (0.134, 0.924] | 136 | 38% (30-47) | +0.32 | -1.11 | -150 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 136 | 43% (35-52) | +0.44 | -0.48 | -65 |  |
| (0.221, 0.352] | 136 | 39% (31-47) | -0.09 | -1.54 | -209 |  |
| (0.352, 2.663] | 136 | 38% (30-46) | -0.11 | -1.45 | -198 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 136 | 39% (31-47) | +0.04 | -1.19 | -162 |  |
| (2.381, 3.478] | 136 | 46% (38-55) | +0.92 | -0.35 | -47 |  |
| (3.478, 19.488] | 136 | 35% (27-43) | -0.72 | -1.93 | -262 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 136 | 44% (36-53) | +0.17 | -0.54 | -74 |  |
| (0.106, 0.173] | 136 | 39% (31-47) | +0.01 | -1.06 | -144 |  |
| (0.173, 0.76] | 136 | 37% (29-45) | +0.06 | -1.86 | -253 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.879] | 94 | 29% (21-39) | -1.36 | -2.12 | -199 | ▼ |
| (-0.879, 0.644] | 94 | 50% (40-60) | +1.24 | +0.61 | +57 | ▲ |
| (0.644, 14.989] | 94 | 45% (35-55) | +0.71 | -0.02 | -1 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 97 | 42% (33-52) | -0.06 | -0.67 | -65 |  |
| (0.556, 0.898] | 96 | 44% (34-54) | +0.46 | -0.25 | -24 |  |
| (0.898, 3.799] | 96 | 36% (28-46) | -0.01 | -0.82 | -79 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 97 | 41% (32-51) | -0.03 | -0.65 | -63 |  |
| (0.918, 1.605] | 96 | 43% (33-53) | +0.42 | -0.24 | -23 |  |
| (1.605, 9.058] | 96 | 39% (29-49) | +0.00 | -0.85 | -81 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 97 | 38% (29-48) | -0.27 | -0.84 | -82 |  |
| (0.398, 0.644] | 96 | 46% (36-56) | +0.60 | -0.13 | -12 |  |
| (0.644, 4.001] | 96 | 39% (29-49) | +0.06 | -0.77 | -74 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 205, target 107, time_stop 74, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 136 | 40% | 18% | 38% |
| (0.106, 0.173] | 136 | 53% | 27% | 12% |
| (0.173, 0.76] | 136 | 58% | 34% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
