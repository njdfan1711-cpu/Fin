# Scalp signal analysis (trail exits)

_356 tagged trades, 45 trading days (2026-10-01 to 2026-12-03). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 356 | 44% (39-50) | -0.66 | -1.97 | -701 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 65 | +18 | +0.28 | 291 | -719 | -2.47 | -18 |
| skip first 30 min | 5 | -22 | -4.48 | 351 | -679 | -1.93 | +22 |
| skip when SPY is down on the day | 157 | -330 | -2.10 | 199 | -371 | -1.86 | +330 |
| skip when SPY is below its VWAP | 144 | -339 | -2.35 | 212 | -363 | -1.71 | +339 |
| skip when SPY fell over the last 15 min | 118 | -204 | -1.73 | 238 | -497 | -2.09 | +204 |
| skip over-extended (30-min run in top quarter, > 0.55%) | 88 | -233 | -2.65 | 268 | -468 | -1.75 | +233 |
| skip stock not beating SPY over 15 min | 57 | -130 | -2.29 | 299 | -571 | -1.91 | +130 |
| skip afternoon entries (2:00-3:45 PM) | 75 | -263 | -3.50 | 281 | -439 | -1.56 | +263 |
| skip volume spikes above 5x average | 76 | -244 | -3.21 | 280 | -457 | -1.63 | +244 |
| skip when the stop is inside normal noise (range > stop) | 52 | -85 | -1.63 | 304 | -616 | -2.03 | +85 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 59 | -90 | -1.53 | 297 | -611 | -2.06 | +90 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 147 | -448 | -3.05 | 209 | -253 | -1.21 | +448 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 42 | 45% (31-60) | -0.73 | -2.30 | -97 |  |
| 60-240 | 155 | 43% (35-50) | -1.06 | -2.15 | -333 |  |
| 240-375 | 94 | 40% (31-51) | -1.52 | -3.08 | -290 |  |
| 375-390 | 65 | 54% (42-65) | +1.60 | +0.28 | +18 |  |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 98 | 47% (37-57) | -0.47 | -1.45 | -142 |  |
| -0.2 to 0 | 59 | 42% (31-55) | -1.24 | -3.19 | -188 |  |
| 0 to 0.2 | 81 | 40% (30-50) | -1.31 | -2.51 | -203 |  |
| > 0.2 | 118 | 47% (38-56) | -0.07 | -1.42 | -168 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 144 | 42% (34-50) | -0.91 | -2.35 | -339 |  |
| above VWAP | 212 | 46% (40-53) | -0.49 | -1.71 | -363 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.113] | 119 | 41% (33-50) | -0.65 | -1.62 | -193 |  |
| (0.113, 0.367] | 118 | 53% (44-61) | -0.13 | -1.48 | -175 |  |
| (0.367, 5.591] | 119 | 39% (31-48) | -1.19 | -2.80 | -334 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.123] | 117 | 51% (42-60) | +0.32 | -0.73 | -86 |  |
| (0.123, 0.441] | 117 | 43% (34-52) | -1.00 | -2.55 | -299 |  |
| (0.441, 4.846] | 117 | 40% (32-49) | -1.15 | -2.51 | -294 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.574] | 119 | 48% (39-57) | -0.49 | -1.84 | -218 |  |
| (-0.574, 0.285] | 119 | 45% (36-53) | -0.29 | -1.41 | -167 |  |
| (0.285, 9.926] | 118 | 41% (32-50) | -1.20 | -2.67 | -315 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.056] | 119 | 44% (35-53) | -1.01 | -2.18 | -260 |  |
| (0.056, 0.127] | 119 | 49% (40-58) | +0.04 | -1.17 | -140 |  |
| (0.127, 0.924] | 118 | 41% (32-50) | -1.01 | -2.56 | -302 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.222] | 119 | 45% (37-54) | -0.12 | -1.08 | -129 |  |
| (0.222, 0.35] | 118 | 48% (39-57) | -0.53 | -2.01 | -238 |  |
| (0.35, 2.663] | 119 | 39% (31-48) | -1.33 | -2.81 | -335 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.399] | 119 | 44% (35-53) | -0.64 | -1.92 | -229 |  |
| (2.399, 3.503] | 118 | 53% (44-62) | +0.73 | -0.64 | -75 | ▲ |
| (3.503, 19.488] | 119 | 36% (28-45) | -2.05 | -3.34 | -398 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 119 | 46% (38-55) | -0.15 | -0.86 | -102 |  |
| (0.104, 0.166] | 118 | 47% (38-56) | -0.78 | -1.89 | -223 |  |
| (0.166, 0.76] | 119 | 40% (32-49) | -1.05 | -3.16 | -376 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.793] | 78 | 44% (33-55) | -1.35 | -2.12 | -166 |  |
| (-0.793, 0.687] | 75 | 55% (43-65) | +0.13 | -0.46 | -34 |  |
| (0.687, 14.989] | 77 | 55% (43-65) | -0.51 | -1.24 | -96 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.544] | 79 | 48% (37-59) | -0.69 | -1.29 | -102 |  |
| (0.544, 0.847] | 79 | 56% (45-66) | -0.52 | -1.23 | -97 | ▲ |
| (0.847, 3.799] | 79 | 48% (37-59) | -0.76 | -1.56 | -123 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.889] | 79 | 49% (39-60) | -1.07 | -1.69 | -133 |  |
| (0.889, 1.631] | 79 | 48% (37-59) | -0.76 | -1.44 | -114 |  |
| (1.631, 9.058] | 79 | 54% (43-65) | -0.13 | -0.96 | -75 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.407] | 79 | 47% (36-58) | -0.70 | -1.27 | -101 |  |
| (0.407, 0.616] | 79 | 59% (48-70) | -0.28 | -1.00 | -79 | ▲ |
| (0.616, 4.001] | 79 | 46% (35-57) | -0.98 | -1.81 | -143 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.16%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 10% of trades
- Reached +0.5% at some point: 2% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 43%
- Exit mix: trail_stop 153, stop 153, time_stop 39, eod 11

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 119 | 35% | 34% | 27% |
| (0.104, 0.166] | 118 | 45% | 47% | 4% |
| (0.166, 0.76] | 119 | 49% | 49% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
