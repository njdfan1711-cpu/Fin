# Scalp signal analysis (trail exits)

_387 tagged trades, 50 trading days (2026-10-01 to 2026-12-10). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 387 | 45% (41-50) | -0.45 | -1.72 | -665 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 79 | +92 | +1.16 | 308 | -757 | -2.46 | -92 |
| skip first 30 min | 5 | -22 | -4.48 | 382 | -643 | -1.68 | +22 |
| skip when SPY is down on the day | 178 | -377 | -2.12 | 209 | -288 | -1.38 | +377 |
| skip when SPY is below its VWAP | 161 | -360 | -2.23 | 226 | -305 | -1.35 | +360 |
| skip when SPY fell over the last 15 min | 123 | -223 | -1.81 | 264 | -442 | -1.67 | +223 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 96 | -143 | -1.49 | 291 | -521 | -1.79 | +143 |
| skip stock not beating SPY over 15 min | 60 | -137 | -2.29 | 327 | -528 | -1.61 | +137 |
| skip afternoon entries (2:00-3:45 PM) | 80 | -267 | -3.34 | 307 | -398 | -1.30 | +267 |
| skip volume spikes above 5x average | 79 | -254 | -3.22 | 308 | -411 | -1.33 | +254 |
| skip when the stop is inside normal noise (range > stop) | 64 | -29 | -0.46 | 323 | -636 | -1.97 | +29 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 67 | -13 | -0.20 | 320 | -652 | -2.04 | +13 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -464 | -2.94 | 229 | -201 | -0.88 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 43 | 44% (30-59) | -0.84 | -2.39 | -103 |  |
| 60-240 | 165 | 42% (35-50) | -1.09 | -2.15 | -355 |  |
| 240-375 | 100 | 41% (32-51) | -1.48 | -2.99 | -299 |  |
| 375-390 | 79 | 58% (47-68) | +2.37 | +1.16 | +92 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 115 | 44% (36-53) | -0.75 | -1.69 | -194 |  |
| -0.2 to 0 | 63 | 44% (33-57) | -1.03 | -2.90 | -183 |  |
| 0 to 0.2 | 88 | 44% (34-55) | -0.31 | -1.47 | -129 |  |
| > 0.2 | 121 | 48% (39-57) | +0.02 | -1.31 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 161 | 42% (35-50) | -0.87 | -2.23 | -360 |  |
| above VWAP | 226 | 48% (41-54) | -0.16 | -1.35 | -305 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 129 | 43% (35-52) | -0.36 | -1.38 | -178 |  |
| (0.123, 0.372] | 129 | 52% (43-60) | -0.35 | -1.60 | -207 |  |
| (0.372, 5.591] | 129 | 41% (33-50) | -0.65 | -2.18 | -281 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 128 | 52% (44-61) | +0.34 | -0.74 | -94 |  |
| (0.143, 0.462] | 127 | 41% (33-50) | -1.14 | -2.57 | -327 |  |
| (0.462, 4.846] | 127 | 44% (36-53) | -0.43 | -1.74 | -221 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.543] | 129 | 48% (40-57) | -0.45 | -1.73 | -223 |  |
| (-0.543, 0.364] | 129 | 44% (36-53) | -0.39 | -1.50 | -193 |  |
| (0.364, 9.926] | 129 | 44% (36-53) | -0.52 | -1.93 | -249 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 129 | 43% (34-51) | -1.16 | -2.30 | -297 |  |
| (0.0571, 0.129] | 129 | 48% (40-57) | +0.11 | -1.06 | -136 |  |
| (0.129, 0.924] | 129 | 46% (37-54) | -0.31 | -1.80 | -232 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 129 | 45% (37-54) | -0.20 | -1.14 | -147 |  |
| (0.219, 0.351] | 129 | 47% (39-56) | -0.61 | -2.11 | -272 |  |
| (0.351, 2.663] | 129 | 44% (36-53) | -0.54 | -1.91 | -246 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 129 | 48% (40-57) | +0.06 | -1.19 | -154 |  |
| (2.381, 3.334] | 129 | 51% (43-60) | -0.00 | -1.31 | -169 |  |
| (3.334, 19.488] | 129 | 37% (29-46) | -1.42 | -2.65 | -342 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 129 | 47% (38-55) | -0.18 | -0.90 | -116 |  |
| (0.106, 0.168] | 129 | 47% (39-56) | -0.81 | -1.89 | -244 |  |
| (0.168, 0.76] | 129 | 43% (34-51) | -0.37 | -2.36 | -305 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.894] | 87 | 41% (32-52) | -1.45 | -2.20 | -192 |  |
| (-0.894, 0.658] | 88 | 58% (48-68) | +0.77 | +0.17 | +15 | ▲ |
| (0.658, 14.989] | 86 | 56% (45-66) | -0.22 | -0.96 | -82 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 90 | 48% (38-58) | -0.73 | -1.34 | -121 |  |
| (0.551, 0.888] | 89 | 57% (47-67) | -0.18 | -0.89 | -79 | ▲ |
| (0.888, 3.799] | 89 | 49% (39-60) | -0.15 | -0.97 | -86 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.94] | 90 | 51% (41-61) | -0.84 | -1.45 | -130 |  |
| (0.94, 1.67] | 89 | 49% (39-60) | -0.37 | -1.05 | -94 |  |
| (1.67, 9.058] | 89 | 54% (44-64) | +0.14 | -0.70 | -62 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 90 | 46% (36-56) | -0.83 | -1.40 | -126 |  |
| (0.408, 0.644] | 89 | 58% (48-68) | -0.40 | -1.14 | -101 | ▲ |
| (0.644, 4.001] | 89 | 51% (40-61) | +0.16 | -0.66 | -59 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 11% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 169, stop 162, time_stop 42, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 129 | 35% | 34% | 27% |
| (0.106, 0.168] | 129 | 45% | 47% | 4% |
| (0.168, 0.76] | 129 | 46% | 50% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
