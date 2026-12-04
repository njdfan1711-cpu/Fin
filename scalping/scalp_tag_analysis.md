# Scalp signal analysis (fixed exits)

_358 tagged trades, 45 trading days (2026-10-01 to 2026-12-03). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 358 | 40% (35-45) | +0.00 | -1.31 | -467 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +15 | +0.23 | 291 | -483 | -1.66 | -15 |
| skip first 30 min | 5 | -27 | -5.42 | 353 | -440 | -1.25 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 201 | -279 | -1.39 | +188 |
| skip when SPY is below its VWAP | 144 | -203 | -1.41 | 214 | -264 | -1.23 | +203 |
| skip when SPY fell over the last 15 min | 117 | -110 | -0.94 | 241 | -358 | -1.48 | +110 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 88 | -191 | -2.17 | 270 | -276 | -1.02 | +191 |
| skip stock not beating SPY over 15 min | 57 | -95 | -1.66 | 301 | -373 | -1.24 | +95 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -244 | -3.26 | 283 | -223 | -0.79 | +244 |
| skip volume spikes above 5x average | 76 | -173 | -2.27 | 282 | -295 | -1.04 | +173 |
| skip when the stop is inside normal noise (range > stop) | 54 | -44 | -0.81 | 304 | -424 | -1.39 | +44 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 60 | -38 | -0.63 | 298 | -430 | -1.44 | +38 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 148 | -367 | -2.48 | 210 | -100 | -0.48 | +367 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 155 | 38% (31-46) | -0.23 | -1.32 | -204 |  |
| 240-375 | 94 | 31% (22-41) | -1.32 | -2.88 | -271 |  |
| 375-390 | 67 | 51% (39-62) | +1.53 | +0.23 | +15 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 41% (33-49) | +0.03 | -1.41 | -203 |  |
| above VWAP | 214 | 39% (33-45) | -0.02 | -1.23 | -264 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 120 | 38% (29-46) | -0.27 | -1.25 | -150 |  |
| (0.114, 0.367] | 119 | 43% (34-52) | +0.37 | -0.96 | -115 |  |
| (0.367, 5.591] | 119 | 39% (30-48) | -0.09 | -1.70 | -203 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.123] | 118 | 47% (39-56) | +0.94 | -0.11 | -13 |  |
| (0.123, 0.442] | 117 | 38% (30-48) | +0.00 | -1.55 | -181 |  |
| (0.442, 4.846] | 118 | 35% (27-44) | -0.73 | -2.08 | -245 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 120 | 42% (34-51) | +0.20 | -1.14 | -137 |  |
| (-0.572, 0.291] | 119 | 38% (30-47) | +0.08 | -1.04 | -123 |  |
| (0.291, 9.926] | 119 | 39% (30-48) | -0.27 | -1.74 | -207 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 121 | 39% (31-48) | -0.40 | -1.56 | -189 |  |
| (0.0561, 0.128] | 118 | 43% (35-52) | +0.35 | -0.87 | -103 |  |
| (0.128, 0.924] | 119 | 37% (29-46) | +0.07 | -1.48 | -176 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 120 | 42% (34-51) | +0.26 | -0.70 | -84 |  |
| (0.223, 0.351] | 119 | 39% (31-48) | -0.07 | -1.63 | -193 |  |
| (0.351, 2.663] | 119 | 37% (29-46) | -0.19 | -1.60 | -190 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.39] | 120 | 37% (29-46) | -0.20 | -1.47 | -177 |  |
| (2.39, 3.502] | 119 | 48% (39-57) | +1.01 | -0.34 | -41 |  |
| (3.502, 19.488] | 119 | 34% (27-43) | -0.81 | -2.10 | -250 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 120 | 42% (34-51) | +0.05 | -0.68 | -81 |  |
| (0.105, 0.166] | 119 | 39% (30-48) | -0.10 | -1.18 | -141 |  |
| (0.166, 0.76] | 119 | 38% (30-47) | +0.06 | -2.06 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 78 | 29% (21-40) | -1.28 | -2.06 | -160 |  |
| (-0.793, 0.696] | 77 | 48% (37-59) | +0.91 | +0.33 | +25 |  |
| (0.696, 14.989] | 77 | 45% (35-57) | +0.69 | -0.05 | -4 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 80 | 41% (31-52) | -0.16 | -0.76 | -61 |  |
| (0.546, 0.856] | 79 | 42% (32-53) | -0.01 | -0.73 | -58 |  |
| (0.856, 3.799] | 80 | 39% (29-50) | +0.23 | -0.56 | -45 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.893] | 80 | 40% (30-51) | -0.09 | -0.70 | -56 |  |
| (0.893, 1.638] | 79 | 43% (33-54) | +0.31 | -0.37 | -30 |  |
| (1.638, 9.058] | 80 | 39% (29-50) | -0.15 | -0.97 | -78 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 80 | 38% (28-48) | -0.39 | -0.97 | -77 |  |
| (0.408, 0.622] | 79 | 48% (37-59) | +0.77 | +0.05 | +4 |  |
| (0.622, 4.001] | 80 | 36% (27-47) | -0.30 | -1.13 | -90 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 182, target 91, time_stop 67, eod 18

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 120 | 41% | 18% | 37% |
| (0.105, 0.166] | 119 | 54% | 26% | 13% |
| (0.166, 0.76] | 119 | 58% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
