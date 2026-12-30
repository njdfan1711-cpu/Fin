# Scalp signal analysis (fixed exits)

_455 tagged trades, 63 trading days (2026-10-01 to 2026-12-30). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 455 | 41% (37-46) | +0.21 | -0.97 | -440 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +123 | +1.34 | 363 | -563 | -1.55 | -123 |
| skip first 30 min | 10 | -61 | -6.13 | 445 | -379 | -0.85 | +61 |
| skip when SPY is down on the day | 210 | -202 | -0.96 | 245 | -238 | -0.97 | +202 |
| skip when SPY is below its VWAP | 190 | -237 | -1.25 | 265 | -203 | -0.77 | +237 |
| skip when SPY fell over the last 15 min | 142 | -147 | -1.03 | 313 | -293 | -0.94 | +147 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 111 | -89 | -0.81 | 344 | -351 | -1.02 | +89 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 381 | -326 | -0.86 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 88 | -300 | -3.41 | 367 | -140 | -0.38 | +300 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 366 | -233 | -0.64 | +207 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 378 | -415 | -1.10 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 84 | -0 | -0.00 | 371 | -440 | -1.19 | +0 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 172 | -380 | -2.21 | 283 | -60 | -0.21 | +380 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 56 | 41% (29-54) | +0.22 | -1.13 | -63 |  |
| 60-240 | 196 | 40% (33-47) | +0.03 | -0.97 | -190 |  |
| 240-375 | 111 | 31% (23-40) | -1.35 | -2.79 | -310 | ▼ |
| 375-390 | 92 | 58% (47-67) | +2.49 | +1.34 | +123 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 137 | 39% (31-47) | -0.05 | -0.96 | -132 |  |
| -0.2 to 0 | 73 | 45% (34-57) | +0.77 | -0.96 | -70 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 190 | 41% (34-48) | +0.02 | -1.25 | -237 |  |
| above VWAP | 265 | 42% (36-48) | +0.35 | -0.77 | -203 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 152 | 41% (33-49) | +0.05 | -0.85 | -129 |  |
| (0.118, 0.367] | 151 | 40% (32-48) | -0.07 | -1.26 | -191 |  |
| (0.367, 5.591] | 152 | 43% (36-51) | +0.65 | -0.79 | -120 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 149 | 47% (39-55) | +0.84 | -0.18 | -26 |  |
| (0.142, 0.46] | 148 | 38% (30-46) | -0.16 | -1.47 | -218 |  |
| (0.46, 4.846] | 148 | 42% (34-50) | +0.34 | -0.91 | -135 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.435] | 152 | 44% (36-52) | +0.59 | -0.70 | -107 |  |
| (-0.435, 0.384] | 151 | 41% (34-49) | +0.02 | -0.92 | -139 |  |
| (0.384, 9.926] | 152 | 39% (31-47) | +0.03 | -1.28 | -195 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 152 | 39% (32-47) | -0.26 | -1.32 | -201 |  |
| (0.0578, 0.134] | 151 | 44% (36-52) | +0.36 | -0.77 | -116 |  |
| (0.134, 0.924] | 152 | 41% (33-49) | +0.54 | -0.81 | -123 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.22] | 152 | 44% (36-52) | +0.37 | -0.52 | -79 |  |
| (0.22, 0.346] | 151 | 40% (32-48) | -0.02 | -1.33 | -201 |  |
| (0.346, 2.663] | 152 | 40% (33-48) | +0.29 | -1.05 | -160 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 152 | 40% (33-48) | +0.14 | -1.05 | -159 |  |
| (2.379, 3.31] | 151 | 50% (42-58) | +1.28 | +0.06 | +10 | ▲ |
| (3.31, 19.488] | 152 | 34% (27-41) | -0.77 | -1.91 | -291 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 152 | 46% (38-54) | +0.32 | -0.39 | -59 |  |
| (0.104, 0.167] | 151 | 38% (30-46) | -0.15 | -1.16 | -176 |  |
| (0.167, 0.76] | 152 | 40% (33-48) | +0.47 | -1.35 | -206 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.631] | 110 | 31% (23-40) | -1.07 | -1.84 | -202 | ▼ |
| (-0.631, 0.651] | 109 | 54% (45-63) | +1.61 | +1.00 | +108 | ▲ |
| (0.651, 14.989] | 110 | 44% (35-53) | +0.56 | -0.17 | -18 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.531] | 112 | 45% (36-54) | +0.08 | -0.53 | -59 |  |
| (0.531, 0.855] | 112 | 42% (33-51) | +0.18 | -0.51 | -57 |  |
| (0.855, 3.799] | 112 | 41% (32-50) | +0.65 | -0.18 | -20 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.867] | 112 | 41% (32-50) | -0.15 | -0.75 | -84 |  |
| (0.867, 1.501] | 112 | 46% (37-56) | +0.81 | +0.14 | +16 |  |
| (1.501, 9.058] | 112 | 40% (32-49) | +0.25 | -0.61 | -69 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 112 | 41% (32-50) | +0.05 | -0.54 | -60 |  |
| (0.382, 0.614] | 112 | 45% (36-54) | +0.23 | -0.47 | -53 |  |
| (0.614, 4.001] | 112 | 42% (33-51) | +0.63 | -0.21 | -24 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 221, target 121, time_stop 87, eod 26

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 152 | 38% | 18% | 38% |
| (0.104, 0.167] | 151 | 53% | 26% | 14% |
| (0.167, 0.76] | 152 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
