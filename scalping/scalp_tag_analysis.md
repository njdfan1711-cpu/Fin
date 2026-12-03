# Scalp signal analysis (fixed exits)

_355 tagged trades, 45 trading days (2026-10-01 to 2026-12-03). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 355 | 39% (34-44) | -0.06 | -1.38 | -488 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 64 | -6 | -0.09 | 291 | -483 | -1.66 | +6 |
| skip first 30 min | 5 | -27 | -5.42 | 350 | -461 | -1.32 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 198 | -301 | -1.52 | +188 |
| skip when SPY is below its VWAP | 144 | -203 | -1.41 | 211 | -285 | -1.35 | +203 |
| skip when SPY fell over the last 15 min | 117 | -110 | -0.94 | 238 | -379 | -1.59 | +110 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 88 | -193 | -2.19 | 267 | -295 | -1.11 | +193 |
| skip stock not beating SPY over 15 min | 57 | -95 | -1.66 | 298 | -394 | -1.32 | +95 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -244 | -3.26 | 280 | -244 | -0.87 | +244 |
| skip volume spikes above 5x average | 76 | -173 | -2.27 | 279 | -316 | -1.13 | +173 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 303 | -433 | -1.43 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 59 | -56 | -0.94 | 296 | -433 | -1.46 | +56 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 147 | -374 | -2.55 | 208 | -114 | -0.55 | +374 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 155 | 38% (31-46) | -0.23 | -1.32 | -204 |  |
| 240-375 | 94 | 31% (22-41) | -1.32 | -2.88 | -271 |  |
| 375-390 | 64 | 48% (37-60) | +1.25 | -0.09 | -6 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 117 | 40% (32-49) | -0.19 | -1.55 | -181 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 41% (33-49) | +0.03 | -1.41 | -203 |  |
| above VWAP | 211 | 38% (32-45) | -0.13 | -1.35 | -285 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 119 | 37% (29-46) | -0.36 | -1.34 | -159 |  |
| (0.114, 0.367] | 118 | 42% (34-51) | +0.31 | -1.03 | -122 |  |
| (0.367, 5.591] | 118 | 38% (30-47) | -0.13 | -1.76 | -207 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 117 | 46% (37-55) | +0.74 | -0.31 | -36 |  |
| (0.124, 0.442] | 116 | 39% (30-48) | +0.05 | -1.51 | -175 |  |
| (0.442, 4.846] | 117 | 34% (26-43) | -0.78 | -2.14 | -250 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.576] | 119 | 43% (34-52) | +0.25 | -1.10 | -131 |  |
| (-0.576, 0.285] | 118 | 37% (29-46) | -0.00 | -1.12 | -132 |  |
| (0.285, 9.926] | 118 | 37% (29-46) | -0.43 | -1.91 | -225 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 120 | 38% (30-47) | -0.48 | -1.65 | -198 |  |
| (0.0561, 0.127] | 117 | 44% (35-53) | +0.41 | -0.82 | -96 |  |
| (0.127, 0.924] | 118 | 36% (28-45) | -0.10 | -1.65 | -195 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 119 | 42% (34-51) | +0.18 | -0.78 | -93 |  |
| (0.223, 0.35] | 118 | 40% (31-49) | -0.02 | -1.58 | -187 |  |
| (0.35, 2.663] | 118 | 36% (28-45) | -0.35 | -1.77 | -209 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.397] | 119 | 35% (27-44) | -0.36 | -1.64 | -195 |  |
| (2.397, 3.503] | 118 | 47% (39-56) | +0.94 | -0.42 | -50 |  |
| (3.503, 19.488] | 118 | 35% (27-44) | -0.76 | -2.06 | -243 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 119 | 43% (34-52) | +0.10 | -0.61 | -73 |  |
| (0.104, 0.166] | 119 | 38% (30-47) | -0.23 | -1.33 | -158 |  |
| (0.166, 0.76] | 117 | 37% (29-46) | -0.05 | -2.20 | -257 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 78 | 29% (21-40) | -1.28 | -2.06 | -160 |  |
| (-0.793, 0.675] | 75 | 49% (38-60) | +1.09 | +0.51 | +38 |  |
| (0.675, 14.989] | 76 | 42% (32-53) | +0.24 | -0.50 | -38 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.542] | 79 | 42% (32-53) | -0.08 | -0.69 | -54 |  |
| (0.542, 0.851] | 78 | 41% (31-52) | -0.14 | -0.85 | -67 |  |
| (0.851, 3.799] | 79 | 37% (27-48) | -0.01 | -0.81 | -64 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.893] | 79 | 39% (29-50) | -0.21 | -0.82 | -65 |  |
| (0.893, 1.638] | 78 | 42% (32-53) | +0.24 | -0.44 | -34 |  |
| (1.638, 9.058] | 79 | 38% (28-49) | -0.25 | -1.08 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 79 | 38% (28-49) | -0.32 | -0.90 | -71 |  |
| (0.406, 0.617] | 78 | 46% (36-57) | +0.45 | -0.27 | -21 |  |
| (0.617, 4.001] | 79 | 35% (26-46) | -0.35 | -1.18 | -93 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 182, target 89, time_stop 67, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 119 | 40% | 18% | 37% |
| (0.104, 0.166] | 119 | 55% | 25% | 13% |
| (0.166, 0.76] | 117 | 59% | 32% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
