# Scalp signal analysis (fixed exits)

_411 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 411 | 40% (36-45) | +0.11 | -1.12 | -460 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 329 | -559 | -1.70 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 403 | -412 | -1.02 | +48 |
| skip when SPY is down on the day | 189 | -243 | -1.28 | 222 | -217 | -0.98 | +243 |
| skip when SPY is below its VWAP | 177 | -243 | -1.38 | 234 | -217 | -0.93 | +243 |
| skip when SPY fell over the last 15 min | 133 | -139 | -1.04 | 278 | -322 | -1.16 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 101 | -109 | -1.08 | 310 | -351 | -1.13 | +109 |
| skip stock not beating SPY over 15 min | 64 | -108 | -1.69 | 347 | -352 | -1.02 | +108 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 327 | -186 | -0.57 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 326 | -261 | -0.80 | +199 |
| skip when the stop is inside normal noise (range > stop) | 74 | -34 | -0.46 | 337 | -426 | -1.27 | +34 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 73 | -36 | -0.49 | 338 | -424 | -1.25 | +36 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -397 | -2.45 | 249 | -63 | -0.25 | +397 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | +0.26 | -1.20 | -60 |  |
| 60-240 | 174 | 39% (32-46) | -0.12 | -1.16 | -202 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 124 | 37% (29-46) | -0.22 | -1.16 | -144 |  |
| -0.2 to 0 | 65 | 42% (30-54) | +0.32 | -1.53 | -99 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 177 | 40% (33-47) | -0.06 | -1.38 | -243 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 137 | 39% (32-48) | -0.02 | -1.01 | -139 |  |
| (0.123, 0.37] | 137 | 41% (33-49) | +0.09 | -1.12 | -154 |  |
| (0.37, 5.591] | 137 | 40% (32-49) | +0.27 | -1.22 | -167 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.141] | 135 | 47% (38-55) | +0.82 | -0.24 | -33 |  |
| (0.141, 0.46] | 134 | 37% (29-45) | -0.19 | -1.57 | -211 |  |
| (0.46, 4.846] | 134 | 40% (32-48) | +0.03 | -1.25 | -168 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 137 | 42% (34-51) | +0.25 | -1.04 | -142 |  |
| (-0.468, 0.4] | 137 | 39% (32-48) | +0.10 | -0.94 | -129 |  |
| (0.4, 9.926] | 137 | 39% (31-47) | -0.00 | -1.38 | -189 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0579] | 137 | 39% (31-47) | -0.35 | -1.45 | -199 |  |
| (0.0579, 0.134] | 137 | 43% (35-51) | +0.30 | -0.86 | -118 |  |
| (0.134, 0.924] | 137 | 39% (31-47) | +0.39 | -1.04 | -142 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.222] | 137 | 43% (35-51) | +0.40 | -0.52 | -72 |  |
| (0.222, 0.353] | 137 | 39% (31-47) | -0.13 | -1.63 | -224 |  |
| (0.353, 2.663] | 137 | 39% (31-47) | +0.08 | -1.21 | -165 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.386] | 137 | 39% (31-47) | -0.00 | -1.23 | -169 |  |
| (2.386, 3.436] | 137 | 47% (39-56) | +1.06 | -0.21 | -28 |  |
| (3.436, 19.488] | 137 | 34% (27-43) | -0.71 | -1.92 | -263 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 137 | 45% (36-53) | +0.20 | -0.51 | -70 |  |
| (0.106, 0.173] | 137 | 39% (31-47) | +0.01 | -1.06 | -145 |  |
| (0.173, 0.76] | 137 | 37% (30-46) | +0.14 | -1.79 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.868] | 95 | 29% (21-39) | -1.24 | -2.00 | -190 | ▼ |
| (-0.868, 0.658] | 96 | 50% (40-60) | +1.22 | +0.60 | +57 | ▲ |
| (0.658, 14.989] | 94 | 45% (35-55) | +0.74 | +0.01 | +1 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.557] | 98 | 42% (33-52) | -0.06 | -0.67 | -66 |  |
| (0.557, 0.898] | 97 | 44% (35-54) | +0.50 | -0.21 | -21 |  |
| (0.898, 3.799] | 97 | 37% (28-47) | +0.09 | -0.72 | -70 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.925] | 98 | 42% (33-52) | +0.00 | -0.62 | -61 |  |
| (0.925, 1.613] | 97 | 43% (34-53) | +0.59 | -0.08 | -8 |  |
| (1.613, 9.058] | 97 | 38% (29-48) | -0.06 | -0.90 | -88 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.405] | 98 | 39% (30-49) | -0.16 | -0.74 | -72 |  |
| (0.405, 0.644] | 97 | 45% (36-55) | +0.54 | -0.20 | -19 |  |
| (0.644, 4.001] | 97 | 39% (30-49) | +0.16 | -0.67 | -65 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 206, target 109, time_stop 74, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 137 | 39% | 18% | 38% |
| (0.106, 0.173] | 137 | 53% | 28% | 12% |
| (0.173, 0.76] | 137 | 58% | 34% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
