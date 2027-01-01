# Scalp signal analysis (fixed exits)

_472 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 472 | 41% (37-46) | +0.18 | -0.98 | -463 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 101 | +106 | +1.05 | 371 | -569 | -1.53 | -106 |
| skip first 30 min | 12 | -74 | -6.15 | 460 | -389 | -0.85 | +74 |
| skip when SPY is down on the day | 227 | -225 | -0.99 | 245 | -238 | -0.97 | +225 |
| skip when SPY is below its VWAP | 196 | -252 | -1.29 | 276 | -211 | -0.76 | +252 |
| skip when SPY fell over the last 15 min | 147 | -142 | -0.97 | 325 | -321 | -0.99 | +142 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 115 | -83 | -0.72 | 357 | -380 | -1.07 | +83 |
| skip stock not beating SPY over 15 min | 75 | -105 | -1.40 | 397 | -358 | -0.90 | +105 |
| skip afternoon entries (2:00-3:45 PM) | 92 | -285 | -3.10 | 380 | -178 | -0.47 | +285 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 383 | -256 | -0.67 | +207 |
| skip when the stop is inside normal noise (range > stop) | 81 | -47 | -0.58 | 391 | -416 | -1.06 | +47 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 88 | -4 | -0.05 | 384 | -459 | -1.20 | +4 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 177 | -371 | -2.10 | 295 | -92 | -0.31 | +371 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | +0.02 | -1.30 | -76 |  |
| 60-240 | 197 | 40% (33-47) | +0.00 | -0.99 | -196 |  |
| 240-375 | 116 | 33% (25-42) | -1.14 | -2.56 | -297 |  |
| 375-390 | 101 | 54% (45-64) | +2.15 | +1.05 | +106 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 152 | 39% (31-47) | -0.04 | -0.94 | -142 |  |
| -0.2 to 0 | 75 | 44% (33-55) | +0.59 | -1.10 | -82 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 196 | 40% (34-47) | -0.04 | -1.29 | -252 |  |
| above VWAP | 276 | 42% (36-48) | +0.34 | -0.76 | -211 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 158 | 41% (33-48) | -0.00 | -0.90 | -141 |  |
| (0.12, 0.367] | 157 | 41% (34-49) | +0.13 | -1.05 | -164 |  |
| (0.367, 5.591] | 157 | 41% (34-49) | +0.42 | -1.00 | -157 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 154 | 47% (40-55) | +0.89 | -0.12 | -18 |  |
| (0.143, 0.46] | 153 | 37% (29-44) | -0.26 | -1.55 | -237 |  |
| (0.46, 4.846] | 153 | 42% (35-50) | +0.36 | -0.88 | -134 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.47] | 158 | 44% (36-51) | +0.43 | -0.79 | -125 |  |
| (-0.47, 0.363] | 157 | 39% (32-47) | -0.06 | -1.03 | -162 |  |
| (0.363, 9.926] | 157 | 40% (33-48) | +0.17 | -1.12 | -176 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 159 | 38% (31-46) | -0.42 | -1.46 | -232 |  |
| (0.0561, 0.131] | 156 | 45% (37-53) | +0.54 | -0.56 | -88 |  |
| (0.131, 0.924] | 157 | 40% (33-48) | +0.44 | -0.92 | -144 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 158 | 44% (36-51) | +0.30 | -0.58 | -92 |  |
| (0.221, 0.35] | 157 | 39% (32-47) | -0.04 | -1.32 | -208 |  |
| (0.35, 2.663] | 157 | 40% (33-48) | +0.28 | -1.04 | -163 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.367] | 158 | 39% (31-46) | +0.05 | -1.11 | -176 |  |
| (2.367, 3.276] | 157 | 50% (43-58) | +1.16 | -0.04 | -6 | ▲ |
| (3.276, 19.488] | 157 | 34% (27-42) | -0.65 | -1.79 | -281 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 158 | 46% (39-54) | +0.30 | -0.41 | -65 |  |
| (0.104, 0.166] | 157 | 38% (30-45) | -0.15 | -1.15 | -181 |  |
| (0.166, 0.76] | 157 | 39% (32-47) | +0.40 | -1.39 | -218 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.628] | 116 | 33% (25-42) | -0.86 | -1.63 | -190 |  |
| (-0.628, 0.624] | 115 | 50% (41-59) | +1.09 | +0.51 | +58 |  |
| (0.624, 14.989] | 115 | 45% (36-54) | +0.71 | -0.03 | -3 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.529] | 118 | 44% (35-53) | -0.02 | -0.63 | -74 |  |
| (0.529, 0.852] | 117 | 43% (34-52) | +0.29 | -0.39 | -46 |  |
| (0.852, 3.799] | 118 | 40% (31-49) | +0.50 | -0.33 | -39 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.884] | 118 | 42% (33-51) | -0.05 | -0.65 | -76 |  |
| (0.884, 1.568] | 117 | 44% (35-53) | +0.46 | -0.19 | -23 |  |
| (1.568, 9.058] | 118 | 42% (33-51) | +0.36 | -0.51 | -60 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 118 | 40% (31-49) | -0.11 | -0.69 | -81 |  |
| (0.383, 0.617] | 117 | 46% (37-55) | +0.40 | -0.32 | -37 |  |
| (0.617, 4.001] | 118 | 41% (32-50) | +0.48 | -0.35 | -41 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 229, target 124, time_stop 91, eod 28

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 158 | 37% | 17% | 39% |
| (0.104, 0.166] | 157 | 54% | 26% | 13% |
| (0.166, 0.76] | 157 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
