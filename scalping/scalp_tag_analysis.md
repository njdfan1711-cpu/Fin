# Scalp signal analysis (fixed exits)

_458 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 458 | 41% (37-46) | +0.21 | -0.97 | -443 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +123 | +1.34 | 366 | -567 | -1.55 | -123 |
| skip first 30 min | 12 | -74 | -6.15 | 446 | -370 | -0.83 | +74 |
| skip when SPY is down on the day | 213 | -205 | -0.96 | 245 | -238 | -0.97 | +205 |
| skip when SPY is below its VWAP | 191 | -228 | -1.20 | 267 | -215 | -0.81 | +228 |
| skip when SPY fell over the last 15 min | 142 | -147 | -1.03 | 316 | -297 | -0.94 | +147 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 112 | -80 | -0.72 | 346 | -363 | -1.05 | +80 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 384 | -329 | -0.86 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 89 | -291 | -3.27 | 369 | -152 | -0.41 | +291 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 369 | -236 | -0.64 | +207 |
| skip when the stop is inside normal noise (range > stop) | 78 | -32 | -0.41 | 380 | -411 | -1.08 | +32 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 85 | -7 | -0.08 | 373 | -437 | -1.17 | +7 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 173 | -371 | -2.14 | 285 | -73 | -0.26 | +371 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | +0.02 | -1.30 | -76 |  |
| 60-240 | 196 | 40% (33-47) | +0.03 | -0.97 | -190 |  |
| 240-375 | 112 | 31% (23-40) | -1.25 | -2.69 | -301 | ▼ |
| 375-390 | 92 | 58% (47-67) | +2.49 | +1.34 | +123 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 138 | 39% (31-47) | +0.02 | -0.89 | -123 |  |
| -0.2 to 0 | 75 | 44% (33-55) | +0.59 | -1.10 | -82 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 191 | 41% (35-48) | +0.08 | -1.20 | -228 |  |
| above VWAP | 267 | 41% (35-47) | +0.30 | -0.81 | -215 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 153 | 41% (33-48) | +0.01 | -0.88 | -135 |  |
| (0.118, 0.367] | 152 | 40% (33-48) | -0.04 | -1.23 | -188 |  |
| (0.367, 5.591] | 153 | 43% (36-51) | +0.66 | -0.79 | -120 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 149 | 47% (39-55) | +0.84 | -0.18 | -26 |  |
| (0.142, 0.461] | 148 | 38% (30-46) | -0.16 | -1.47 | -218 |  |
| (0.461, 4.846] | 149 | 42% (35-50) | +0.41 | -0.84 | -126 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.431] | 153 | 44% (37-52) | +0.61 | -0.67 | -103 |  |
| (-0.431, 0.384] | 152 | 40% (33-48) | -0.09 | -1.02 | -155 |  |
| (0.384, 9.926] | 153 | 39% (32-47) | +0.10 | -1.21 | -185 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 153 | 39% (32-47) | -0.29 | -1.35 | -206 |  |
| (0.0571, 0.133] | 152 | 44% (36-52) | +0.42 | -0.68 | -104 |  |
| (0.133, 0.924] | 153 | 41% (33-48) | +0.50 | -0.88 | -134 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.22] | 153 | 44% (36-52) | +0.33 | -0.56 | -85 |  |
| (0.22, 0.345] | 152 | 40% (33-48) | +0.05 | -1.26 | -191 |  |
| (0.345, 2.663] | 153 | 40% (32-48) | +0.25 | -1.09 | -167 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 153 | 40% (32-48) | +0.16 | -1.02 | -156 |  |
| (2.377, 3.303] | 152 | 50% (42-58) | +1.21 | +0.00 | +0 | ▲ |
| (3.303, 19.488] | 153 | 34% (27-42) | -0.73 | -1.88 | -287 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 153 | 46% (38-54) | +0.28 | -0.42 | -65 |  |
| (0.104, 0.167] | 152 | 38% (31-46) | -0.08 | -1.10 | -167 |  |
| (0.167, 0.76] | 153 | 40% (32-48) | +0.43 | -1.39 | -212 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.624] | 111 | 32% (24-41) | -1.02 | -1.79 | -199 | ▼ |
| (-0.624, 0.651] | 110 | 53% (43-62) | +1.45 | +0.84 | +93 | ▲ |
| (0.651, 14.989] | 111 | 44% (35-53) | +0.65 | -0.08 | -9 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.532] | 113 | 44% (35-53) | +0.02 | -0.59 | -66 |  |
| (0.532, 0.855] | 113 | 42% (34-52) | +0.28 | -0.41 | -47 |  |
| (0.855, 3.799] | 113 | 41% (32-50) | +0.59 | -0.24 | -27 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.867] | 113 | 41% (32-50) | -0.20 | -0.79 | -90 |  |
| (0.867, 1.501] | 113 | 46% (37-55) | +0.75 | +0.08 | +9 |  |
| (1.501, 9.058] | 113 | 41% (32-50) | +0.34 | -0.53 | -59 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 113 | 41% (32-50) | +0.00 | -0.59 | -66 |  |
| (0.382, 0.614] | 113 | 45% (36-54) | +0.32 | -0.38 | -43 |  |
| (0.614, 4.001] | 113 | 42% (33-51) | +0.57 | -0.27 | -30 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 223, target 122, time_stop 87, eod 26

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 153 | 38% | 18% | 38% |
| (0.104, 0.167] | 152 | 53% | 26% | 14% |
| (0.167, 0.76] | 153 | 56% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
