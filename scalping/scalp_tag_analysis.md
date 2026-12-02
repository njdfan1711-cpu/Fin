# Scalp signal analysis (fixed exits)

_348 tagged trades, 44 trading days (2026-10-01 to 2026-12-02). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 348 | 39% (34-44) | -0.05 | -1.38 | -481 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | -6 | -0.10 | 285 | -474 | -1.66 | +6 |
| skip first 30 min | 5 | -27 | -5.42 | 343 | -454 | -1.32 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 191 | -293 | -1.53 | +188 |
| skip when SPY is below its VWAP | 143 | -204 | -1.42 | 205 | -277 | -1.35 | +204 |
| skip when SPY fell over the last 15 min | 113 | -105 | -0.93 | 235 | -375 | -1.60 | +105 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 86 | -190 | -2.21 | 262 | -291 | -1.11 | +190 |
| skip stock not beating SPY over 15 min | 55 | -107 | -1.95 | 293 | -373 | -1.27 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -238 | -3.22 | 274 | -243 | -0.89 | +238 |
| skip volume spikes above 5x average | 74 | -170 | -2.30 | 274 | -311 | -1.13 | +170 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 296 | -425 | -1.44 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 57 | -59 | -1.04 | 291 | -421 | -1.45 | +59 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -383 | -2.63 | 202 | -97 | -0.48 | +383 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 150 | 38% (31-46) | -0.25 | -1.35 | -203 |  |
| 240-375 | 93 | 31% (23-41) | -1.27 | -2.84 | -264 |  |
| 375-390 | 63 | 48% (36-60) | +1.25 | -0.10 | -6 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 79 | 34% (25-45) | -0.34 | -1.56 | -124 |  |
| > 0.2 | 112 | 41% (32-50) | -0.13 | -1.51 | -169 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (33-49) | +0.03 | -1.42 | -204 |  |
| above VWAP | 205 | 38% (32-45) | -0.11 | -1.35 | -277 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.116] | 116 | 36% (28-45) | -0.47 | -1.46 | -169 |  |
| (0.116, 0.369] | 116 | 44% (35-53) | +0.47 | -0.88 | -102 |  |
| (0.369, 5.591] | 116 | 37% (29-46) | -0.16 | -1.80 | -209 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.124] | 115 | 46% (37-55) | +0.74 | -0.32 | -37 |  |
| (0.124, 0.444] | 114 | 39% (31-49) | +0.18 | -1.41 | -161 |  |
| (0.444, 4.846] | 114 | 33% (25-42) | -0.88 | -2.24 | -255 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.543] | 116 | 42% (34-51) | +0.22 | -1.14 | -132 |  |
| (-0.543, 0.325] | 116 | 37% (29-46) | -0.05 | -1.17 | -136 |  |
| (0.325, 9.926] | 116 | 38% (30-47) | -0.34 | -1.83 | -212 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 116 | 39% (30-48) | -0.39 | -1.58 | -183 |  |
| (0.0561, 0.127] | 116 | 43% (34-52) | +0.36 | -0.87 | -100 |  |
| (0.127, 0.924] | 116 | 35% (27-44) | -0.14 | -1.70 | -197 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 116 | 42% (34-51) | +0.22 | -0.75 | -88 |  |
| (0.223, 0.351] | 116 | 40% (31-49) | +0.01 | -1.57 | -182 |  |
| (0.351, 2.663] | 116 | 35% (27-44) | -0.40 | -1.82 | -211 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.395] | 116 | 36% (28-45) | -0.23 | -1.52 | -177 |  |
| (2.395, 3.539] | 116 | 47% (38-56) | +0.82 | -0.55 | -63 |  |
| (3.539, 19.488] | 116 | 34% (26-44) | -0.76 | -2.07 | -240 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 116 | 44% (35-53) | +0.22 | -0.50 | -58 |  |
| (0.104, 0.167] | 116 | 36% (28-45) | -0.38 | -1.53 | -177 |  |
| (0.167, 0.76] | 116 | 37% (29-46) | -0.00 | -2.12 | -246 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 75 | 31% (21-42) | -1.17 | -1.95 | -146 |  |
| (-0.793, 0.694] | 73 | 48% (37-59) | +0.92 | +0.35 | +25 |  |
| (0.694, 14.989] | 74 | 42% (31-53) | +0.31 | -0.43 | -32 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.547] | 77 | 42% (31-53) | -0.11 | -0.72 | -55 |  |
| (0.547, 0.864] | 76 | 42% (32-53) | +0.11 | -0.62 | -47 |  |
| (0.864, 3.799] | 76 | 36% (26-47) | -0.18 | -0.98 | -75 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.891] | 77 | 39% (29-50) | -0.33 | -0.93 | -72 |  |
| (0.891, 1.624] | 76 | 43% (33-55) | +0.39 | -0.29 | -22 |  |
| (1.624, 9.058] | 76 | 37% (27-48) | -0.25 | -1.09 | -83 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 77 | 36% (27-48) | -0.45 | -1.03 | -79 |  |
| (0.408, 0.624] | 76 | 49% (38-60) | +0.83 | +0.11 | +8 |  |
| (0.624, 4.001] | 76 | 34% (25-45) | -0.57 | -1.39 | -106 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 179, target 88, time_stop 65, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 116 | 40% | 18% | 37% |
| (0.104, 0.167] | 116 | 56% | 25% | 12% |
| (0.167, 0.76] | 116 | 59% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
