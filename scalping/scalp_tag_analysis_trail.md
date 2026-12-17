# Scalp signal analysis (trail exits)

_427 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 427 | 47% (42-51) | -0.39 | -1.61 | -685 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 83 | +115 | +1.39 | 344 | -801 | -2.33 | -115 |
| skip first 30 min | 8 | -44 | -5.46 | 419 | -642 | -1.53 | +44 |
| skip when SPY is down on the day | 202 | -392 | -1.94 | 225 | -293 | -1.30 | +392 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 240 | -302 | -1.26 | +383 |
| skip when SPY fell over the last 15 min | 137 | -241 | -1.76 | 290 | -445 | -1.53 | +241 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 105 | -136 | -1.29 | 322 | -550 | -1.71 | +136 |
| skip stock not beating SPY over 15 min | 68 | -148 | -2.17 | 359 | -538 | -1.50 | +148 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 343 | -419 | -1.22 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 342 | -410 | -1.20 | +275 |
| skip when the stop is inside normal noise (range > stop) | 75 | -46 | -0.62 | 352 | -639 | -1.82 | +46 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 77 | -36 | -0.46 | 350 | -650 | -1.86 | +36 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -489 | -2.96 | 262 | -196 | -0.75 | +489 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | -1.30 | -2.74 | -140 |  |
| 60-240 | 187 | 44% (37-51) | -0.94 | -1.96 | -367 |  |
| 240-375 | 106 | 43% (34-53) | -1.30 | -2.78 | -294 |  |
| 375-390 | 83 | 60% (49-70) | +2.57 | +1.39 | +115 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 68 | 46% (34-57) | -0.82 | -2.61 | -177 |  |
| 0 to 0.2 | 92 | 43% (34-54) | -0.40 | -1.55 | -143 |  |
| > 0.2 | 133 | 50% (41-58) | +0.13 | -1.13 | -151 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 240 | 48% (42-55) | -0.10 | -1.26 | -302 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 143 | 47% (39-55) | -0.29 | -1.22 | -175 |  |
| (0.12, 0.368] | 142 | 52% (44-60) | -0.14 | -1.35 | -192 |  |
| (0.368, 5.591] | 142 | 41% (33-49) | -0.74 | -2.24 | -319 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 140 | 53% (45-61) | +0.23 | -0.82 | -114 |  |
| (0.144, 0.463] | 139 | 42% (35-51) | -0.95 | -2.31 | -320 |  |
| (0.463, 4.846] | 140 | 46% (38-55) | -0.21 | -1.48 | -207 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.467] | 143 | 48% (40-56) | -0.52 | -1.78 | -254 |  |
| (-0.467, 0.394] | 142 | 49% (41-57) | -0.03 | -1.05 | -149 |  |
| (0.394, 9.926] | 142 | 43% (35-51) | -0.63 | -1.98 | -282 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 144 | 43% (35-51) | -1.05 | -2.14 | -308 |  |
| (0.0584, 0.134] | 141 | 50% (42-58) | +0.29 | -0.87 | -123 |  |
| (0.134, 0.924] | 142 | 46% (38-55) | -0.40 | -1.80 | -255 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 143 | 47% (39-55) | -0.09 | -1.00 | -143 |  |
| (0.225, 0.352] | 142 | 49% (41-57) | -0.45 | -1.86 | -264 |  |
| (0.352, 2.663] | 142 | 44% (36-52) | -0.64 | -1.96 | -279 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 143 | 49% (41-57) | +0.13 | -1.09 | -156 |  |
| (2.377, 3.335] | 142 | 54% (45-62) | +0.11 | -1.13 | -160 |  |
| (3.335, 19.488] | 142 | 37% (30-46) | -1.42 | -2.60 | -370 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 143 | 49% (41-57) | -0.02 | -0.74 | -105 |  |
| (0.106, 0.171] | 142 | 49% (41-57) | -0.55 | -1.58 | -225 |  |
| (0.171, 0.76] | 142 | 42% (34-50) | -0.60 | -2.50 | -355 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.72] | 101 | 42% (32-51) | -1.40 | -2.14 | -216 |  |
| (-0.72, 0.658] | 100 | 62% (52-71) | +1.03 | +0.39 | +39 | ▲ |
| (0.658, 14.989] | 100 | 54% (44-63) | -0.30 | -1.03 | -103 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 103 | 51% (42-61) | -0.42 | -1.04 | -107 |  |
| (0.556, 0.889] | 103 | 57% (48-66) | -0.09 | -0.78 | -80 | ▲ |
| (0.889, 3.799] | 102 | 48% (39-58) | -0.34 | -1.17 | -119 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.903] | 103 | 52% (43-62) | -0.60 | -1.22 | -126 |  |
| (0.903, 1.601] | 102 | 52% (42-61) | -0.15 | -0.82 | -83 |  |
| (1.601, 9.058] | 103 | 52% (43-62) | -0.10 | -0.95 | -98 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 103 | 50% (40-59) | -0.47 | -1.05 | -108 |  |
| (0.4, 0.639] | 102 | 59% (49-68) | -0.26 | -0.98 | -100 | ▲ |
| (0.639, 4.001] | 103 | 49% (39-58) | -0.12 | -0.96 | -99 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 190, stop 177, time_stop 46, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 143 | 34% | 34% | 28% |
| (0.106, 0.171] | 142 | 43% | 50% | 3% |
| (0.171, 0.76] | 142 | 47% | 49% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
