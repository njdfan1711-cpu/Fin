# Scalp signal analysis (fixed exits)

_354 tagged trades, 45 trading days (2026-10-01 to 2026-12-03). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 354 | 39% (34-44) | -0.06 | -1.37 | -486 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 64 | -6 | -0.09 | 290 | -480 | -1.66 | +6 |
| skip first 30 min | 5 | -27 | -5.42 | 349 | -459 | -1.31 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 197 | -298 | -1.51 | +188 |
| skip when SPY is below its VWAP | 144 | -203 | -1.41 | 210 | -283 | -1.35 | +203 |
| skip when SPY fell over the last 15 min | 116 | -107 | -0.93 | 238 | -379 | -1.59 | +107 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 87 | -196 | -2.25 | 267 | -290 | -1.09 | +196 |
| skip stock not beating SPY over 15 min | 57 | -95 | -1.66 | 297 | -391 | -1.32 | +95 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -244 | -3.26 | 279 | -242 | -0.87 | +244 |
| skip volume spikes above 5x average | 76 | -173 | -2.27 | 278 | -313 | -1.13 | +173 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 302 | -430 | -1.42 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 59 | -56 | -0.94 | 295 | -430 | -1.46 | +56 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 147 | -374 | -2.55 | 207 | -112 | -0.54 | +374 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 154 | 38% (31-46) | -0.23 | -1.31 | -202 |  |
| 240-375 | 94 | 31% (22-41) | -1.32 | -2.88 | -271 |  |
| 375-390 | 64 | 48% (37-60) | +1.25 | -0.09 | -6 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 116 | 41% (32-50) | -0.18 | -1.54 | -179 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 41% (33-49) | +0.03 | -1.41 | -203 |  |
| above VWAP | 210 | 38% (32-45) | -0.12 | -1.35 | -283 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 118 | 37% (29-46) | -0.35 | -1.33 | -157 |  |
| (0.116, 0.367] | 118 | 42% (34-51) | +0.31 | -1.03 | -122 |  |
| (0.367, 5.591] | 118 | 38% (30-47) | -0.13 | -1.76 | -207 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.126] | 117 | 47% (38-56) | +0.85 | -0.21 | -24 |  |
| (0.126, 0.442] | 116 | 39% (30-48) | -0.01 | -1.56 | -181 |  |
| (0.442, 4.846] | 116 | 34% (26-43) | -0.81 | -2.18 | -253 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.573] | 118 | 43% (35-52) | +0.26 | -1.09 | -129 |  |
| (-0.573, 0.287] | 118 | 37% (29-46) | -0.00 | -1.12 | -132 |  |
| (0.287, 9.926] | 118 | 37% (29-46) | -0.43 | -1.91 | -225 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 118 | 39% (31-48) | -0.40 | -1.57 | -186 |  |
| (0.0561, 0.127] | 118 | 43% (35-52) | +0.32 | -0.90 | -106 |  |
| (0.127, 0.924] | 118 | 36% (28-45) | -0.10 | -1.65 | -195 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 118 | 42% (34-51) | +0.20 | -0.77 | -90 |  |
| (0.223, 0.351] | 118 | 40% (31-49) | -0.02 | -1.58 | -187 |  |
| (0.351, 2.663] | 118 | 36% (28-45) | -0.35 | -1.77 | -209 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 118 | 36% (28-45) | -0.31 | -1.60 | -189 |  |
| (2.395, 3.539] | 118 | 47% (39-56) | +0.90 | -0.46 | -54 |  |
| (3.539, 19.488] | 118 | 35% (27-44) | -0.76 | -2.06 | -243 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 118 | 43% (35-52) | +0.11 | -0.60 | -71 |  |
| (0.104, 0.166] | 119 | 38% (30-47) | -0.23 | -1.33 | -158 |  |
| (0.166, 0.76] | 117 | 37% (29-46) | -0.05 | -2.20 | -257 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 77 | 30% (21-41) | -1.28 | -2.05 | -158 |  |
| (-0.793, 0.681] | 75 | 49% (38-60) | +1.09 | +0.51 | +38 |  |
| (0.681, 14.989] | 76 | 42% (32-53) | +0.24 | -0.50 | -38 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.545] | 79 | 42% (32-53) | -0.14 | -0.74 | -58 |  |
| (0.545, 0.855] | 78 | 41% (31-52) | -0.14 | -0.86 | -67 |  |
| (0.855, 3.799] | 78 | 37% (27-48) | +0.07 | -0.73 | -57 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.896] | 79 | 41% (30-52) | -0.06 | -0.68 | -54 |  |
| (0.896, 1.644] | 78 | 41% (31-52) | +0.04 | -0.64 | -50 |  |
| (1.644, 9.058] | 78 | 38% (28-50) | -0.18 | -1.00 | -78 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 79 | 38% (28-49) | -0.38 | -0.95 | -75 |  |
| (0.408, 0.618] | 78 | 47% (37-58) | +0.66 | -0.06 | -5 |  |
| (0.618, 4.001] | 78 | 35% (25-46) | -0.48 | -1.31 | -102 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 182, target 89, time_stop 66, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 118 | 41% | 18% | 36% |
| (0.104, 0.166] | 119 | 55% | 25% | 13% |
| (0.166, 0.76] | 117 | 59% | 32% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
