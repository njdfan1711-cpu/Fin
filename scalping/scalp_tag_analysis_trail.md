# Scalp signal analysis (trail exits)

_437 tagged trades, 57 trading days (2026-10-01 to 2026-12-21). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 437 | 47% (42-51) | -0.32 | -1.52 | -665 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 88 | +145 | +1.65 | 349 | -810 | -2.32 | -145 |
| skip first 30 min | 9 | -50 | -5.58 | 428 | -615 | -1.44 | +50 |
| skip when SPY is down on the day | 203 | -393 | -1.94 | 234 | -272 | -1.16 | +393 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 250 | -282 | -1.13 | +383 |
| skip when SPY fell over the last 15 min | 138 | -229 | -1.66 | 299 | -436 | -1.46 | +229 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 107 | -125 | -1.17 | 330 | -540 | -1.64 | +125 |
| skip stock not beating SPY over 15 min | 72 | -139 | -1.93 | 365 | -526 | -1.44 | +139 |
| skip afternoon entries (2:00-3:45 PM) | 85 | -272 | -3.20 | 352 | -392 | -1.11 | +272 |
| skip volume spikes above 5x average | 86 | -265 | -3.08 | 351 | -400 | -1.14 | +265 |
| skip when the stop is inside normal noise (range > stop) | 77 | -26 | -0.33 | 360 | -639 | -1.78 | +26 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 80 | -14 | -0.18 | 357 | -650 | -1.82 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 167 | -468 | -2.81 | 270 | -196 | -0.73 | +468 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 52 | 40% (28-54) | -1.39 | -2.81 | -146 |  |
| 60-240 | 190 | 44% (37-51) | -0.90 | -1.91 | -363 |  |
| 240-375 | 107 | 43% (34-52) | -1.34 | -2.81 | -300 |  |
| 375-390 | 88 | 61% (51-71) | +2.80 | +1.65 | +145 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 69 | 45% (34-57) | -0.81 | -2.58 | -178 |  |
| 0 to 0.2 | 95 | 45% (36-55) | -0.11 | -1.24 | -118 |  |
| > 0.2 | 139 | 49% (41-57) | +0.12 | -1.11 | -154 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 250 | 48% (42-55) | +0.01 | -1.13 | -282 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.114] | 146 | 46% (38-54) | -0.23 | -1.15 | -167 |  |
| (0.114, 0.368] | 145 | 52% (44-60) | -0.13 | -1.34 | -194 |  |
| (0.368, 5.591] | 146 | 42% (34-50) | -0.60 | -2.08 | -303 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.141] | 143 | 52% (44-60) | +0.27 | -0.76 | -109 |  |
| (0.141, 0.464] | 142 | 43% (35-51) | -0.87 | -2.22 | -315 |  |
| (0.464, 4.846] | 143 | 47% (39-55) | -0.08 | -1.33 | -191 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.457] | 146 | 49% (41-57) | -0.34 | -1.60 | -233 |  |
| (-0.457, 0.399] | 145 | 49% (41-57) | +0.02 | -0.99 | -144 |  |
| (0.399, 9.926] | 146 | 42% (35-51) | -0.64 | -1.97 | -288 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 147 | 44% (36-52) | -0.91 | -1.99 | -292 |  |
| (0.0584, 0.136] | 144 | 50% (42-58) | +0.29 | -0.87 | -126 |  |
| (0.136, 0.924] | 146 | 47% (39-55) | -0.33 | -1.69 | -247 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.223] | 146 | 47% (39-55) | -0.04 | -0.94 | -137 |  |
| (0.223, 0.351] | 145 | 49% (41-57) | -0.45 | -1.84 | -267 |  |
| (0.351, 2.663] | 146 | 45% (37-53) | -0.48 | -1.79 | -261 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 146 | 48% (40-56) | +0.05 | -1.15 | -169 |  |
| (2.378, 3.334] | 145 | 54% (46-62) | +0.36 | -0.87 | -125 |  |
| (3.334, 19.488] | 146 | 38% (30-46) | -1.37 | -2.54 | -371 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 147 | 48% (40-56) | -0.02 | -0.73 | -108 |  |
| (0.106, 0.17] | 144 | 49% (41-57) | -0.52 | -1.54 | -222 |  |
| (0.17, 0.76] | 146 | 42% (35-51) | -0.43 | -2.30 | -335 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.648] | 105 | 44% (35-53) | -1.12 | -1.89 | -198 |  |
| (-0.648, 0.669] | 102 | 62% (52-71) | +1.21 | +0.60 | +61 | ▲ |
| (0.669, 14.989] | 104 | 52% (42-61) | -0.45 | -1.17 | -122 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.552] | 106 | 51% (42-60) | -0.25 | -0.86 | -91 |  |
| (0.552, 0.888] | 106 | 57% (47-66) | -0.20 | -0.88 | -93 | ▲ |
| (0.888, 3.799] | 106 | 49% (40-58) | -0.12 | -0.96 | -101 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.889] | 106 | 51% (42-60) | -0.64 | -1.25 | -132 |  |
| (0.889, 1.556] | 106 | 53% (43-62) | +0.06 | -0.61 | -64 |  |
| (1.556, 9.058] | 106 | 53% (43-62) | +0.01 | -0.84 | -89 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.395] | 106 | 48% (39-58) | -0.38 | -0.95 | -101 |  |
| (0.395, 0.629] | 106 | 58% (49-67) | -0.32 | -1.04 | -110 | ▲ |
| (0.629, 4.001] | 106 | 50% (41-59) | +0.13 | -0.71 | -75 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 193, stop 181, time_stop 48, eod 15

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 147 | 35% | 33% | 28% |
| (0.106, 0.17] | 144 | 43% | 49% | 3% |
| (0.17, 0.76] | 146 | 47% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
