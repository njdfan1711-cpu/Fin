# Scalp signal analysis (fixed exits)

_402 tagged trades, 52 trading days (2026-10-01 to 2026-12-14). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 402 | 40% (35-45) | +0.09 | -1.15 | -463 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 320 | -562 | -1.76 | -99 |
| skip first 30 min | 6 | -34 | -5.62 | 396 | -429 | -1.08 | +34 |
| skip when SPY is down on the day | 181 | -236 | -1.30 | 221 | -227 | -1.03 | +236 |
| skip when SPY is below its VWAP | 168 | -246 | -1.47 | 234 | -217 | -0.93 | +246 |
| skip when SPY fell over the last 15 min | 128 | -136 | -1.06 | 274 | -327 | -1.19 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 99 | -127 | -1.29 | 303 | -336 | -1.11 | +127 |
| skip stock not beating SPY over 15 min | 63 | -101 | -1.60 | 339 | -362 | -1.07 | +101 |
| skip afternoon entries (2:00-3:45 PM) | 83 | -285 | -3.43 | 319 | -178 | -0.56 | +285 |
| skip volume spikes above 5x average | 83 | -185 | -2.23 | 319 | -278 | -0.87 | +185 |
| skip when the stop is inside normal noise (range > stop) | 71 | -28 | -0.39 | 331 | -435 | -1.31 | +28 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 71 | -4 | -0.06 | 331 | -459 | -1.39 | +4 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 159 | -391 | -2.46 | 243 | -72 | -0.30 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 46 | 43% (30-58) | +0.78 | -0.69 | -32 |  |
| 60-240 | 171 | 38% (31-45) | -0.20 | -1.25 | -214 |  |
| 240-375 | 103 | 29% (21-39) | -1.57 | -3.07 | -316 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 37% (29-46) | -0.29 | -1.23 | -144 |  |
| -0.2 to 0 | 64 | 42% (31-54) | +0.42 | -1.44 | -92 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 130 | 42% (33-50) | +0.02 | -1.25 | -163 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 168 | 40% (33-47) | -0.13 | -1.47 | -246 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 134 | 39% (31-47) | -0.13 | -1.07 | -143 |  |
| (0.122, 0.369] | 134 | 42% (34-50) | +0.22 | -1.03 | -138 |  |
| (0.369, 5.591] | 134 | 40% (32-48) | +0.17 | -1.36 | -182 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.139] | 132 | 47% (39-55) | +0.85 | -0.16 | -21 |  |
| (0.139, 0.46] | 132 | 36% (29-45) | -0.23 | -1.68 | -222 |  |
| (0.46, 4.846] | 132 | 39% (31-47) | -0.12 | -1.41 | -186 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.486] | 134 | 43% (34-51) | +0.26 | -1.04 | -139 |  |
| (-0.486, 0.384] | 134 | 39% (31-47) | +0.03 | -1.02 | -137 |  |
| (0.384, 9.926] | 134 | 39% (31-47) | -0.02 | -1.40 | -187 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0576] | 134 | 38% (30-47) | -0.46 | -1.58 | -212 |  |
| (0.0576, 0.132] | 134 | 44% (36-52) | +0.43 | -0.71 | -95 |  |
| (0.132, 0.924] | 134 | 38% (30-47) | +0.29 | -1.17 | -156 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 134 | 43% (35-52) | +0.42 | -0.50 | -68 |  |
| (0.219, 0.351] | 134 | 39% (31-47) | -0.12 | -1.58 | -212 |  |
| (0.351, 2.663] | 134 | 38% (30-47) | -0.03 | -1.37 | -184 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.386] | 134 | 39% (31-47) | +0.01 | -1.23 | -165 |  |
| (2.386, 3.436] | 134 | 47% (39-55) | +0.98 | -0.30 | -40 |  |
| (3.436, 19.488] | 134 | 34% (27-43) | -0.72 | -1.93 | -258 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 134 | 45% (37-53) | +0.27 | -0.45 | -60 |  |
| (0.106, 0.171] | 134 | 37% (30-46) | -0.26 | -1.33 | -178 |  |
| (0.171, 0.76] | 134 | 38% (30-47) | +0.26 | -1.68 | -225 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.912] | 92 | 29% (21-39) | -1.27 | -2.02 | -186 | ▼ |
| (-0.912, 0.629] | 92 | 51% (41-61) | +1.40 | +0.79 | +73 | ▲ |
| (0.629, 14.989] | 92 | 43% (34-54) | +0.49 | -0.23 | -21 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 95 | 42% (33-52) | -0.10 | -0.71 | -68 |  |
| (0.552, 0.897] | 95 | 42% (33-52) | +0.18 | -0.53 | -50 |  |
| (0.897, 3.799] | 93 | 39% (29-49) | +0.35 | -0.45 | -42 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.918] | 95 | 42% (33-52) | +0.10 | -0.51 | -48 |  |
| (0.918, 1.613] | 94 | 44% (34-54) | +0.54 | -0.12 | -11 |  |
| (1.613, 9.058] | 94 | 37% (28-47) | -0.21 | -1.06 | -100 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 95 | 37% (28-47) | -0.39 | -0.97 | -92 |  |
| (0.397, 0.628] | 94 | 48% (38-58) | +0.81 | +0.09 | +9 |  |
| (0.628, 4.001] | 94 | 38% (29-48) | +0.01 | -0.81 | -76 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 201, target 105, time_stop 74, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 134 | 39% | 18% | 38% |
| (0.106, 0.171] | 134 | 54% | 25% | 13% |
| (0.171, 0.76] | 134 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
