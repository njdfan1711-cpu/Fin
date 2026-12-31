# Scalp signal analysis (trail exits)

_462 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 462 | 46% (42-51) | -0.37 | -1.54 | -712 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 95 | +142 | +1.49 | 367 | -854 | -2.33 | -142 |
| skip first 30 min | 12 | -69 | -5.76 | 450 | -643 | -1.43 | +69 |
| skip when SPY is down on the day | 217 | -405 | -1.87 | 245 | -307 | -1.25 | +405 |
| skip when SPY is below its VWAP | 195 | -399 | -2.05 | 267 | -313 | -1.17 | +399 |
| skip when SPY fell over the last 15 min | 143 | -246 | -1.72 | 319 | -466 | -1.46 | +246 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 113 | -114 | -1.01 | 349 | -598 | -1.71 | +114 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 388 | -566 | -1.46 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 89 | -292 | -3.28 | 373 | -421 | -1.13 | +292 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 373 | -429 | -1.15 | +283 |
| skip when the stop is inside normal noise (range > stop) | 78 | -32 | -0.41 | 384 | -680 | -1.77 | +32 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 86 | -35 | -0.41 | 376 | -677 | -1.80 | +35 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 173 | -460 | -2.66 | 289 | -252 | -0.87 | +460 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | -1.53 | -2.85 | -165 |  |
| 60-240 | 197 | 44% (37-51) | -0.89 | -1.89 | -372 |  |
| 240-375 | 112 | 43% (34-52) | -1.39 | -2.83 | -317 |  |
| 375-390 | 95 | 59% (49-68) | +2.61 | +1.49 | +142 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 142 | 46% (38-54) | -0.75 | -1.65 | -235 |  |
| -0.2 to 0 | 75 | 45% (35-57) | -0.58 | -2.27 | -170 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 195 | 44% (37-51) | -0.79 | -2.05 | -399 |  |
| above VWAP | 267 | 48% (42-54) | -0.06 | -1.17 | -313 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 154 | 46% (38-54) | -0.28 | -1.18 | -181 |  |
| (0.12, 0.367] | 154 | 49% (42-57) | -0.33 | -1.51 | -233 |  |
| (0.367, 5.591] | 154 | 44% (36-51) | -0.50 | -1.94 | -299 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 150 | 52% (44-60) | +0.27 | -0.74 | -110 |  |
| (0.145, 0.462] | 150 | 43% (35-51) | -1.00 | -2.30 | -345 |  |
| (0.462, 4.846] | 150 | 47% (40-55) | -0.01 | -1.25 | -188 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.44] | 154 | 49% (41-57) | -0.26 | -1.49 | -229 |  |
| (-0.44, 0.373] | 154 | 47% (40-55) | -0.21 | -1.19 | -183 |  |
| (0.373, 9.926] | 154 | 43% (35-51) | -0.64 | -1.95 | -300 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.057] | 156 | 43% (35-51) | -1.09 | -2.13 | -333 |  |
| (0.057, 0.132] | 152 | 49% (41-57) | +0.19 | -0.91 | -138 |  |
| (0.132, 0.924] | 154 | 47% (40-55) | -0.20 | -1.57 | -241 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 154 | 45% (38-53) | -0.18 | -1.06 | -163 |  |
| (0.219, 0.345] | 154 | 49% (41-57) | -0.45 | -1.75 | -269 |  |
| (0.345, 2.663] | 154 | 45% (37-53) | -0.48 | -1.82 | -280 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 155 | 47% (39-55) | -0.10 | -1.27 | -197 |  |
| (2.377, 3.297] | 153 | 54% (46-62) | +0.39 | -0.81 | -124 | ▲ |
| (3.297, 19.488] | 154 | 38% (30-46) | -1.40 | -2.54 | -391 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 154 | 48% (40-56) | -0.08 | -0.78 | -120 |  |
| (0.104, 0.166] | 154 | 48% (40-56) | -0.63 | -1.60 | -247 |  |
| (0.166, 0.76] | 154 | 43% (35-51) | -0.41 | -2.24 | -345 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.559] | 112 | 44% (35-53) | -1.03 | -1.80 | -202 |  |
| (-0.559, 0.634] | 112 | 58% (49-67) | +0.81 | +0.21 | +24 | ▲ |
| (0.634, 14.989] | 112 | 53% (43-62) | -0.42 | -1.15 | -129 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.53] | 115 | 49% (40-58) | -0.59 | -1.19 | -137 |  |
| (0.53, 0.846] | 114 | 55% (46-64) | -0.19 | -0.88 | -101 |  |
| (0.846, 3.799] | 114 | 50% (41-59) | -0.02 | -0.84 | -96 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.869] | 115 | 49% (40-58) | -0.89 | -1.49 | -171 |  |
| (0.869, 1.501] | 114 | 53% (44-62) | +0.04 | -0.62 | -71 |  |
| (1.501, 9.058] | 114 | 53% (44-62) | +0.05 | -0.81 | -92 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.381] | 115 | 48% (39-57) | -0.32 | -0.91 | -104 |  |
| (0.381, 0.613] | 114 | 56% (47-65) | -0.50 | -1.20 | -137 | ▲ |
| (0.613, 4.001] | 114 | 50% (41-59) | +0.02 | -0.81 | -92 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 198, stop 192, time_stop 54, eod 18

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 154 | 34% | 32% | 29% |
| (0.104, 0.166] | 154 | 44% | 47% | 5% |
| (0.166, 0.76] | 154 | 47% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
