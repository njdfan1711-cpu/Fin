# Scalp signal analysis (fixed exits)

_418 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 418 | 40% (36-45) | +0.15 | -1.08 | -450 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +99 | +1.20 | 336 | -549 | -1.63 | -99 |
| skip first 30 min | 8 | -48 | -6.05 | 410 | -401 | -0.98 | +48 |
| skip when SPY is down on the day | 196 | -233 | -1.19 | 222 | -217 | -0.98 | +233 |
| skip when SPY is below its VWAP | 184 | -233 | -1.27 | 234 | -217 | -0.93 | +233 |
| skip when SPY fell over the last 15 min | 135 | -135 | -1.00 | 283 | -315 | -1.11 | +135 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 103 | -115 | -1.12 | 315 | -335 | -1.06 | +115 |
| skip stock not beating SPY over 15 min | 65 | -114 | -1.76 | 353 | -335 | -0.95 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 334 | -175 | -0.52 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 333 | -251 | -0.75 | +199 |
| skip when the stop is inside normal noise (range > stop) | 74 | -34 | -0.46 | 344 | -416 | -1.21 | +34 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 75 | -16 | -0.22 | 343 | -433 | -1.26 | +16 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 162 | -397 | -2.45 | 256 | -53 | -0.21 | +397 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | +0.46 | -0.98 | -50 |  |
| 60-240 | 180 | 39% (32-46) | -0.09 | -1.12 | -202 |  |
| 240-375 | 105 | 30% (22-40) | -1.34 | -2.83 | -297 | ▼ |
| 375-390 | 82 | 56% (45-66) | +2.39 | +1.20 | +99 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 131 | 38% (30-47) | -0.10 | -1.02 | -133 |  |
| -0.2 to 0 | 65 | 42% (30-54) | +0.32 | -1.53 | -99 |  |
| 0 to 0.2 | 91 | 41% (31-51) | +0.44 | -0.70 | -64 |  |
| > 0.2 | 131 | 42% (34-51) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 184 | 41% (34-48) | +0.03 | -1.27 | -233 |  |
| above VWAP | 234 | 40% (34-47) | +0.24 | -0.93 | -217 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 140 | 39% (31-47) | -0.14 | -1.13 | -159 |  |
| (0.123, 0.368] | 139 | 42% (35-51) | +0.29 | -0.88 | -123 |  |
| (0.368, 5.591] | 139 | 40% (33-49) | +0.30 | -1.21 | -169 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 137 | 47% (39-55) | +0.84 | -0.22 | -29 |  |
| (0.142, 0.459] | 136 | 38% (30-46) | -0.04 | -1.40 | -191 |  |
| (0.459, 4.846] | 137 | 39% (32-48) | -0.05 | -1.32 | -181 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.467] | 140 | 42% (34-50) | +0.23 | -1.04 | -145 |  |
| (-0.467, 0.394] | 139 | 40% (33-49) | +0.18 | -0.85 | -118 |  |
| (0.394, 9.926] | 139 | 39% (31-47) | +0.03 | -1.34 | -187 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 140 | 39% (32-48) | -0.30 | -1.40 | -196 |  |
| (0.0578, 0.134] | 139 | 43% (35-51) | +0.33 | -0.83 | -115 |  |
| (0.134, 0.924] | 139 | 39% (31-47) | +0.41 | -1.00 | -139 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 140 | 44% (36-52) | +0.49 | -0.42 | -59 |  |
| (0.225, 0.352] | 139 | 38% (30-46) | -0.27 | -1.77 | -246 |  |
| (0.352, 2.663] | 139 | 40% (32-48) | +0.23 | -1.05 | -145 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 140 | 39% (32-48) | +0.11 | -1.11 | -155 |  |
| (2.38, 3.421] | 139 | 47% (39-56) | +1.01 | -0.25 | -35 |  |
| (3.421, 19.488] | 139 | 35% (27-43) | -0.67 | -1.87 | -260 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 140 | 45% (37-53) | +0.24 | -0.48 | -67 |  |
| (0.106, 0.171] | 139 | 39% (31-47) | +0.04 | -1.00 | -140 |  |
| (0.171, 0.76] | 139 | 37% (30-46) | +0.17 | -1.75 | -243 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 99 | 29% (21-39) | -1.36 | -2.11 | -209 | ▼ |
| (-0.793, 0.658] | 96 | 53% (43-63) | +1.69 | +1.05 | +101 | ▲ |
| (0.658, 14.989] | 97 | 43% (34-53) | +0.59 | -0.14 | -13 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 100 | 43% (34-53) | +0.00 | -0.61 | -61 |  |
| (0.556, 0.897] | 100 | 43% (34-53) | +0.36 | -0.34 | -34 |  |
| (0.897, 3.799] | 99 | 38% (29-48) | +0.30 | -0.52 | -51 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.921] | 100 | 43% (34-53) | +0.19 | -0.43 | -43 |  |
| (0.921, 1.621] | 99 | 43% (34-53) | +0.54 | -0.12 | -12 |  |
| (1.621, 9.058] | 100 | 38% (29-48) | -0.07 | -0.91 | -91 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.406] | 100 | 39% (30-49) | -0.12 | -0.69 | -69 |  |
| (0.406, 0.639] | 99 | 46% (37-56) | +0.64 | -0.08 | -8 |  |
| (0.639, 4.001] | 100 | 39% (30-49) | +0.14 | -0.69 | -69 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 209, target 112, time_stop 75, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 140 | 39% | 18% | 38% |
| (0.106, 0.171] | 139 | 53% | 28% | 12% |
| (0.171, 0.76] | 139 | 58% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
