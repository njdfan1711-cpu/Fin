# Scalp signal analysis (fixed exits)

_403 tagged trades, 52 trading days (2026-10-01 to 2026-12-14). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 403 | 40% (36-45) | +0.11 | -1.12 | -453 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 321 | -552 | -1.72 | -99 |
| skip first 30 min | 6 | -34 | -5.62 | 397 | -419 | -1.06 | +34 |
| skip when SPY is down on the day | 181 | -236 | -1.30 | 222 | -217 | -0.98 | +236 |
| skip when SPY is below its VWAP | 169 | -236 | -1.40 | 234 | -217 | -0.93 | +236 |
| skip when SPY fell over the last 15 min | 129 | -126 | -0.98 | 274 | -327 | -1.19 | +126 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 99 | -127 | -1.29 | 304 | -326 | -1.07 | +127 |
| skip stock not beating SPY over 15 min | 63 | -101 | -1.60 | 340 | -353 | -1.04 | +101 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 319 | -178 | -0.56 | +275 |
| skip volume spikes above 5x average | 83 | -185 | -2.23 | 320 | -268 | -0.84 | +185 |
| skip when the stop is inside normal noise (range > stop) | 71 | -28 | -0.39 | 332 | -425 | -1.28 | +28 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 71 | -4 | -0.06 | 332 | -449 | -1.35 | +4 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 159 | -391 | -2.46 | 244 | -62 | -0.25 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 46 | 43% (30-58) | +0.78 | -0.69 | -32 |  |
| 60-240 | 171 | 38% (31-45) | -0.20 | -1.25 | -214 |  |
| 240-375 | 104 | 30% (22-39) | -1.45 | -2.95 | -306 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 37% (29-46) | -0.29 | -1.23 | -144 |  |
| -0.2 to 0 | 64 | 42% (31-54) | +0.42 | -1.44 | -92 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 169 | 40% (33-48) | -0.07 | -1.40 | -236 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 135 | 39% (31-48) | -0.05 | -0.99 | -134 |  |
| (0.12, 0.368] | 134 | 42% (34-50) | +0.22 | -1.03 | -138 |  |
| (0.368, 5.591] | 134 | 40% (32-48) | +0.17 | -1.36 | -182 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 133 | 47% (39-56) | +0.92 | -0.08 | -11 |  |
| (0.135, 0.46] | 132 | 36% (29-45) | -0.23 | -1.68 | -222 |  |
| (0.46, 4.846] | 132 | 39% (31-47) | -0.12 | -1.41 | -186 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.482] | 135 | 42% (34-51) | +0.23 | -1.07 | -144 |  |
| (-0.482, 0.385] | 134 | 40% (32-48) | +0.10 | -0.95 | -127 |  |
| (0.385, 9.926] | 134 | 39% (31-47) | +0.01 | -1.36 | -182 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0572] | 135 | 39% (31-47) | -0.37 | -1.50 | -202 |  |
| (0.0572, 0.131] | 134 | 44% (36-52) | +0.43 | -0.71 | -95 |  |
| (0.131, 0.924] | 134 | 38% (30-47) | +0.29 | -1.17 | -156 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 135 | 44% (36-52) | +0.49 | -0.43 | -58 |  |
| (0.218, 0.35] | 134 | 39% (31-47) | -0.12 | -1.58 | -212 |  |
| (0.35, 2.663] | 134 | 38% (30-47) | -0.03 | -1.37 | -184 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 135 | 39% (31-48) | +0.08 | -1.15 | -155 |  |
| (2.381, 3.421] | 134 | 47% (39-55) | +0.98 | -0.30 | -40 |  |
| (3.421, 19.488] | 134 | 34% (27-43) | -0.72 | -1.93 | -258 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 136 | 44% (36-53) | +0.17 | -0.54 | -74 |  |
| (0.106, 0.171] | 133 | 38% (31-47) | -0.09 | -1.15 | -154 |  |
| (0.171, 0.76] | 134 | 38% (30-47) | +0.26 | -1.68 | -225 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.911] | 93 | 29% (21-39) | -1.32 | -2.07 | -192 | ▼ |
| (-0.911, 0.638] | 92 | 51% (41-61) | +1.40 | +0.79 | +73 | ▲ |
| (0.638, 14.989] | 92 | 45% (35-55) | +0.67 | -0.05 | -5 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 95 | 42% (33-52) | -0.10 | -0.71 | -68 |  |
| (0.553, 0.894] | 94 | 44% (34-54) | +0.41 | -0.29 | -27 |  |
| (0.894, 3.799] | 95 | 38% (29-48) | +0.23 | -0.58 | -55 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.921] | 95 | 42% (33-52) | +0.10 | -0.51 | -48 |  |
| (0.921, 1.621] | 94 | 44% (34-54) | +0.54 | -0.12 | -11 |  |
| (1.621, 9.058] | 95 | 38% (29-48) | -0.10 | -0.95 | -90 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.396] | 95 | 38% (29-48) | -0.25 | -0.82 | -78 |  |
| (0.396, 0.627] | 94 | 48% (38-58) | +0.84 | +0.12 | +11 |  |
| (0.627, 4.001] | 95 | 38% (29-48) | -0.05 | -0.87 | -82 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 201, target 106, time_stop 74, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 136 | 40% | 18% | 38% |
| (0.106, 0.171] | 133 | 53% | 26% | 13% |
| (0.171, 0.76] | 134 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
