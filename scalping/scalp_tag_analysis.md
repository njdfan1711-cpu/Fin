# Scalp signal analysis (fixed exits)

_419 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 419 | 40% (36-45) | +0.14 | -1.08 | -454 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 337 | -552 | -1.64 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 411 | -405 | -0.99 | +48 |
| skip when SPY is down on the day | 197 | -236 | -1.20 | 222 | -217 | -0.98 | +236 |
| skip when SPY is below its VWAP | 185 | -237 | -1.28 | 234 | -217 | -0.93 | +237 |
| skip when SPY fell over the last 15 min | 136 | -139 | -1.02 | 283 | -315 | -1.11 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 103 | -115 | -1.12 | 316 | -338 | -1.07 | +115 |
| skip stock not beating SPY over 15 min | 66 | -118 | -1.79 | 353 | -335 | -0.95 | +118 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 335 | -179 | -0.53 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 334 | -254 | -0.76 | +199 |
| skip when the stop is inside normal noise (range > stop) | 74 | -34 | -0.46 | 345 | -420 | -1.22 | +34 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 75 | -16 | -0.22 | 344 | -437 | -1.27 | +16 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -397 | -2.45 | 257 | -57 | -0.22 | +397 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | +0.46 | -0.98 | -50 |  |
| 60-240 | 181 | 39% (32-46) | -0.11 | -1.14 | -205 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 132 | 38% (30-46) | -0.12 | -1.04 | -137 |  |
| -0.2 to 0 | 65 | 42% (30-54) | +0.32 | -1.53 | -99 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 185 | 41% (34-48) | +0.01 | -1.28 | -237 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 140 | 39% (31-47) | -0.12 | -1.11 | -156 |  |
| (0.123, 0.368] | 139 | 42% (34-50) | +0.23 | -0.94 | -131 |  |
| (0.368, 5.591] | 140 | 41% (33-49) | +0.31 | -1.19 | -167 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 137 | 47% (39-55) | +0.84 | -0.22 | -29 |  |
| (0.142, 0.458] | 137 | 37% (30-46) | -0.06 | -1.42 | -195 |  |
| (0.458, 4.846] | 137 | 39% (32-48) | -0.05 | -1.32 | -181 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.465] | 140 | 42% (34-50) | +0.23 | -1.04 | -145 |  |
| (-0.465, 0.397] | 139 | 40% (33-49) | +0.18 | -0.85 | -118 |  |
| (0.397, 9.926] | 140 | 39% (31-47) | +0.00 | -1.36 | -190 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 140 | 39% (32-48) | -0.30 | -1.40 | -196 |  |
| (0.0578, 0.134] | 139 | 43% (35-51) | +0.33 | -0.83 | -115 |  |
| (0.134, 0.924] | 140 | 39% (31-47) | +0.39 | -1.02 | -143 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 140 | 44% (36-52) | +0.49 | -0.42 | -59 |  |
| (0.225, 0.352] | 139 | 38% (30-46) | -0.26 | -1.69 | -235 |  |
| (0.352, 2.663] | 140 | 39% (32-48) | +0.18 | -1.14 | -160 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 140 | 39% (32-48) | +0.11 | -1.11 | -155 |  |
| (2.38, 3.451] | 139 | 47% (39-56) | +1.01 | -0.25 | -35 |  |
| (3.451, 19.488] | 140 | 34% (27-42) | -0.69 | -1.88 | -264 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 140 | 45% (37-53) | +0.24 | -0.48 | -67 |  |
| (0.106, 0.171] | 139 | 38% (30-46) | -0.05 | -1.09 | -152 |  |
| (0.171, 0.76] | 140 | 38% (30-46) | +0.23 | -1.68 | -235 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 99 | 29% (21-39) | -1.36 | -2.11 | -209 | ▼ |
| (-0.793, 0.658] | 96 | 52% (42-62) | +1.59 | +0.96 | +92 | ▲ |
| (0.658, 14.989] | 98 | 44% (34-54) | +0.64 | -0.08 | -8 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.557] | 100 | 43% (34-53) | +0.00 | -0.61 | -61 |  |
| (0.557, 0.897] | 101 | 43% (33-52) | +0.32 | -0.37 | -37 |  |
| (0.897, 3.799] | 99 | 38% (29-48) | +0.30 | -0.52 | -51 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 100 | 43% (34-53) | +0.19 | -0.43 | -43 |  |
| (0.923, 1.617] | 100 | 43% (34-53) | +0.51 | -0.16 | -16 |  |
| (1.617, 9.058] | 100 | 38% (29-48) | -0.07 | -0.91 | -91 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.402] | 100 | 38% (29-48) | -0.25 | -0.82 | -82 |  |
| (0.402, 0.635] | 100 | 47% (38-57) | +0.73 | +0.01 | +1 |  |
| (0.635, 4.001] | 100 | 39% (30-49) | +0.14 | -0.69 | -69 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 209, target 112, time_stop 76, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 140 | 39% | 18% | 38% |
| (0.106, 0.171] | 139 | 53% | 27% | 12% |
| (0.171, 0.76] | 140 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
