# Scalp signal analysis (fixed exits)

_364 tagged trades, 46 trading days (2026-10-01 to 2026-12-04). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 364 | 39% (34-44) | -0.08 | -1.38 | -503 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 67 | +15 | +0.23 | 297 | -518 | -1.75 | -15 |
| skip first 30 min | 5 | -27 | -5.42 | 359 | -476 | -1.33 | +27 |
| skip when SPY is down on the day | 163 | -224 | -1.37 | 201 | -279 | -1.39 | +224 |
| skip when SPY is below its VWAP | 146 | -216 | -1.48 | 218 | -288 | -1.32 | +216 |
| skip when SPY fell over the last 15 min | 119 | -123 | -1.03 | 245 | -380 | -1.55 | +123 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 90 | -195 | -2.17 | 274 | -308 | -1.12 | +195 |
| skip stock not beating SPY over 15 min | 57 | -95 | -1.66 | 307 | -408 | -1.33 | +95 |
| skip afternoon entries (2:00-3:45 PM) | 76 | -251 | -3.30 | 288 | -252 | -0.87 | +251 |
| skip volume spikes above 5x average | 77 | -179 | -2.32 | 287 | -324 | -1.13 | +179 |
| skip when the stop is inside normal noise (range > stop) | 55 | -51 | -0.92 | 309 | -453 | -1.46 | +51 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 61 | -44 | -0.72 | 303 | -460 | -1.52 | +44 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 151 | -388 | -2.57 | 213 | -115 | -0.54 | +388 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 48% (33-62) | +1.39 | -0.18 | -8 |  |
| 60-240 | 159 | 37% (30-45) | -0.36 | -1.43 | -228 |  |
| 240-375 | 96 | 30% (22-40) | -1.41 | -2.95 | -283 |  |
| 375-390 | 67 | 51% (39-62) | +1.53 | +0.23 | +15 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 104 | 37% (28-46) | -0.31 | -1.27 | -132 |  |
| -0.2 to 0 | 59 | 42% (31-55) | +0.40 | -1.55 | -91 |  |
| 0 to 0.2 | 81 | 36% (26-47) | -0.27 | -1.48 | -120 |  |
| > 0.2 | 120 | 42% (33-51) | +0.00 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 146 | 40% (33-49) | -0.04 | -1.48 | -216 |  |
| above VWAP | 218 | 38% (32-45) | -0.11 | -1.32 | -288 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 122 | 38% (30-47) | -0.29 | -1.26 | -154 |  |
| (0.12, 0.367] | 121 | 41% (33-50) | +0.22 | -1.09 | -132 |  |
| (0.367, 5.591] | 121 | 38% (30-47) | -0.18 | -1.79 | -216 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.128] | 120 | 48% (39-56) | +0.96 | -0.09 | -11 |  |
| (0.128, 0.444] | 119 | 38% (30-47) | -0.13 | -1.65 | -196 |  |
| (0.444, 4.846] | 120 | 33% (26-42) | -0.89 | -2.24 | -269 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.56] | 122 | 42% (33-51) | +0.10 | -1.22 | -149 |  |
| (-0.56, 0.285] | 122 | 37% (29-46) | -0.04 | -1.16 | -141 |  |
| (0.285, 9.926] | 120 | 38% (30-47) | -0.31 | -1.78 | -213 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 122 | 39% (30-47) | -0.44 | -1.60 | -195 |  |
| (0.056, 0.127] | 121 | 42% (34-51) | +0.23 | -0.98 | -118 |  |
| (0.127, 0.924] | 121 | 36% (28-45) | -0.03 | -1.57 | -189 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 122 | 42% (33-51) | +0.19 | -0.76 | -93 |  |
| (0.219, 0.35] | 121 | 39% (31-48) | -0.17 | -1.71 | -207 |  |
| (0.35, 2.663] | 121 | 36% (28-45) | -0.28 | -1.69 | -204 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.404] | 122 | 36% (28-45) | -0.29 | -1.62 | -198 |  |
| (2.404, 3.503] | 121 | 47% (38-56) | +0.90 | -0.39 | -47 |  |
| (3.503, 19.488] | 121 | 34% (26-43) | -0.86 | -2.13 | -258 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 122 | 42% (33-51) | -0.02 | -0.73 | -89 |  |
| (0.104, 0.166] | 122 | 38% (30-47) | -0.25 | -1.33 | -163 |  |
| (0.166, 0.76] | 120 | 38% (29-46) | +0.01 | -2.10 | -252 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.864] | 80 | 29% (20-39) | -1.38 | -2.17 | -174 |  |
| (-0.864, 0.692] | 79 | 47% (36-58) | +0.74 | +0.16 | +12 |  |
| (0.692, 14.989] | 79 | 44% (34-55) | +0.55 | -0.17 | -14 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.536] | 82 | 39% (29-50) | -0.44 | -1.05 | -86 |  |
| (0.536, 0.851] | 81 | 42% (32-53) | +0.04 | -0.68 | -55 |  |
| (0.851, 3.799] | 82 | 38% (28-49) | +0.09 | -0.71 | -59 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.903] | 82 | 40% (30-51) | +0.00 | -0.62 | -50 |  |
| (0.903, 1.661] | 81 | 41% (31-52) | -0.03 | -0.70 | -57 |  |
| (1.661, 9.058] | 82 | 38% (28-49) | -0.29 | -1.12 | -92 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 82 | 37% (27-47) | -0.48 | -1.05 | -86 |  |
| (0.406, 0.622] | 81 | 47% (36-58) | +0.61 | -0.12 | -9 |  |
| (0.622, 4.001] | 82 | 35% (26-46) | -0.44 | -1.27 | -104 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.15% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 25% of trades
- Reached +0.5% at some point: 4% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 52%
- Exit mix: stop 186, target 91, time_stop 69, eod 18

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 122 | 40% | 17% | 38% |
| (0.104, 0.166] | 122 | 55% | 25% | 12% |
| (0.166, 0.76] | 120 | 58% | 32% | 7% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
