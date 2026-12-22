# Scalp signal analysis (fixed exits)

_440 tagged trades, 58 trading days (2026-10-01 to 2026-12-22). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 440 | 42% (37-46) | +0.28 | -0.92 | -406 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 88 | +122 | +1.39 | 352 | -528 | -1.50 | -122 |
| skip first 30 min | 9 | -55 | -6.11 | 431 | -351 | -0.81 | +55 |
| skip when SPY is down on the day | 206 | -206 | -1.00 | 234 | -199 | -0.85 | +206 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 253 | -172 | -0.68 | +233 |
| skip when SPY fell over the last 15 min | 138 | -136 | -0.99 | 302 | -269 | -0.89 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 108 | -85 | -0.79 | 332 | -321 | -0.97 | +85 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 368 | -299 | -0.81 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 86 | -287 | -3.34 | 354 | -119 | -0.34 | +287 |
| skip volume spikes above 5x average | 87 | -196 | -2.25 | 353 | -210 | -0.59 | +196 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 363 | -380 | -1.05 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 80 | +11 | +0.13 | 360 | -416 | -1.16 | -11 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 168 | -374 | -2.23 | 272 | -32 | -0.12 | +374 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 191 | 40% (34-47) | +0.09 | -0.91 | -175 |  |
| 240-375 | 109 | 31% (23-40) | -1.27 | -2.72 | -297 | ▼ |
| 375-390 | 88 | 58% (48-68) | +2.55 | +1.39 | +122 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 71 | 44% (33-55) | +0.59 | -1.16 | -82 |  |
| 0 to 0.2 | 95 | 42% (33-52) | +0.59 | -0.55 | -52 |  |
| > 0.2 | 139 | 42% (35-51) | +0.17 | -1.06 | -147 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 253 | 42% (36-48) | +0.45 | -0.68 | -172 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.115] | 147 | 41% (33-49) | +0.10 | -0.81 | -120 |  |
| (0.115, 0.368] | 146 | 42% (34-50) | +0.18 | -1.03 | -150 |  |
| (0.368, 5.591] | 147 | 42% (34-50) | +0.55 | -0.93 | -136 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 144 | 48% (40-56) | +0.95 | -0.08 | -11 |  |
| (0.142, 0.464] | 143 | 38% (30-46) | -0.07 | -1.42 | -203 |  |
| (0.464, 4.846] | 144 | 42% (34-50) | +0.30 | -0.95 | -137 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.457] | 147 | 44% (36-52) | +0.50 | -0.75 | -110 |  |
| (-0.457, 0.397] | 146 | 42% (35-51) | +0.33 | -0.68 | -100 |  |
| (0.397, 9.926] | 147 | 39% (31-47) | +0.00 | -1.33 | -195 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0581] | 147 | 40% (33-48) | -0.19 | -1.26 | -186 |  |
| (0.0581, 0.136] | 146 | 45% (37-53) | +0.59 | -0.56 | -81 |  |
| (0.136, 0.924] | 147 | 40% (33-48) | +0.42 | -0.94 | -139 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 147 | 45% (37-53) | +0.54 | -0.36 | -53 |  |
| (0.223, 0.351] | 146 | 40% (32-48) | -0.03 | -1.42 | -207 |  |
| (0.351, 2.663] | 147 | 40% (33-48) | +0.32 | -0.99 | -146 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 147 | 39% (32-48) | +0.16 | -1.04 | -153 |  |
| (2.38, 3.334] | 146 | 51% (43-59) | +1.31 | +0.08 | +12 | ▲ |
| (3.334, 19.488] | 147 | 35% (27-43) | -0.64 | -1.80 | -265 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.105] | 147 | 46% (38-54) | +0.38 | -0.33 | -48 |  |
| (0.105, 0.169] | 146 | 39% (32-47) | -0.02 | -1.05 | -153 |  |
| (0.169, 0.76] | 147 | 39% (32-48) | +0.47 | -1.39 | -205 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 106 | 31% (23-40) | -1.05 | -1.81 | -192 | ▼ |
| (-0.648, 0.669] | 103 | 56% (47-65) | +1.90 | +1.29 | +133 | ▲ |
| (0.669, 14.989] | 105 | 43% (34-52) | +0.56 | -0.17 | -18 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.547] | 108 | 46% (37-56) | +0.34 | -0.27 | -29 |  |
| (0.547, 0.885] | 106 | 44% (35-54) | +0.57 | -0.12 | -13 |  |
| (0.885, 3.799] | 107 | 38% (30-48) | +0.27 | -0.56 | -60 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.889] | 107 | 44% (35-53) | +0.25 | -0.36 | -39 |  |
| (0.889, 1.556] | 107 | 45% (36-54) | +0.70 | +0.04 | +4 |  |
| (1.556, 9.058] | 107 | 40% (31-50) | +0.23 | -0.63 | -67 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.393] | 107 | 41% (32-51) | +0.07 | -0.51 | -55 |  |
| (0.393, 0.625] | 107 | 47% (38-56) | +0.63 | -0.08 | -9 |  |
| (0.625, 4.001] | 107 | 41% (32-51) | +0.48 | -0.36 | -39 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.19%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 215, target 120, time_stop 81, eod 24

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.105] | 147 | 38% | 18% | 38% |
| (0.105, 0.169] | 146 | 53% | 27% | 13% |
| (0.169, 0.76] | 147 | 56% | 37% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
