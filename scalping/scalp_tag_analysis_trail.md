# Scalp signal analysis (trail exits)

_438 tagged trades, 58 trading days (2026-10-01 to 2026-12-22). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 438 | 47% (42-51) | -0.32 | -1.52 | -664 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 88 | +145 | +1.65 | 350 | -810 | -2.31 | -145 |
| skip first 30 min | 9 | -50 | -5.58 | 429 | -614 | -1.43 | +50 |
| skip when SPY is down on the day | 204 | -393 | -1.92 | 234 | -272 | -1.16 | +393 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 251 | -281 | -1.12 | +383 |
| skip when SPY fell over the last 15 min | 138 | -229 | -1.66 | 300 | -435 | -1.45 | +229 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 107 | -118 | -1.10 | 331 | -547 | -1.65 | +118 |
| skip stock not beating SPY over 15 min | 72 | -139 | -1.93 | 366 | -526 | -1.44 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -272 | -3.20 | 353 | -392 | -1.11 | +272 |
| skip volume spikes above 5x average | 86 | -265 | -3.08 | 352 | -400 | -1.14 | +265 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 361 | -639 | -1.77 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 80 | -14 | -0.18 | 358 | -650 | -1.82 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 167 | -468 | -2.81 | 271 | -196 | -0.72 | +468 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 191 | 44% (37-51) | -0.89 | -1.90 | -363 |  |
| 240-375 | 107 | 43% (34-52) | -1.34 | -2.81 | -300 |  |
| 375-390 | 88 | 61% (51-71) | +2.80 | +1.65 | +145 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 135 | 47% (38-55) | -0.67 | -1.59 | -215 |  |
| -0.2 to 0 | 69 | 45% (34-57) | -0.81 | -2.58 | -178 |  |
| 0 to 0.2 | 95 | 45% (36-55) | -0.11 | -1.24 | -118 |  |
| > 0.2 | 139 | 49% (41-57) | +0.12 | -1.11 | -154 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 251 | 49% (42-55) | +0.01 | -1.12 | -281 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 146 | 46% (38-54) | -0.23 | -1.15 | -167 |  |
| (0.114, 0.369] | 146 | 53% (45-61) | -0.13 | -1.32 | -193 |  |
| (0.369, 5.591] | 146 | 42% (34-50) | -0.60 | -2.08 | -304 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.141] | 143 | 52% (44-60) | +0.27 | -0.76 | -109 |  |
| (0.141, 0.465] | 143 | 43% (35-51) | -0.86 | -2.20 | -315 |  |
| (0.465, 4.846] | 143 | 48% (40-56) | -0.08 | -1.33 | -190 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.463] | 146 | 49% (41-57) | -0.34 | -1.60 | -233 |  |
| (-0.463, 0.398] | 146 | 49% (41-57) | +0.03 | -0.98 | -143 |  |
| (0.398, 9.926] | 146 | 42% (35-51) | -0.64 | -1.97 | -288 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0582] | 146 | 45% (37-53) | -0.89 | -1.97 | -287 |  |
| (0.0582, 0.136] | 146 | 49% (41-57) | +0.26 | -0.89 | -130 |  |
| (0.136, 0.924] | 146 | 47% (39-55) | -0.33 | -1.69 | -247 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 146 | 47% (39-55) | -0.04 | -0.94 | -137 |  |
| (0.224, 0.351] | 146 | 49% (41-57) | -0.44 | -1.83 | -266 |  |
| (0.351, 2.663] | 146 | 45% (37-53) | -0.48 | -1.79 | -261 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 146 | 48% (40-56) | +0.05 | -1.15 | -169 |  |
| (2.379, 3.334] | 146 | 55% (47-63) | +0.37 | -0.86 | -125 |  |
| (3.334, 19.488] | 146 | 38% (30-46) | -1.37 | -2.54 | -371 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 146 | 49% (41-57) | +0.06 | -0.64 | -93 |  |
| (0.106, 0.17] | 146 | 49% (41-57) | -0.59 | -1.62 | -236 |  |
| (0.17, 0.76] | 146 | 42% (35-51) | -0.43 | -2.30 | -335 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.663] | 104 | 43% (34-53) | -1.22 | -1.97 | -205 |  |
| (-0.663, 0.664] | 104 | 62% (53-71) | +1.28 | +0.65 | +68 | ▲ |
| (0.664, 14.989] | 104 | 52% (42-61) | -0.45 | -1.17 | -122 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 107 | 51% (42-61) | -0.24 | -0.85 | -91 |  |
| (0.551, 0.888] | 106 | 57% (47-66) | -0.20 | -0.88 | -93 | ▲ |
| (0.888, 3.799] | 106 | 49% (40-58) | -0.12 | -0.96 | -101 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.891] | 107 | 51% (42-61) | -0.62 | -1.22 | -131 |  |
| (0.891, 1.58] | 106 | 52% (42-61) | +0.05 | -0.62 | -66 |  |
| (1.58, 9.058] | 106 | 54% (44-63) | +0.01 | -0.84 | -89 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.395] | 107 | 49% (39-58) | -0.35 | -0.92 | -98 |  |
| (0.395, 0.628] | 106 | 58% (49-67) | -0.34 | -1.06 | -112 | ▲ |
| (0.628, 4.001] | 106 | 50% (41-59) | +0.13 | -0.71 | -75 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 194, stop 181, time_stop 48, eod 15

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 146 | 34% | 34% | 28% |
| (0.106, 0.17] | 146 | 44% | 49% | 3% |
| (0.17, 0.76] | 146 | 47% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
