# Scalp signal analysis (fixed exits)

_340 tagged trades, 42 trading days (2026-10-01 to 2026-11-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 340 | 39% (34-45) | -0.02 | -1.35 | -460 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 62 | +0 | +0.01 | 278 | -460 | -1.66 | -0 |
| skip first 30 min | 5 | -27 | -5.42 | 335 | -433 | -1.29 | +27 |
| skip when SPY is down on the day | 157 | -188 | -1.20 | 183 | -272 | -1.49 | +188 |
| skip when SPY is below its VWAP | 143 | -204 | -1.42 | 197 | -256 | -1.30 | +204 |
| skip when SPY fell over the last 15 min | 112 | -115 | -1.03 | 228 | -345 | -1.51 | +115 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 84 | -168 | -2.00 | 256 | -292 | -1.14 | +168 |
| skip stock not beating SPY over 15 min | 54 | -101 | -1.87 | 286 | -359 | -1.26 | +101 |
| skip afternoon entries (2:00-3:45 PM) | 70 | -227 | -3.25 | 270 | -233 | -0.86 | +227 |
| skip volume spikes above 5x average | 73 | -179 | -2.45 | 267 | -281 | -1.05 | +179 |
| skip when the stop is inside normal noise (range > stop) | 52 | -56 | -1.07 | 288 | -404 | -1.40 | +56 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 55 | -63 | -1.14 | 285 | -397 | -1.39 | +63 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 142 | -372 | -2.62 | 198 | -88 | -0.44 | +372 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 147 | 38% (31-46) | -0.25 | -1.36 | -199 |  |
| 240-375 | 89 | 31% (23-42) | -1.25 | -2.85 | -254 |  |
| 375-390 | 62 | 48% (36-61) | +1.36 | +0.01 | +0 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 39% (30-49) | -0.01 | -0.98 | -96 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 76 | 34% (25-45) | -0.33 | -1.58 | -120 |  |
| > 0.2 | 107 | 42% (33-52) | -0.02 | -1.42 | -152 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 143 | 41% (33-49) | +0.03 | -1.42 | -204 |  |
| above VWAP | 197 | 39% (32-46) | -0.05 | -1.30 | -256 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 114 | 37% (29-46) | -0.38 | -1.37 | -156 |  |
| (0.114, 0.37] | 113 | 43% (35-53) | +0.35 | -1.06 | -119 |  |
| (0.37, 5.591] | 113 | 38% (30-47) | -0.01 | -1.64 | -185 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.128] | 112 | 46% (37-56) | +0.77 | -0.30 | -34 |  |
| (0.128, 0.444] | 111 | 39% (30-48) | +0.05 | -1.54 | -171 |  |
| (0.444, 4.846] | 112 | 35% (27-44) | -0.65 | -2.03 | -228 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.572] | 114 | 42% (33-51) | +0.18 | -1.20 | -137 |  |
| (-0.572, 0.319] | 113 | 38% (30-47) | +0.11 | -1.02 | -115 |  |
| (0.319, 9.926] | 113 | 38% (30-47) | -0.34 | -1.84 | -208 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0558] | 114 | 38% (29-47) | -0.51 | -1.71 | -195 |  |
| (0.0558, 0.126] | 113 | 44% (35-53) | +0.46 | -0.78 | -88 |  |
| (0.126, 0.924] | 113 | 36% (28-45) | +0.01 | -1.57 | -177 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 114 | 42% (33-51) | +0.18 | -0.79 | -90 |  |
| (0.223, 0.351] | 113 | 40% (31-49) | +0.02 | -1.57 | -178 |  |
| (0.351, 2.663] | 113 | 36% (28-45) | -0.25 | -1.70 | -192 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.389] | 114 | 36% (28-45) | -0.26 | -1.58 | -180 |  |
| (2.389, 3.611] | 113 | 49% (40-58) | +1.06 | -0.31 | -35 | ▲ |
| (3.611, 19.488] | 113 | 34% (26-43) | -0.84 | -2.17 | -246 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 114 | 44% (35-53) | +0.18 | -0.55 | -63 |  |
| (0.105, 0.167] | 113 | 37% (29-46) | -0.24 | -1.37 | -155 |  |
| (0.167, 0.76] | 113 | 37% (29-46) | +0.01 | -2.14 | -242 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.876] | 72 | 32% (22-43) | -0.97 | -1.76 | -127 |  |
| (-0.876, 0.658] | 71 | 46% (35-58) | +0.65 | +0.10 | +7 |  |
| (0.658, 14.989] | 71 | 44% (33-55) | +0.56 | -0.17 | -12 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.549] | 74 | 42% (31-53) | -0.09 | -0.70 | -52 |  |
| (0.549, 0.887] | 73 | 44% (33-55) | +0.25 | -0.45 | -33 |  |
| (0.887, 3.799] | 74 | 35% (25-46) | -0.16 | -0.96 | -71 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.9] | 74 | 41% (30-52) | -0.11 | -0.71 | -52 |  |
| (0.9, 1.661] | 73 | 44% (33-55) | +0.42 | -0.25 | -18 |  |
| (1.661, 9.058] | 74 | 36% (26-48) | -0.32 | -1.16 | -86 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 74 | 38% (28-49) | -0.23 | -0.80 | -59 |  |
| (0.406, 0.624] | 73 | 48% (37-59) | +0.66 | -0.06 | -5 |  |
| (0.624, 4.001] | 74 | 35% (25-46) | -0.43 | -1.25 | -93 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 51%
- Exit mix: stop 173, target 86, time_stop 65, eod 16

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 114 | 39% | 18% | 38% |
| (0.105, 0.167] | 113 | 55% | 26% | 12% |
| (0.167, 0.76] | 113 | 58% | 33% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
