# Scalp signal analysis (fixed exits)

_404 tagged trades, 52 trading days (2026-10-01 to 2026-12-14). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 404 | 40% (36-45) | +0.14 | -1.10 | -443 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 322 | -542 | -1.68 | -99 |
| skip first 30 min | 6 | -34 | -5.62 | 398 | -410 | -1.03 | +34 |
| skip when SPY is down on the day | 182 | -226 | -1.24 | 222 | -217 | -0.98 | +226 |
| skip when SPY is below its VWAP | 170 | -227 | -1.33 | 234 | -217 | -0.93 | +227 |
| skip when SPY fell over the last 15 min | 129 | -126 | -0.98 | 275 | -318 | -1.15 | +126 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 100 | -118 | -1.18 | 304 | -326 | -1.07 | +118 |
| skip stock not beating SPY over 15 min | 63 | -101 | -1.60 | 341 | -343 | -1.01 | +101 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 320 | -169 | -0.53 | +275 |
| skip volume spikes above 5x average | 83 | -185 | -2.23 | 321 | -259 | -0.81 | +185 |
| skip when the stop is inside normal noise (range > stop) | 71 | -28 | -0.39 | 333 | -416 | -1.25 | +28 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 71 | -4 | -0.06 | 333 | -439 | -1.32 | +4 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 159 | -391 | -2.46 | 245 | -52 | -0.21 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 46 | 43% (30-58) | +0.78 | -0.69 | -32 |  |
| 60-240 | 171 | 38% (31-45) | -0.20 | -1.25 | -214 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 118 | 37% (29-46) | -0.20 | -1.14 | -134 |  |
| -0.2 to 0 | 64 | 42% (31-54) | +0.42 | -1.44 | -92 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 170 | 41% (33-48) | -0.00 | -1.33 | -227 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.121] | 135 | 39% (31-48) | -0.05 | -0.99 | -134 |  |
| (0.121, 0.369] | 134 | 42% (34-50) | +0.22 | -1.03 | -138 |  |
| (0.369, 5.591] | 135 | 40% (32-48) | +0.24 | -1.28 | -172 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.137] | 133 | 47% (39-56) | +0.92 | -0.08 | -11 |  |
| (0.137, 0.461] | 132 | 36% (29-45) | -0.23 | -1.68 | -222 |  |
| (0.461, 4.846] | 133 | 39% (31-48) | -0.04 | -1.33 | -177 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.478] | 135 | 42% (34-51) | +0.23 | -1.07 | -144 |  |
| (-0.478, 0.391] | 134 | 40% (32-48) | +0.10 | -0.95 | -127 |  |
| (0.391, 9.926] | 135 | 39% (31-48) | +0.09 | -1.28 | -173 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0574] | 135 | 39% (31-47) | -0.37 | -1.50 | -202 |  |
| (0.0574, 0.133] | 134 | 44% (36-52) | +0.43 | -0.71 | -95 |  |
| (0.133, 0.924] | 135 | 39% (31-47) | +0.36 | -1.09 | -147 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 135 | 44% (36-52) | +0.49 | -0.43 | -58 |  |
| (0.219, 0.351] | 134 | 39% (31-47) | -0.12 | -1.58 | -212 |  |
| (0.351, 2.663] | 135 | 39% (31-47) | +0.05 | -1.29 | -174 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.384] | 135 | 39% (31-48) | +0.08 | -1.15 | -155 |  |
| (2.384, 3.451] | 134 | 47% (39-55) | +0.98 | -0.30 | -40 |  |
| (3.451, 19.488] | 135 | 35% (27-43) | -0.64 | -1.84 | -249 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 136 | 44% (36-53) | +0.17 | -0.54 | -74 |  |
| (0.106, 0.17] | 133 | 39% (31-48) | +0.03 | -1.03 | -137 |  |
| (0.17, 0.76] | 135 | 38% (30-46) | +0.21 | -1.72 | -232 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.903] | 93 | 29% (21-39) | -1.32 | -2.07 | -192 | ▼ |
| (-0.903, 0.651] | 92 | 51% (41-61) | +1.40 | +0.79 | +73 | ▲ |
| (0.651, 14.989] | 93 | 45% (35-55) | +0.78 | +0.05 | +5 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.554] | 95 | 42% (33-52) | -0.10 | -0.71 | -68 |  |
| (0.554, 0.892] | 95 | 44% (35-54) | +0.52 | -0.18 | -17 |  |
| (0.892, 3.799] | 95 | 38% (29-48) | +0.23 | -0.58 | -55 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.923] | 95 | 42% (33-52) | +0.10 | -0.51 | -48 |  |
| (0.923, 1.617] | 95 | 44% (35-54) | +0.64 | -0.01 | -1 |  |
| (1.617, 9.058] | 95 | 38% (29-48) | -0.10 | -0.95 | -90 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.396] | 95 | 38% (29-48) | -0.25 | -0.82 | -78 |  |
| (0.396, 0.633] | 95 | 47% (38-57) | +0.78 | +0.05 | +5 |  |
| (0.633, 4.001] | 95 | 39% (30-49) | +0.11 | -0.70 | -66 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 201, target 107, time_stop 74, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 136 | 40% | 18% | 38% |
| (0.106, 0.17] | 133 | 53% | 27% | 13% |
| (0.17, 0.76] | 135 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
