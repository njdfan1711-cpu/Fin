# Scalp signal analysis (fixed exits)

_361 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 361 | 39% (34-44) | -0.04 | -1.34 | -485 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +15 | +0.23 | 294 | -500 | -1.70 | -15 |
| skip first 30 min | 5 | -27 | -5.42 | 356 | -457 | -1.29 | +27 |
| skip when SPY is down on the day | 160 | -205 | -1.28 | 201 | -279 | -1.39 | +205 |
| skip when SPY is below its VWAP | 145 | -210 | -1.45 | 216 | -274 | -1.27 | +210 |
| skip when SPY fell over the last 15 min | 117 | -110 | -0.94 | 244 | -375 | -1.54 | +110 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 89 | -198 | -2.22 | 272 | -287 | -1.05 | +198 |
| skip stock not beating SPY over 15 min | 57 | -95 | -1.66 | 304 | -390 | -1.28 | +95 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -251 | -3.30 | 285 | -233 | -0.82 | +251 |
| skip volume spikes above 5x average | 76 | -173 | -2.27 | 285 | -312 | -1.09 | +173 |
| skip when the stop is inside normal noise (range > stop) | 54 | -44 | -0.81 | 307 | -441 | -1.44 | +44 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 61 | -44 | -0.72 | 300 | -441 | -1.47 | +44 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 150 | -381 | -2.54 | 211 | -104 | -0.49 | +381 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 157 | 38% (30-45) | -0.29 | -1.37 | -215 |  |
| 240-375 | 95 | 31% (22-40) | -1.37 | -2.92 | -278 |  |
| 375-390 | 67 | 51% (39-62) | +1.53 | +0.23 | +15 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 101 | 38% (29-47) | -0.16 | -1.13 | -114 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 145 | 41% (33-49) | -0.01 | -1.45 | -210 |  |
| above VWAP | 216 | 38% (32-45) | -0.06 | -1.27 | -274 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 121 | 38% (30-47) | -0.24 | -1.22 | -147 |  |
| (0.117, 0.367] | 120 | 42% (33-51) | +0.27 | -1.07 | -128 |  |
| (0.367, 5.591] | 120 | 38% (30-47) | -0.13 | -1.75 | -209 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 119 | 47% (38-56) | +0.88 | -0.17 | -20 |  |
| (0.124, 0.444] | 118 | 39% (31-48) | +0.05 | -1.49 | -176 |  |
| (0.444, 4.846] | 119 | 34% (26-42) | -0.84 | -2.20 | -262 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.555] | 121 | 42% (34-51) | +0.15 | -1.18 | -142 |  |
| (-0.555, 0.285] | 120 | 38% (29-46) | +0.05 | -1.07 | -129 |  |
| (0.285, 9.926] | 120 | 38% (30-47) | -0.31 | -1.78 | -213 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 121 | 39% (31-48) | -0.40 | -1.56 | -189 |  |
| (0.0561, 0.128] | 120 | 42% (34-51) | +0.27 | -0.94 | -113 |  |
| (0.128, 0.924] | 120 | 37% (29-46) | +0.02 | -1.52 | -183 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 121 | 42% (34-51) | +0.24 | -0.72 | -88 |  |
| (0.221, 0.35] | 120 | 39% (31-48) | -0.12 | -1.67 | -200 |  |
| (0.35, 2.663] | 120 | 37% (29-46) | -0.23 | -1.64 | -197 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.397] | 121 | 36% (28-45) | -0.25 | -1.52 | -183 |  |
| (2.397, 3.502] | 120 | 48% (39-56) | +0.96 | -0.40 | -48 |  |
| (3.502, 19.488] | 120 | 34% (26-43) | -0.82 | -2.11 | -253 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 121 | 42% (34-51) | +0.02 | -0.69 | -83 |  |
| (0.104, 0.166] | 121 | 38% (30-47) | -0.20 | -1.29 | -156 |  |
| (0.166, 0.76] | 119 | 38% (30-47) | +0.06 | -2.06 | -245 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 80 | 29% (20-39) | -1.39 | -2.18 | -174 |  |
| (-0.793, 0.696] | 77 | 48% (37-59) | +0.91 | +0.33 | +25 |  |
| (0.696, 14.989] | 78 | 45% (34-56) | +0.64 | -0.09 | -7 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.542] | 81 | 41% (31-52) | -0.19 | -0.80 | -65 |  |
| (0.542, 0.851] | 80 | 41% (31-52) | -0.09 | -0.81 | -65 |  |
| (0.851, 3.799] | 81 | 38% (28-49) | +0.16 | -0.64 | -52 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.893] | 81 | 40% (30-50) | -0.12 | -0.74 | -60 |  |
| (0.893, 1.661] | 80 | 42% (32-53) | +0.23 | -0.45 | -36 |  |
| (1.661, 9.058] | 81 | 38% (28-49) | -0.22 | -1.05 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 81 | 37% (27-48) | -0.43 | -1.00 | -81 |  |
| (0.408, 0.622] | 80 | 48% (37-58) | +0.69 | -0.04 | -3 |  |
| (0.622, 4.001] | 81 | 36% (26-47) | -0.37 | -1.20 | -97 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 184, target 91, time_stop 68, eod 18

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 121 | 40% | 17% | 37% |
| (0.104, 0.166] | 121 | 55% | 26% | 12% |
| (0.166, 0.76] | 119 | 58% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
