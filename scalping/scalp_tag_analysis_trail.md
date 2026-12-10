# Scalp signal analysis (trail exits)

_386 tagged trades, 49 trading days (2026-10-01 to 2026-12-09). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 386 | 46% (41-51) | -0.44 | -1.71 | -659 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 79 | +92 | +1.16 | 307 | -751 | -2.45 | -92 |
| skip first 30 min | 5 | -22 | -4.48 | 381 | -637 | -1.67 | +22 |
| skip when SPY is down on the day | 177 | -371 | -2.10 | 209 | -288 | -1.38 | +371 |
| skip when SPY is below its VWAP | 160 | -354 | -2.21 | 226 | -305 | -1.35 | +354 |
| skip when SPY fell over the last 15 min | 122 | -217 | -1.78 | 264 | -442 | -1.67 | +217 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 95 | -137 | -1.45 | 291 | -522 | -1.79 | +137 |
| skip stock not beating SPY over 15 min | 60 | -137 | -2.29 | 326 | -522 | -1.60 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 80 | -267 | -3.34 | 306 | -392 | -1.28 | +267 |
| skip volume spikes above 5x average | 79 | -254 | -3.22 | 307 | -405 | -1.32 | +254 |
| skip when the stop is inside normal noise (range > stop) | 64 | -29 | -0.46 | 322 | -630 | -1.96 | +29 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 67 | -13 | -0.20 | 319 | -646 | -2.02 | +13 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -464 | -2.94 | 228 | -195 | -0.85 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 165 | 42% (35-50) | -1.09 | -2.15 | -355 |  |
| 240-375 | 100 | 41% (32-51) | -1.48 | -2.99 | -299 |  |
| 375-390 | 79 | 58% (47-68) | +2.37 | +1.16 | +92 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 115 | 44% (36-53) | -0.75 | -1.69 | -194 |  |
| -0.2 to 0 | 62 | 45% (33-57) | -0.96 | -2.85 | -177 |  |
| 0 to 0.2 | 88 | 44% (34-55) | -0.31 | -1.47 | -129 |  |
| > 0.2 | 121 | 48% (39-57) | +0.02 | -1.31 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 160 | 42% (35-50) | -0.84 | -2.21 | -354 |  |
| above VWAP | 226 | 48% (41-54) | -0.16 | -1.35 | -305 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 129 | 43% (35-52) | -0.36 | -1.38 | -178 |  |
| (0.123, 0.373] | 128 | 52% (44-61) | -0.31 | -1.57 | -201 |  |
| (0.373, 5.591] | 129 | 41% (33-50) | -0.65 | -2.18 | -281 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 127 | 53% (44-61) | +0.39 | -0.70 | -89 |  |
| (0.145, 0.462] | 127 | 41% (33-50) | -1.14 | -2.57 | -327 |  |
| (0.462, 4.846] | 127 | 44% (36-53) | -0.43 | -1.74 | -221 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.549] | 129 | 48% (40-57) | -0.45 | -1.73 | -223 |  |
| (-0.549, 0.364] | 128 | 45% (36-53) | -0.35 | -1.46 | -187 |  |
| (0.364, 9.926] | 129 | 44% (36-53) | -0.52 | -1.93 | -249 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 129 | 43% (34-51) | -1.16 | -2.30 | -297 |  |
| (0.0571, 0.13] | 128 | 48% (40-57) | +0.15 | -1.02 | -130 |  |
| (0.13, 0.924] | 129 | 46% (37-54) | -0.31 | -1.80 | -232 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.22] | 129 | 45% (37-54) | -0.21 | -1.15 | -148 |  |
| (0.22, 0.351] | 128 | 48% (39-56) | -0.57 | -2.07 | -265 |  |
| (0.351, 2.663] | 129 | 44% (36-53) | -0.54 | -1.91 | -246 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.384] | 129 | 48% (40-57) | +0.06 | -1.20 | -155 |  |
| (2.384, 3.334] | 128 | 52% (43-60) | +0.04 | -1.27 | -162 |  |
| (3.334, 19.488] | 129 | 37% (29-46) | -1.42 | -2.65 | -342 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 129 | 47% (38-55) | -0.18 | -0.90 | -116 |  |
| (0.105, 0.168] | 128 | 48% (39-56) | -0.77 | -1.86 | -238 |  |
| (0.168, 0.76] | 129 | 43% (34-51) | -0.37 | -2.36 | -305 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.882] | 87 | 41% (32-52) | -1.45 | -2.21 | -192 |  |
| (-0.882, 0.658] | 87 | 59% (48-68) | +0.85 | +0.25 | +21 | ▲ |
| (0.658, 14.989] | 86 | 56% (45-66) | -0.22 | -0.96 | -82 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.55] | 89 | 48% (38-59) | -0.68 | -1.28 | -114 |  |
| (0.55, 0.888] | 89 | 57% (47-67) | -0.18 | -0.90 | -80 | ▲ |
| (0.888, 3.799] | 89 | 49% (39-60) | -0.15 | -0.97 | -86 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.943] | 89 | 52% (41-62) | -0.79 | -1.40 | -124 |  |
| (0.943, 1.675] | 89 | 49% (39-60) | -0.37 | -1.05 | -94 |  |
| (1.675, 9.058] | 89 | 54% (44-64) | +0.14 | -0.70 | -62 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 89 | 46% (36-56) | -0.78 | -1.35 | -120 |  |
| (0.408, 0.644] | 89 | 58% (48-68) | -0.40 | -1.14 | -101 | ▲ |
| (0.644, 4.001] | 89 | 51% (40-61) | +0.16 | -0.66 | -59 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 11% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 169, stop 161, time_stop 42, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 129 | 35% | 34% | 27% |
| (0.105, 0.168] | 128 | 45% | 47% | 4% |
| (0.168, 0.76] | 129 | 46% | 50% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
