# Scalp signal analysis (trail exits)

_464 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 464 | 46% (42-51) | -0.36 | -1.53 | -712 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 95 | +142 | +1.49 | 369 | -853 | -2.31 | -142 |
| skip first 30 min | 12 | -69 | -5.76 | 452 | -642 | -1.42 | +69 |
| skip when SPY is down on the day | 219 | -404 | -1.85 | 245 | -307 | -1.25 | +404 |
| skip when SPY is below its VWAP | 195 | -399 | -2.05 | 269 | -312 | -1.16 | +399 |
| skip when SPY fell over the last 15 min | 143 | -246 | -1.72 | 321 | -466 | -1.45 | +246 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 113 | -108 | -0.96 | 351 | -604 | -1.72 | +108 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 390 | -565 | -1.45 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 91 | -291 | -3.20 | 373 | -421 | -1.13 | +291 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 375 | -428 | -1.14 | +283 |
| skip when the stop is inside normal noise (range > stop) | 78 | -32 | -0.41 | 386 | -679 | -1.76 | +32 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 86 | -35 | -0.41 | 378 | -676 | -1.79 | +35 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 175 | -459 | -2.62 | 289 | -252 | -0.87 | +459 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | -1.53 | -2.85 | -165 |  |
| 60-240 | 197 | 44% (37-51) | -0.89 | -1.89 | -372 |  |
| 240-375 | 114 | 43% (34-52) | -1.34 | -2.77 | -316 |  |
| 375-390 | 95 | 59% (49-68) | +2.61 | +1.49 | +142 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 144 | 46% (38-54) | -0.72 | -1.63 | -234 |  |
| -0.2 to 0 | 75 | 45% (35-57) | -0.58 | -2.27 | -170 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 195 | 44% (37-51) | -0.79 | -2.05 | -399 |  |
| above VWAP | 269 | 48% (42-54) | -0.05 | -1.16 | -312 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 155 | 46% (39-54) | -0.26 | -1.16 | -180 |  |
| (0.12, 0.367] | 154 | 49% (41-57) | -0.34 | -1.53 | -236 |  |
| (0.367, 5.591] | 155 | 44% (36-52) | -0.48 | -1.91 | -296 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 151 | 52% (44-59) | +0.24 | -0.78 | -117 |  |
| (0.146, 0.463] | 150 | 43% (36-51) | -0.95 | -2.25 | -337 |  |
| (0.463, 4.846] | 151 | 47% (39-55) | -0.01 | -1.25 | -188 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.457] | 155 | 48% (41-56) | -0.25 | -1.48 | -229 |  |
| (-0.457, 0.367] | 154 | 47% (40-55) | -0.24 | -1.22 | -188 |  |
| (0.367, 9.926] | 155 | 43% (36-51) | -0.60 | -1.90 | -295 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0564] | 155 | 43% (35-50) | -1.10 | -2.14 | -332 |  |
| (0.0564, 0.13] | 154 | 49% (41-57) | +0.20 | -0.90 | -139 |  |
| (0.13, 0.924] | 155 | 48% (40-56) | -0.18 | -1.55 | -240 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 155 | 46% (38-54) | -0.16 | -1.05 | -162 |  |
| (0.219, 0.345] | 154 | 49% (41-57) | -0.45 | -1.75 | -269 |  |
| (0.345, 2.663] | 155 | 45% (37-52) | -0.47 | -1.81 | -280 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 156 | 47% (40-55) | -0.09 | -1.26 | -196 |  |
| (2.377, 3.286] | 153 | 54% (46-62) | +0.44 | -0.77 | -117 | ▲ |
| (3.286, 19.488] | 155 | 37% (30-45) | -1.43 | -2.57 | -398 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 155 | 48% (40-56) | -0.10 | -0.80 | -125 |  |
| (0.104, 0.166] | 155 | 48% (41-56) | -0.58 | -1.56 | -242 |  |
| (0.166, 0.76] | 154 | 43% (35-51) | -0.41 | -2.24 | -345 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.589] | 113 | 44% (35-53) | -1.00 | -1.78 | -201 |  |
| (-0.589, 0.636] | 112 | 58% (49-67) | +0.81 | +0.21 | +24 | ▲ |
| (0.636, 14.989] | 113 | 52% (43-61) | -0.41 | -1.14 | -129 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.528] | 115 | 49% (40-58) | -0.55 | -1.15 | -133 |  |
| (0.528, 0.844] | 115 | 55% (46-64) | -0.33 | -1.03 | -118 |  |
| (0.844, 3.799] | 115 | 50% (41-59) | +0.11 | -0.71 | -82 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.874] | 115 | 49% (40-58) | -0.89 | -1.49 | -171 |  |
| (0.874, 1.512] | 115 | 52% (43-61) | -0.01 | -0.67 | -77 |  |
| (1.512, 9.058] | 115 | 53% (44-62) | +0.13 | -0.74 | -85 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 115 | 48% (39-57) | -0.32 | -0.91 | -104 |  |
| (0.382, 0.605] | 115 | 57% (47-65) | -0.42 | -1.13 | -130 | ▲ |
| (0.605, 4.001] | 115 | 50% (41-59) | -0.03 | -0.86 | -99 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 200, stop 192, time_stop 54, eod 18

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 155 | 34% | 32% | 28% |
| (0.104, 0.166] | 155 | 44% | 47% | 5% |
| (0.166, 0.76] | 154 | 47% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
