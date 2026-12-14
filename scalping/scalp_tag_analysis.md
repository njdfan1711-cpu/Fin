# Scalp signal analysis (fixed exits)

_400 tagged trades, 52 trading days (2026-10-01 to 2026-12-14). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 400 | 40% (36-45) | +0.12 | -1.12 | -450 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 318 | -548 | -1.72 | -99 |
| skip first 30 min | 6 | -34 | -5.62 | 394 | -416 | -1.06 | +34 |
| skip when SPY is down on the day | 181 | -236 | -1.30 | 219 | -214 | -0.98 | +236 |
| skip when SPY is below its VWAP | 166 | -233 | -1.40 | 234 | -217 | -0.93 | +233 |
| skip when SPY fell over the last 15 min | 127 | -129 | -1.01 | 273 | -321 | -1.18 | +129 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 99 | -127 | -1.29 | 301 | -322 | -1.07 | +127 |
| skip stock not beating SPY over 15 min | 62 | -94 | -1.51 | 338 | -356 | -1.05 | +94 |
| skip afternoon entries (2:00-3:45 PM) | 83 | -285 | -3.43 | 317 | -165 | -0.52 | +285 |
| skip volume spikes above 5x average | 83 | -185 | -2.23 | 317 | -265 | -0.84 | +185 |
| skip when the stop is inside normal noise (range > stop) | 71 | -28 | -0.39 | 329 | -422 | -1.28 | +28 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 70 | -14 | -0.20 | 330 | -436 | -1.32 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -384 | -2.43 | 242 | -66 | -0.27 | +384 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 46 | 43% (30-58) | +0.78 | -0.69 | -32 |  |
| 60-240 | 169 | 38% (31-46) | -0.14 | -1.19 | -200 |  |
| 240-375 | 103 | 29% (21-39) | -1.57 | -3.07 | -316 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 37% (29-46) | -0.29 | -1.23 | -144 |  |
| -0.2 to 0 | 64 | 42% (31-54) | +0.42 | -1.44 | -92 |  |
| 0 to 0.2 | 89 | 42% (32-52) | +0.59 | -0.57 | -51 |  |
| > 0.2 | 130 | 42% (33-50) | +0.02 | -1.25 | -163 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 166 | 40% (33-48) | -0.06 | -1.40 | -233 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 134 | 40% (32-48) | -0.01 | -1.00 | -135 |  |
| (0.122, 0.37] | 133 | 41% (33-50) | +0.15 | -1.08 | -144 |  |
| (0.37, 5.591] | 133 | 40% (32-48) | +0.22 | -1.28 | -171 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 132 | 48% (39-56) | +0.91 | -0.15 | -20 |  |
| (0.143, 0.462] | 131 | 37% (29-45) | -0.13 | -1.53 | -201 |  |
| (0.462, 4.846] | 131 | 38% (30-47) | -0.19 | -1.49 | -195 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.495] | 134 | 43% (34-51) | +0.26 | -1.04 | -139 |  |
| (-0.495, 0.368] | 133 | 38% (31-47) | +0.01 | -1.04 | -139 |  |
| (0.368, 9.926] | 133 | 40% (32-48) | +0.08 | -1.29 | -172 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 134 | 39% (31-47) | -0.34 | -1.47 | -196 |  |
| (0.0578, 0.131] | 133 | 44% (35-52) | +0.37 | -0.78 | -104 |  |
| (0.131, 0.924] | 133 | 38% (31-47) | +0.34 | -1.12 | -149 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 134 | 43% (35-52) | +0.42 | -0.51 | -68 |  |
| (0.219, 0.351] | 133 | 39% (31-48) | -0.08 | -1.54 | -205 |  |
| (0.351, 2.663] | 133 | 38% (31-47) | +0.02 | -1.33 | -177 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 134 | 39% (31-47) | +0.01 | -1.23 | -165 |  |
| (2.381, 3.339] | 133 | 47% (39-56) | +1.01 | -0.27 | -36 |  |
| (3.339, 19.488] | 133 | 35% (27-43) | -0.66 | -1.87 | -248 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 135 | 44% (36-53) | +0.22 | -0.50 | -68 |  |
| (0.106, 0.171] | 132 | 38% (30-46) | -0.17 | -1.24 | -163 |  |
| (0.171, 0.76] | 133 | 38% (31-47) | +0.30 | -1.64 | -218 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 92 | 29% (21-39) | -1.27 | -2.02 | -186 | ▼ |
| (-0.913, 0.624] | 91 | 52% (42-62) | +1.48 | +0.87 | +80 | ▲ |
| (0.624, 14.989] | 91 | 44% (34-54) | +0.57 | -0.16 | -15 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 94 | 43% (33-53) | -0.04 | -0.65 | -61 |  |
| (0.553, 0.894] | 93 | 43% (33-53) | +0.30 | -0.40 | -37 |  |
| (0.894, 3.799] | 94 | 38% (29-48) | +0.29 | -0.51 | -48 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.93] | 94 | 44% (34-54) | +0.25 | -0.35 | -33 |  |
| (0.93, 1.621] | 93 | 43% (33-53) | +0.52 | -0.14 | -13 |  |
| (1.621, 9.058] | 94 | 37% (28-47) | -0.21 | -1.06 | -100 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 94 | 38% (29-48) | -0.26 | -0.83 | -78 |  |
| (0.4, 0.638] | 93 | 47% (37-57) | +0.81 | +0.09 | +8 |  |
| (0.638, 4.001] | 94 | 38% (29-48) | +0.01 | -0.81 | -76 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 199, target 105, time_stop 74, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 135 | 39% | 18% | 38% |
| (0.106, 0.171] | 132 | 54% | 26% | 13% |
| (0.171, 0.76] | 133 | 56% | 35% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
