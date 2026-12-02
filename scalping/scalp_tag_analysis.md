# Scalp signal analysis (fixed exits)

_349 tagged trades, 44 trading days (2026-10-01 to 2026-12-02). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 349 | 39% (34-44) | -0.04 | -1.37 | -477 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 63 | -6 | -0.10 | 286 | -471 | -1.65 | +6 |
| skip first 30 min | 5 | -27 | -5.42 | 344 | -450 | -1.31 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 192 | -289 | -1.51 | +188 |
| skip when SPY is below its VWAP | 143 | -204 | -1.42 | 206 | -273 | -1.33 | +204 |
| skip when SPY fell over the last 15 min | 114 | -102 | -0.89 | 235 | -375 | -1.60 | +102 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 86 | -190 | -2.21 | 263 | -287 | -1.09 | +190 |
| skip stock not beating SPY over 15 min | 56 | -104 | -1.85 | 293 | -373 | -1.27 | +104 |
| skip afternoon entries (2:00-3:45 PM) | 74 | -238 | -3.22 | 275 | -239 | -0.87 | +238 |
| skip volume spikes above 5x average | 75 | -166 | -2.22 | 274 | -311 | -1.13 | +166 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 297 | -421 | -1.42 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 58 | -50 | -0.86 | 291 | -427 | -1.47 | +50 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 146 | -383 | -2.63 | 203 | -94 | -0.46 | +383 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 151 | 38% (31-46) | -0.23 | -1.32 | -199 |  |
| 240-375 | 93 | 31% (23-41) | -1.27 | -2.84 | -264 |  |
| 375-390 | 63 | 48% (36-60) | +1.25 | -0.10 | -6 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 80 | 35% (25-46) | -0.28 | -1.50 | -120 |  |
| > 0.2 | 112 | 41% (32-50) | -0.13 | -1.51 | -169 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (33-49) | +0.03 | -1.42 | -204 |  |
| above VWAP | 206 | 38% (32-45) | -0.09 | -1.33 | -273 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 117 | 37% (29-46) | -0.44 | -1.42 | -166 |  |
| (0.114, 0.368] | 116 | 44% (35-53) | +0.47 | -0.88 | -102 |  |
| (0.368, 5.591] | 116 | 37% (29-46) | -0.16 | -1.80 | -209 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.123] | 115 | 47% (38-56) | +0.82 | -0.24 | -27 |  |
| (0.123, 0.444] | 114 | 39% (30-48) | +0.03 | -1.54 | -175 |  |
| (0.444, 4.846] | 115 | 34% (26-43) | -0.78 | -2.15 | -247 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.555] | 117 | 43% (34-52) | +0.26 | -1.10 | -128 |  |
| (-0.555, 0.319] | 116 | 37% (29-46) | -0.05 | -1.17 | -136 |  |
| (0.319, 9.926] | 116 | 38% (30-47) | -0.34 | -1.83 | -212 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 117 | 39% (31-48) | -0.35 | -1.53 | -179 |  |
| (0.056, 0.127] | 116 | 43% (34-52) | +0.36 | -0.87 | -100 |  |
| (0.127, 0.924] | 116 | 35% (27-44) | -0.14 | -1.70 | -197 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 117 | 43% (34-52) | +0.25 | -0.72 | -84 |  |
| (0.223, 0.351] | 116 | 40% (31-49) | +0.01 | -1.57 | -182 |  |
| (0.351, 2.663] | 116 | 35% (27-44) | -0.40 | -1.82 | -211 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.397] | 117 | 36% (28-45) | -0.27 | -1.57 | -183 |  |
| (2.397, 3.61] | 116 | 47% (38-56) | +0.82 | -0.55 | -63 |  |
| (3.61, 19.488] | 116 | 35% (27-44) | -0.67 | -1.99 | -230 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 117 | 44% (35-53) | +0.16 | -0.57 | -66 |  |
| (0.105, 0.166] | 116 | 37% (29-46) | -0.29 | -1.42 | -165 |  |
| (0.166, 0.76] | 116 | 37% (29-46) | -0.00 | -2.12 | -246 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 75 | 31% (21-42) | -1.17 | -1.95 | -146 |  |
| (-0.793, 0.692] | 74 | 49% (38-60) | +0.97 | +0.39 | +29 |  |
| (0.692, 14.989] | 74 | 42% (31-53) | +0.31 | -0.43 | -32 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.546] | 77 | 43% (32-54) | +0.01 | -0.59 | -46 |  |
| (0.546, 0.861] | 76 | 41% (30-52) | -0.10 | -0.82 | -62 |  |
| (0.861, 3.799] | 77 | 36% (27-48) | -0.05 | -0.85 | -65 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.893] | 77 | 39% (29-50) | -0.33 | -0.93 | -72 |  |
| (0.893, 1.638] | 76 | 43% (33-55) | +0.39 | -0.29 | -22 |  |
| (1.638, 9.058] | 77 | 38% (28-49) | -0.20 | -1.03 | -79 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 77 | 38% (28-49) | -0.32 | -0.90 | -69 |  |
| (0.408, 0.622] | 76 | 47% (37-58) | +0.62 | -0.10 | -7 |  |
| (0.622, 4.001] | 77 | 35% (25-46) | -0.42 | -1.25 | -97 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 179, target 88, time_stop 66, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 117 | 40% | 18% | 37% |
| (0.105, 0.166] | 116 | 55% | 25% | 13% |
| (0.166, 0.76] | 116 | 59% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
