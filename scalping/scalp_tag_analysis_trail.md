# Scalp signal analysis (trail exits)

_469 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 469 | 46% (42-51) | -0.33 | -1.49 | -701 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 99 | +150 | +1.51 | 370 | -851 | -2.30 | -150 |
| skip first 30 min | 12 | -69 | -5.76 | 457 | -632 | -1.38 | +69 |
| skip when SPY is down on the day | 224 | -394 | -1.76 | 245 | -307 | -1.25 | +394 |
| skip when SPY is below its VWAP | 195 | -399 | -2.05 | 274 | -302 | -1.10 | +399 |
| skip when SPY fell over the last 15 min | 147 | -238 | -1.62 | 322 | -463 | -1.44 | +238 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 114 | -105 | -0.92 | 355 | -595 | -1.68 | +105 |
| skip stock not beating SPY over 15 min | 75 | -139 | -1.86 | 394 | -561 | -1.42 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 92 | -288 | -3.13 | 377 | -413 | -1.09 | +288 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 380 | -418 | -1.10 | +283 |
| skip when the stop is inside normal noise (range > stop) | 80 | -41 | -0.51 | 389 | -660 | -1.70 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 88 | -30 | -0.34 | 381 | -671 | -1.76 | +30 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 177 | -464 | -2.62 | 292 | -237 | -0.81 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | -1.53 | -2.85 | -165 |  |
| 60-240 | 197 | 44% (37-51) | -0.89 | -1.89 | -372 |  |
| 240-375 | 115 | 43% (35-53) | -1.29 | -2.73 | -314 |  |
| 375-390 | 99 | 59% (49-68) | +2.63 | +1.51 | +150 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 149 | 46% (38-54) | -0.59 | -1.50 | -223 |  |
| -0.2 to 0 | 75 | 45% (35-57) | -0.58 | -2.27 | -170 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 195 | 44% (37-51) | -0.79 | -2.05 | -399 |  |
| above VWAP | 274 | 48% (42-54) | +0.01 | -1.10 | -302 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 157 | 46% (39-54) | -0.25 | -1.15 | -180 |  |
| (0.12, 0.367] | 156 | 50% (42-58) | -0.19 | -1.37 | -214 |  |
| (0.367, 5.591] | 156 | 43% (35-51) | -0.54 | -1.97 | -307 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 153 | 52% (44-60) | +0.35 | -0.66 | -101 |  |
| (0.143, 0.462] | 152 | 43% (35-51) | -0.98 | -2.27 | -345 |  |
| (0.462, 4.846] | 152 | 47% (40-55) | +0.02 | -1.22 | -185 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.469] | 157 | 48% (40-56) | -0.24 | -1.47 | -231 |  |
| (-0.469, 0.364] | 156 | 48% (40-56) | -0.18 | -1.15 | -180 |  |
| (0.364, 9.926] | 156 | 44% (36-51) | -0.56 | -1.86 | -290 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 157 | 43% (35-50) | -1.06 | -2.11 | -331 |  |
| (0.0561, 0.131] | 156 | 49% (42-57) | +0.28 | -0.82 | -128 |  |
| (0.131, 0.924] | 156 | 47% (40-55) | -0.19 | -1.55 | -242 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 157 | 46% (38-54) | -0.17 | -1.06 | -167 |  |
| (0.221, 0.349] | 156 | 49% (41-56) | -0.42 | -1.72 | -268 |  |
| (0.349, 2.663] | 156 | 45% (37-53) | -0.38 | -1.71 | -267 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 158 | 47% (39-55) | -0.13 | -1.30 | -205 |  |
| (2.377, 3.291] | 155 | 54% (46-62) | +0.42 | -0.79 | -122 |  |
| (3.291, 19.488] | 156 | 38% (31-46) | -1.27 | -2.40 | -374 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 157 | 48% (41-56) | -0.03 | -0.74 | -117 |  |
| (0.104, 0.166] | 156 | 48% (40-56) | -0.59 | -1.59 | -248 |  |
| (0.166, 0.76] | 156 | 43% (35-51) | -0.36 | -2.15 | -336 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.628] | 115 | 45% (36-54) | -0.82 | -1.61 | -185 |  |
| (-0.628, 0.632] | 114 | 57% (48-66) | +0.74 | +0.14 | +16 | ▲ |
| (0.632, 14.989] | 114 | 53% (44-62) | -0.37 | -1.11 | -126 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.529] | 117 | 49% (40-58) | -0.56 | -1.17 | -137 |  |
| (0.529, 0.852] | 116 | 56% (47-65) | -0.06 | -0.75 | -87 | ▲ |
| (0.852, 3.799] | 117 | 50% (41-59) | -0.01 | -0.84 | -98 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.88] | 117 | 50% (41-59) | -0.78 | -1.38 | -161 |  |
| (0.88, 1.568] | 116 | 52% (43-61) | -0.05 | -0.71 | -83 |  |
| (1.568, 9.058] | 117 | 53% (44-62) | +0.20 | -0.67 | -78 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 117 | 48% (39-57) | -0.33 | -0.91 | -107 |  |
| (0.383, 0.615] | 116 | 57% (48-66) | -0.33 | -1.04 | -121 | ▲ |
| (0.615, 4.001] | 117 | 50% (41-59) | +0.03 | -0.80 | -94 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 41%
- Exit mix: trail_stop 202, stop 193, time_stop 55, eod 19

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 157 | 33% | 32% | 29% |
| (0.104, 0.166] | 156 | 44% | 47% | 5% |
| (0.166, 0.76] | 156 | 46% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
