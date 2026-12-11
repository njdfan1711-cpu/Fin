# Scalp signal analysis (trail exits)

_391 tagged trades, 50 trading days (2026-10-01 to 2026-12-10). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 391 | 46% (41-51) | -0.42 | -1.68 | -658 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 81 | +104 | +1.29 | 310 | -762 | -2.46 | -104 |
| skip first 30 min | 5 | -22 | -4.48 | 386 | -636 | -1.65 | +22 |
| skip when SPY is down on the day | 181 | -377 | -2.08 | 210 | -281 | -1.34 | +377 |
| skip when SPY is below its VWAP | 163 | -365 | -2.24 | 228 | -293 | -1.29 | +365 |
| skip when SPY fell over the last 15 min | 124 | -221 | -1.79 | 267 | -437 | -1.64 | +221 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 97 | -138 | -1.42 | 294 | -520 | -1.77 | +138 |
| skip stock not beating SPY over 15 min | 61 | -135 | -2.22 | 330 | -523 | -1.58 | +135 |
| skip afternoon entries (2:00-3:45 PM) | 81 | -274 | -3.39 | 310 | -384 | -1.24 | +274 |
| skip volume spikes above 5x average | 80 | -253 | -3.16 | 311 | -406 | -1.30 | +253 |
| skip when the stop is inside normal noise (range > stop) | 67 | -28 | -0.42 | 324 | -630 | -1.94 | +28 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.73%) | 68 | -18 | -0.27 | 323 | -640 | -1.98 | +18 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -464 | -2.94 | 233 | -194 | -0.83 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 44 | 45% (32-60) | -0.78 | -2.30 | -101 |  |
| 60-240 | 165 | 42% (35-50) | -1.09 | -2.15 | -355 |  |
| 240-375 | 101 | 41% (32-50) | -1.52 | -3.04 | -307 |  |
| 375-390 | 81 | 59% (48-69) | +2.48 | +1.29 | +104 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 44% (36-53) | -0.77 | -1.71 | -200 |  |
| -0.2 to 0 | 64 | 45% (34-57) | -0.92 | -2.77 | -177 |  |
| 0 to 0.2 | 89 | 45% (35-55) | -0.22 | -1.38 | -123 |  |
| > 0.2 | 121 | 48% (39-57) | +0.02 | -1.31 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 163 | 42% (35-50) | -0.88 | -2.24 | -365 |  |
| above VWAP | 228 | 48% (42-55) | -0.10 | -1.29 | -293 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 131 | 44% (36-53) | -0.29 | -1.30 | -170 |  |
| (0.122, 0.374] | 131 | 52% (43-60) | -0.31 | -1.57 | -206 |  |
| (0.374, 5.591] | 129 | 41% (33-50) | -0.67 | -2.19 | -282 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 129 | 53% (44-61) | +0.35 | -0.72 | -93 |  |
| (0.144, 0.464] | 128 | 41% (33-49) | -1.18 | -2.61 | -335 |  |
| (0.464, 4.846] | 129 | 45% (37-54) | -0.32 | -1.62 | -209 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.537] | 131 | 48% (40-57) | -0.44 | -1.72 | -226 |  |
| (-0.537, 0.364] | 130 | 45% (36-53) | -0.37 | -1.47 | -191 |  |
| (0.364, 9.926] | 130 | 45% (36-53) | -0.46 | -1.86 | -242 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.057] | 131 | 44% (35-52) | -1.08 | -2.21 | -290 |  |
| (0.057, 0.131] | 130 | 48% (40-57) | +0.13 | -1.04 | -135 |  |
| (0.131, 0.924] | 130 | 45% (37-54) | -0.32 | -1.80 | -234 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 131 | 45% (37-54) | -0.20 | -1.14 | -149 |  |
| (0.219, 0.352] | 130 | 48% (39-56) | -0.59 | -2.14 | -278 |  |
| (0.352, 2.663] | 130 | 45% (36-53) | -0.48 | -1.78 | -232 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 131 | 48% (40-57) | +0.06 | -1.19 | -156 |  |
| (2.38, 3.333] | 130 | 52% (43-60) | +0.05 | -1.25 | -162 |  |
| (3.333, 19.488] | 130 | 38% (30-46) | -1.39 | -2.62 | -340 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 131 | 47% (39-56) | -0.09 | -0.81 | -106 |  |
| (0.106, 0.169] | 130 | 48% (39-56) | -0.70 | -1.79 | -232 |  |
| (0.169, 0.76] | 130 | 42% (34-51) | -0.48 | -2.46 | -320 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 89 | 43% (33-53) | -1.31 | -2.07 | -184 |  |
| (-0.913, 0.638] | 88 | 58% (48-68) | +0.76 | +0.15 | +13 | ▲ |
| (0.638, 14.989] | 88 | 56% (45-66) | -0.20 | -0.93 | -82 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 91 | 48% (38-58) | -0.65 | -1.27 | -115 |  |
| (0.551, 0.889] | 91 | 57% (47-67) | -0.19 | -0.90 | -82 | ▲ |
| (0.889, 3.799] | 90 | 50% (40-60) | -0.10 | -0.92 | -82 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.93] | 91 | 53% (43-63) | -0.62 | -1.23 | -112 |  |
| (0.93, 1.67] | 90 | 49% (39-59) | -0.47 | -1.14 | -103 |  |
| (1.67, 9.058] | 91 | 54% (44-64) | +0.13 | -0.71 | -65 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 91 | 46% (36-56) | -0.80 | -1.37 | -125 |  |
| (0.408, 0.644] | 90 | 59% (49-68) | -0.32 | -1.06 | -96 | ▲ |
| (0.644, 4.001] | 91 | 51% (40-61) | +0.17 | -0.65 | -59 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 172, stop 163, time_stop 42, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 131 | 34% | 34% | 27% |
| (0.106, 0.169] | 130 | 45% | 48% | 3% |
| (0.169, 0.76] | 130 | 46% | 50% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
