# Scalp signal analysis (fixed exits)

_417 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 417 | 40% (36-45) | +0.12 | -1.10 | -460 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 335 | -558 | -1.67 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 409 | -411 | -1.01 | +48 |
| skip when SPY is down on the day | 195 | -242 | -1.24 | 222 | -217 | -0.98 | +242 |
| skip when SPY is below its VWAP | 183 | -243 | -1.33 | 234 | -217 | -0.93 | +243 |
| skip when SPY fell over the last 15 min | 134 | -145 | -1.08 | 283 | -315 | -1.11 | +145 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 102 | -109 | -1.07 | 315 | -351 | -1.11 | +109 |
| skip stock not beating SPY over 15 min | 65 | -114 | -1.76 | 352 | -345 | -0.98 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 333 | -185 | -0.56 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 332 | -260 | -0.78 | +199 |
| skip when the stop is inside normal noise (range > stop) | 74 | -34 | -0.46 | 343 | -426 | -1.24 | +34 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 75 | -17 | -0.22 | 342 | -443 | -1.30 | +17 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -397 | -2.45 | 255 | -63 | -0.25 | +397 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | +0.26 | -1.20 | -60 |  |
| 60-240 | 180 | 39% (32-46) | -0.09 | -1.12 | -202 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 130 | 38% (30-46) | -0.18 | -1.10 | -143 |  |
| -0.2 to 0 | 65 | 42% (30-54) | +0.32 | -1.53 | -99 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 183 | 40% (34-48) | -0.03 | -1.33 | -243 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 139 | 39% (31-47) | -0.10 | -1.09 | -152 |  |
| (0.123, 0.367] | 139 | 42% (34-50) | +0.23 | -0.94 | -131 |  |
| (0.367, 5.591] | 139 | 40% (33-49) | +0.24 | -1.27 | -177 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.141] | 137 | 47% (39-55) | +0.84 | -0.22 | -29 |  |
| (0.141, 0.46] | 136 | 37% (29-45) | -0.15 | -1.53 | -208 |  |
| (0.46, 4.846] | 136 | 40% (32-48) | -0.00 | -1.28 | -174 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 139 | 42% (34-50) | +0.16 | -1.11 | -155 |  |
| (-0.468, 0.395] | 139 | 40% (33-49) | +0.18 | -0.85 | -118 |  |
| (0.395, 9.926] | 139 | 39% (31-47) | +0.03 | -1.34 | -187 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 139 | 39% (31-47) | -0.37 | -1.47 | -205 |  |
| (0.0576, 0.134] | 139 | 43% (35-51) | +0.32 | -0.83 | -116 |  |
| (0.134, 0.924] | 139 | 39% (31-47) | +0.41 | -1.00 | -139 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 139 | 43% (35-51) | +0.42 | -0.49 | -68 |  |
| (0.224, 0.352] | 139 | 39% (31-47) | -0.17 | -1.59 | -222 |  |
| (0.352, 2.663] | 139 | 39% (31-47) | +0.11 | -1.22 | -170 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 139 | 40% (32-48) | +0.15 | -1.07 | -149 |  |
| (2.379, 3.366] | 139 | 47% (39-56) | +0.99 | -0.27 | -38 |  |
| (3.366, 19.488] | 139 | 34% (26-42) | -0.77 | -1.96 | -273 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 139 | 45% (37-53) | +0.21 | -0.51 | -71 |  |
| (0.106, 0.171] | 139 | 39% (31-47) | +0.00 | -1.04 | -144 |  |
| (0.171, 0.76] | 139 | 37% (30-46) | +0.15 | -1.76 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.817] | 97 | 30% (22-40) | -1.27 | -2.02 | -196 | ▼ |
| (-0.817, 0.664] | 97 | 52% (42-61) | +1.44 | +0.81 | +78 | ▲ |
| (0.664, 14.989] | 97 | 43% (34-53) | +0.59 | -0.14 | -13 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 100 | 43% (34-53) | +0.00 | -0.61 | -61 |  |
| (0.556, 0.897] | 100 | 43% (34-53) | +0.36 | -0.34 | -34 |  |
| (0.897, 3.799] | 98 | 38% (29-48) | +0.20 | -0.62 | -61 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.925] | 100 | 43% (34-53) | +0.11 | -0.51 | -51 |  |
| (0.925, 1.624] | 99 | 42% (33-52) | +0.46 | -0.21 | -20 |  |
| (1.624, 9.058] | 99 | 38% (29-48) | -0.02 | -0.86 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.405] | 100 | 39% (30-49) | -0.12 | -0.69 | -69 |  |
| (0.405, 0.631] | 99 | 46% (37-56) | +0.64 | -0.08 | -8 |  |
| (0.631, 4.001] | 99 | 38% (29-48) | +0.04 | -0.79 | -78 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 209, target 111, time_stop 75, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 139 | 40% | 18% | 37% |
| (0.106, 0.171] | 139 | 53% | 27% | 12% |
| (0.171, 0.76] | 139 | 58% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
