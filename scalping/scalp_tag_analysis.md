# Scalp signal analysis (fixed exits)

_371 tagged trades, 47 trading days (2026-10-01 to 2026-12-07). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 371 | 39% (34-44) | -0.06 | -1.34 | -499 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 71 | +8 | +0.12 | 300 | -507 | -1.69 | -8 |
| skip first 30 min | 5 | -27 | -5.42 | 366 | -472 | -1.29 | +27 |
| skip when SPY is down on the day | 170 | -219 | -1.29 | 201 | -279 | -1.39 | +219 |
| skip when SPY is below its VWAP | 153 | -211 | -1.38 | 218 | -288 | -1.32 | +211 |
| skip when SPY fell over the last 15 min | 119 | -123 | -1.03 | 252 | -376 | -1.49 | +123 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 92 | -215 | -2.33 | 279 | -284 | -1.02 | +215 |
| skip stock not beating SPY over 15 min | 59 | -106 | -1.81 | 312 | -392 | -1.26 | +106 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -251 | -3.30 | 295 | -248 | -0.84 | +251 |
| skip volume spikes above 5x average | 78 | -169 | -2.17 | 293 | -330 | -1.13 | +169 |
| skip when the stop is inside normal noise (range > stop) | 56 | -56 | -1.00 | 315 | -443 | -1.41 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 63 | -57 | -0.90 | 308 | -442 | -1.43 | +57 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 152 | -380 | -2.50 | 219 | -119 | -0.54 | +380 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 162 | 38% (31-45) | -0.27 | -1.34 | -217 |  |
| 240-375 | 96 | 30% (22-40) | -1.41 | -2.95 | -283 |  |
| 375-390 | 71 | 49% (38-61) | +1.38 | +0.12 | +8 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 111 | 37% (29-46) | -0.21 | -1.15 | -128 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 153 | 41% (33-48) | +0.02 | -1.38 | -211 |  |
| above VWAP | 218 | 38% (32-45) | -0.11 | -1.32 | -288 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 124 | 38% (30-47) | -0.24 | -1.20 | -149 |  |
| (0.118, 0.368] | 123 | 41% (33-50) | +0.25 | -1.07 | -132 |  |
| (0.368, 5.591] | 124 | 38% (30-47) | -0.18 | -1.76 | -218 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.13] | 122 | 48% (39-56) | +0.98 | -0.06 | -7 |  |
| (0.13, 0.448] | 122 | 38% (30-47) | -0.14 | -1.66 | -202 |  |
| (0.448, 4.846] | 122 | 34% (26-42) | -0.82 | -2.15 | -263 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.574] | 124 | 43% (34-52) | +0.26 | -1.06 | -131 |  |
| (-0.574, 0.285] | 123 | 37% (29-45) | -0.12 | -1.23 | -151 |  |
| (0.285, 9.926] | 124 | 38% (30-47) | -0.32 | -1.75 | -217 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 124 | 39% (31-47) | -0.41 | -1.56 | -194 |  |
| (0.056, 0.127] | 124 | 42% (34-51) | +0.23 | -0.96 | -120 |  |
| (0.127, 0.924] | 123 | 37% (29-45) | +0.00 | -1.51 | -186 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 124 | 42% (34-51) | +0.23 | -0.72 | -89 |  |
| (0.219, 0.348] | 123 | 40% (32-49) | +0.01 | -1.45 | -179 |  |
| (0.348, 2.663] | 124 | 35% (28-44) | -0.41 | -1.86 | -231 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.405] | 124 | 36% (28-45) | -0.25 | -1.58 | -196 |  |
| (2.405, 3.475] | 123 | 46% (38-55) | +0.82 | -0.45 | -55 |  |
| (3.475, 19.488] | 124 | 35% (27-43) | -0.73 | -2.00 | -247 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 124 | 42% (34-51) | +0.01 | -0.70 | -87 |  |
| (0.104, 0.167] | 123 | 37% (29-46) | -0.29 | -1.41 | -174 |  |
| (0.167, 0.76] | 124 | 38% (30-47) | +0.10 | -1.92 | -238 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.918] | 82 | 29% (21-40) | -1.26 | -2.04 | -167 |  |
| (-0.918, 0.669] | 81 | 47% (36-58) | +0.77 | +0.19 | +15 |  |
| (0.669, 14.989] | 82 | 44% (34-55) | +0.50 | -0.23 | -19 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 84 | 40% (31-51) | -0.21 | -0.82 | -69 |  |
| (0.544, 0.859] | 84 | 42% (32-52) | +0.01 | -0.71 | -59 |  |
| (0.859, 3.799] | 84 | 37% (27-48) | -0.01 | -0.80 | -67 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 84 | 40% (31-51) | -0.03 | -0.65 | -54 |  |
| (0.923, 1.674] | 84 | 40% (31-51) | +0.02 | -0.65 | -55 |  |
| (1.674, 9.058] | 84 | 38% (28-49) | -0.20 | -1.03 | -86 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.402] | 84 | 37% (27-48) | -0.42 | -1.00 | -84 |  |
| (0.402, 0.624] | 84 | 48% (37-58) | +0.77 | +0.04 | +3 |  |
| (0.624, 4.001] | 84 | 35% (25-45) | -0.55 | -1.37 | -115 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 188, target 93, time_stop 70, eod 20

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 124 | 40% | 17% | 38% |
| (0.104, 0.167] | 123 | 55% | 25% | 12% |
| (0.167, 0.76] | 124 | 56% | 33% | 6% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
