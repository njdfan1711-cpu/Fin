# Scalp signal analysis (fixed exits)

_438 tagged trades, 58 trading days (2026-10-01 to 2026-12-22). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 438 | 42% (37-46) | +0.28 | -0.92 | -402 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 88 | +122 | +1.39 | 350 | -524 | -1.50 | -122 |
| skip first 30 min | 9 | -55 | -6.11 | 429 | -347 | -0.81 | +55 |
| skip when SPY is down on the day | 204 | -202 | -0.99 | 234 | -199 | -0.85 | +202 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 251 | -168 | -0.67 | +233 |
| skip when SPY fell over the last 15 min | 137 | -130 | -0.95 | 301 | -272 | -0.90 | +130 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 107 | -78 | -0.73 | 331 | -324 | -0.98 | +78 |
| skip stock not beating SPY over 15 min | 72 | -107 | -1.48 | 366 | -295 | -0.81 | +107 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -280 | -3.30 | 353 | -121 | -0.34 | +280 |
| skip volume spikes above 5x average | 86 | -189 | -2.20 | 352 | -212 | -0.60 | +189 |
| skip when the stop is inside normal noise (range > stop) | 77 | -25 | -0.33 | 361 | -376 | -1.04 | +25 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 80 | +11 | +0.13 | 358 | -412 | -1.15 | -11 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 167 | -376 | -2.25 | 271 | -25 | -0.09 | +376 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | +0.33 | -1.09 | -57 |  |
| 60-240 | 191 | 40% (34-47) | +0.09 | -0.91 | -175 |  |
| 240-375 | 107 | 31% (23-40) | -1.27 | -2.74 | -293 | ▼ |
| 375-390 | 88 | 58% (48-68) | +2.55 | +1.39 | +122 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 39% (31-48) | +0.00 | -0.92 | -124 |  |
| -0.2 to 0 | 69 | 43% (32-55) | +0.64 | -1.14 | -79 |  |
| 0 to 0.2 | 95 | 42% (33-52) | +0.59 | -0.55 | -52 |  |
| > 0.2 | 139 | 42% (35-51) | +0.17 | -1.06 | -147 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 251 | 42% (36-48) | +0.46 | -0.67 | -168 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 146 | 41% (33-49) | +0.14 | -0.77 | -113 |  |
| (0.114, 0.369] | 146 | 42% (34-50) | +0.16 | -1.03 | -151 |  |
| (0.369, 5.591] | 146 | 42% (34-50) | +0.54 | -0.94 | -137 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.141] | 143 | 48% (40-56) | +0.89 | -0.14 | -20 |  |
| (0.141, 0.465] | 143 | 38% (31-47) | +0.08 | -1.27 | -181 |  |
| (0.465, 4.846] | 143 | 41% (34-49) | +0.23 | -1.02 | -145 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.463] | 146 | 44% (36-52) | +0.52 | -0.74 | -107 |  |
| (-0.463, 0.398] | 146 | 42% (34-50) | +0.29 | -0.73 | -106 |  |
| (0.398, 9.926] | 146 | 39% (32-47) | +0.04 | -1.29 | -188 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0582] | 146 | 40% (33-49) | -0.15 | -1.23 | -179 |  |
| (0.0582, 0.136] | 146 | 45% (37-53) | +0.59 | -0.56 | -81 |  |
| (0.136, 0.924] | 146 | 40% (32-48) | +0.40 | -0.97 | -141 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 146 | 45% (37-53) | +0.52 | -0.38 | -55 |  |
| (0.224, 0.351] | 146 | 40% (32-48) | -0.03 | -1.42 | -207 |  |
| (0.351, 2.663] | 146 | 40% (33-49) | +0.36 | -0.95 | -139 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 146 | 40% (32-48) | +0.20 | -1.00 | -146 |  |
| (2.379, 3.334] | 146 | 50% (42-58) | +1.25 | +0.02 | +3 | ▲ |
| (3.334, 19.488] | 146 | 35% (28-43) | -0.60 | -1.77 | -258 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 146 | 47% (39-55) | +0.43 | -0.27 | -40 |  |
| (0.106, 0.17] | 146 | 39% (32-47) | +0.01 | -1.01 | -147 |  |
| (0.17, 0.76] | 146 | 39% (32-47) | +0.40 | -1.47 | -215 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.663] | 104 | 31% (23-40) | -1.11 | -1.86 | -193 | ▼ |
| (-0.663, 0.664] | 104 | 57% (47-66) | +1.98 | +1.35 | +140 | ▲ |
| (0.664, 14.989] | 104 | 42% (33-52) | +0.53 | -0.20 | -21 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 107 | 46% (37-55) | +0.31 | -0.30 | -32 |  |
| (0.551, 0.888] | 106 | 45% (36-55) | +0.72 | +0.03 | +3 |  |
| (0.888, 3.799] | 106 | 38% (29-47) | +0.18 | -0.65 | -69 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.891] | 107 | 44% (35-53) | +0.23 | -0.37 | -40 |  |
| (0.891, 1.58] | 106 | 44% (35-54) | +0.69 | +0.02 | +2 |  |
| (1.58, 9.058] | 106 | 41% (32-50) | +0.28 | -0.57 | -60 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.395] | 107 | 40% (31-50) | -0.02 | -0.59 | -64 |  |
| (0.395, 0.628] | 106 | 47% (38-57) | +0.69 | -0.02 | -2 |  |
| (0.628, 4.001] | 106 | 42% (33-51) | +0.53 | -0.31 | -32 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.19%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 214, target 120, time_stop 80, eod 24

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 146 | 38% | 18% | 38% |
| (0.106, 0.17] | 146 | 53% | 27% | 12% |
| (0.17, 0.76] | 146 | 56% | 36% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
