# Scalp signal analysis (fixed exits)

_454 tagged trades, 63 trading days (2026-10-01 to 2026-12-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 454 | 41% (37-46) | +0.23 | -0.96 | -434 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +123 | +1.34 | 362 | -557 | -1.54 | -123 |
| skip first 30 min | 10 | -61 | -6.13 | 444 | -373 | -0.84 | +61 |
| skip when SPY is down on the day | 209 | -196 | -0.94 | 245 | -238 | -0.97 | +196 |
| skip when SPY is below its VWAP | 189 | -231 | -1.22 | 265 | -203 | -0.77 | +231 |
| skip when SPY fell over the last 15 min | 141 | -141 | -1.00 | 313 | -293 | -0.94 | +141 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 111 | -89 | -0.81 | 343 | -344 | -1.00 | +89 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 380 | -320 | -0.84 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 87 | -294 | -3.38 | 367 | -140 | -0.38 | +294 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 365 | -226 | -0.62 | +207 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 377 | -408 | -1.08 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 84 | -0 | -0.00 | 370 | -434 | -1.17 | +0 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 172 | -380 | -2.21 | 282 | -54 | -0.19 | +380 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 56 | 41% (29-54) | +0.22 | -1.13 | -63 |  |
| 60-240 | 196 | 40% (33-47) | +0.03 | -0.97 | -190 |  |
| 240-375 | 110 | 31% (23-40) | -1.31 | -2.76 | -304 | ▼ |
| 375-390 | 92 | 58% (47-67) | +2.49 | +1.34 | +123 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 136 | 39% (31-47) | -0.01 | -0.92 | -126 |  |
| -0.2 to 0 | 73 | 45% (34-57) | +0.77 | -0.96 | -70 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 189 | 41% (34-48) | +0.05 | -1.22 | -231 |  |
| above VWAP | 265 | 42% (36-48) | +0.35 | -0.77 | -203 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.117] | 152 | 41% (33-49) | +0.05 | -0.85 | -129 |  |
| (0.117, 0.367] | 151 | 40% (33-48) | -0.01 | -1.20 | -181 |  |
| (0.367, 5.591] | 151 | 43% (35-51) | +0.63 | -0.82 | -123 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 148 | 47% (39-55) | +0.88 | -0.13 | -20 |  |
| (0.142, 0.46] | 148 | 38% (30-46) | -0.16 | -1.47 | -218 |  |
| (0.46, 4.846] | 148 | 42% (34-50) | +0.34 | -0.91 | -135 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.436] | 152 | 44% (36-52) | +0.59 | -0.70 | -107 |  |
| (-0.436, 0.385] | 151 | 42% (34-50) | +0.09 | -0.84 | -128 |  |
| (0.385, 9.926] | 151 | 38% (31-46) | -0.01 | -1.32 | -200 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 152 | 39% (32-47) | -0.26 | -1.32 | -201 |  |
| (0.0578, 0.134] | 151 | 44% (36-52) | +0.36 | -0.77 | -116 |  |
| (0.134, 0.924] | 151 | 41% (34-49) | +0.58 | -0.77 | -117 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 152 | 44% (36-52) | +0.37 | -0.53 | -80 |  |
| (0.221, 0.346] | 151 | 40% (32-48) | -0.02 | -1.33 | -201 |  |
| (0.346, 2.663] | 151 | 40% (33-48) | +0.33 | -1.01 | -153 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 152 | 40% (33-48) | +0.14 | -1.05 | -159 |  |
| (2.378, 3.31] | 151 | 50% (42-58) | +1.28 | +0.07 | +10 | ▲ |
| (3.31, 19.488] | 151 | 34% (27-42) | -0.73 | -1.89 | -285 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 152 | 46% (38-54) | +0.32 | -0.38 | -58 |  |
| (0.104, 0.167] | 151 | 38% (30-46) | -0.15 | -1.17 | -176 |  |
| (0.167, 0.76] | 151 | 40% (33-48) | +0.51 | -1.32 | -199 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.633] | 110 | 31% (23-40) | -1.07 | -1.84 | -202 | ▼ |
| (-0.633, 0.658] | 110 | 55% (45-64) | +1.66 | +1.05 | +115 | ▲ |
| (0.658, 14.989] | 108 | 44% (35-53) | +0.56 | -0.17 | -18 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.532] | 112 | 45% (36-54) | +0.07 | -0.53 | -60 |  |
| (0.532, 0.856] | 111 | 42% (34-52) | +0.24 | -0.45 | -50 |  |
| (0.856, 3.799] | 112 | 41% (32-50) | +0.65 | -0.18 | -20 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.868] | 112 | 42% (33-51) | -0.01 | -0.61 | -68 |  |
| (0.868, 1.502] | 111 | 46% (37-55) | +0.73 | +0.06 | +7 |  |
| (1.502, 9.058] | 112 | 40% (32-49) | +0.25 | -0.61 | -69 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 112 | 41% (32-50) | +0.06 | -0.53 | -59 |  |
| (0.383, 0.615] | 111 | 45% (36-54) | +0.28 | -0.43 | -47 |  |
| (0.615, 4.001] | 112 | 42% (33-51) | +0.63 | -0.21 | -24 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 6% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 220, target 121, time_stop 87, eod 26

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 152 | 38% | 18% | 38% |
| (0.104, 0.167] | 151 | 53% | 26% | 14% |
| (0.167, 0.76] | 151 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
