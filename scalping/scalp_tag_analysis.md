# Scalp signal analysis (fixed exits)

_414 tagged trades, 53 trading days (2026-10-01 to 2026-12-15). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 414 | 40% (36-45) | +0.13 | -1.10 | -457 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 332 | -555 | -1.67 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 406 | -408 | -1.01 | +48 |
| skip when SPY is down on the day | 192 | -239 | -1.25 | 222 | -217 | -0.98 | +239 |
| skip when SPY is below its VWAP | 180 | -240 | -1.33 | 234 | -217 | -0.93 | +240 |
| skip when SPY fell over the last 15 min | 133 | -139 | -1.04 | 281 | -318 | -1.13 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 102 | -109 | -1.07 | 312 | -348 | -1.11 | +109 |
| skip stock not beating SPY over 15 min | 65 | -114 | -1.76 | 349 | -342 | -0.98 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 330 | -182 | -0.55 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 329 | -257 | -0.78 | +199 |
| skip when the stop is inside normal noise (range > stop) | 74 | -34 | -0.46 | 340 | -423 | -1.24 | +34 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 74 | -26 | -0.35 | 340 | -430 | -1.27 | +26 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -397 | -2.45 | 252 | -60 | -0.24 | +397 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 50 | 40% (28-54) | +0.26 | -1.20 | -60 |  |
| 60-240 | 177 | 39% (32-46) | -0.09 | -1.12 | -199 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 127 | 38% (30-46) | -0.17 | -1.10 | -140 |  |
| -0.2 to 0 | 65 | 42% (30-54) | +0.32 | -1.53 | -99 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 180 | 41% (34-48) | -0.02 | -1.33 | -240 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 138 | 39% (31-47) | -0.06 | -1.05 | -146 |  |
| (0.123, 0.369] | 138 | 42% (34-50) | +0.21 | -0.96 | -133 |  |
| (0.369, 5.591] | 138 | 40% (32-48) | +0.23 | -1.29 | -178 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 136 | 47% (39-55) | +0.83 | -0.23 | -31 |  |
| (0.143, 0.46] | 135 | 36% (29-45) | -0.17 | -1.55 | -210 |  |
| (0.46, 4.846] | 135 | 40% (32-48) | +0.04 | -1.24 | -168 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.468] | 138 | 42% (34-50) | +0.21 | -1.08 | -148 |  |
| (-0.468, 0.398] | 138 | 40% (32-48) | +0.10 | -0.93 | -129 |  |
| (0.398, 9.926] | 138 | 39% (31-47) | +0.07 | -1.30 | -179 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 138 | 38% (31-47) | -0.45 | -1.56 | -215 |  |
| (0.0576, 0.134] | 138 | 43% (35-52) | +0.37 | -0.79 | -109 |  |
| (0.134, 0.924] | 138 | 39% (31-47) | +0.46 | -0.96 | -133 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 138 | 43% (35-51) | +0.35 | -0.56 | -78 |  |
| (0.223, 0.352] | 138 | 40% (32-48) | -0.01 | -1.44 | -199 |  |
| (0.352, 2.663] | 138 | 38% (31-47) | +0.03 | -1.30 | -180 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.386] | 138 | 39% (31-47) | +0.08 | -1.15 | -159 |  |
| (2.386, 3.436] | 138 | 48% (40-56) | +1.06 | -0.20 | -28 |  |
| (3.436, 19.488] | 138 | 34% (27-42) | -0.75 | -1.95 | -270 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 139 | 45% (37-53) | +0.21 | -0.51 | -71 |  |
| (0.106, 0.172] | 137 | 39% (32-48) | +0.08 | -0.97 | -133 |  |
| (0.172, 0.76] | 138 | 37% (29-45) | +0.09 | -1.83 | -253 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.868] | 96 | 30% (22-40) | -1.22 | -1.98 | -190 | ▼ |
| (-0.868, 0.658] | 97 | 51% (41-60) | +1.32 | +0.69 | +67 | ▲ |
| (0.658, 14.989] | 95 | 44% (35-54) | +0.67 | -0.06 | -5 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.555] | 99 | 42% (33-52) | -0.10 | -0.72 | -71 |  |
| (0.555, 0.897] | 98 | 44% (34-54) | +0.49 | -0.21 | -21 |  |
| (0.897, 3.799] | 98 | 38% (29-48) | +0.20 | -0.62 | -61 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 99 | 42% (33-52) | +0.09 | -0.54 | -53 |  |
| (0.918, 1.613] | 98 | 44% (34-54) | +0.61 | -0.06 | -6 |  |
| (1.613, 9.058] | 98 | 38% (29-48) | -0.12 | -0.96 | -94 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.405] | 99 | 39% (30-49) | -0.06 | -0.63 | -63 |  |
| (0.405, 0.644] | 98 | 46% (36-56) | +0.54 | -0.19 | -19 |  |
| (0.644, 4.001] | 98 | 39% (30-49) | +0.10 | -0.73 | -72 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 207, target 110, time_stop 75, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 139 | 40% | 18% | 37% |
| (0.106, 0.172] | 137 | 53% | 28% | 12% |
| (0.172, 0.76] | 138 | 58% | 34% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
