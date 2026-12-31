# Scalp signal analysis (trail exits)

_458 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 458 | 47% (42-51) | -0.35 | -1.53 | -700 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 92 | +157 | +1.71 | 366 | -857 | -2.34 | -157 |
| skip first 30 min | 12 | -69 | -5.76 | 446 | -630 | -1.41 | +69 |
| skip when SPY is down on the day | 213 | -392 | -1.84 | 245 | -307 | -1.25 | +392 |
| skip when SPY is below its VWAP | 191 | -387 | -2.02 | 267 | -313 | -1.17 | +387 |
| skip when SPY fell over the last 15 min | 143 | -246 | -1.72 | 315 | -454 | -1.44 | +246 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 112 | -117 | -1.04 | 346 | -583 | -1.68 | +117 |
| skip stock not beating SPY over 15 min | 74 | -146 | -1.97 | 384 | -553 | -1.44 | +146 |
| skip afternoon entries (2:00-3:45 PM) | 89 | -292 | -3.28 | 369 | -408 | -1.11 | +292 |
| skip volume spikes above 5x average | 89 | -283 | -3.18 | 369 | -416 | -1.13 | +283 |
| skip when the stop is inside normal noise (range > stop) | 78 | -32 | -0.41 | 380 | -667 | -1.76 | +32 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 85 | -38 | -0.45 | 373 | -661 | -1.77 | +38 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 173 | -460 | -2.66 | 285 | -240 | -0.84 | +460 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | -1.53 | -2.85 | -165 |  |
| 60-240 | 196 | 44% (37-51) | -0.91 | -1.91 | -375 |  |
| 240-375 | 112 | 43% (34-52) | -1.39 | -2.83 | -317 |  |
| 375-390 | 92 | 61% (51-70) | +2.86 | +1.71 | +157 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 138 | 46% (38-55) | -0.70 | -1.61 | -222 |  |
| -0.2 to 0 | 75 | 45% (35-57) | -0.58 | -2.27 | -170 |  |
| 0 to 0.2 | 99 | 45% (36-55) | -0.19 | -1.31 | -129 |  |
| > 0.2 | 146 | 48% (40-56) | -0.01 | -1.22 | -178 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 191 | 45% (38-52) | -0.75 | -2.02 | -387 |  |
| above VWAP | 267 | 48% (42-54) | -0.06 | -1.17 | -313 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.118] | 153 | 46% (38-54) | -0.29 | -1.19 | -182 |  |
| (0.118, 0.367] | 152 | 51% (43-58) | -0.23 | -1.42 | -216 |  |
| (0.367, 5.591] | 153 | 43% (36-51) | -0.53 | -1.97 | -302 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.142] | 149 | 52% (44-60) | +0.26 | -0.75 | -112 |  |
| (0.142, 0.461] | 148 | 43% (36-51) | -0.96 | -2.27 | -336 |  |
| (0.461, 4.846] | 149 | 48% (40-56) | +0.03 | -1.22 | -182 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.431] | 153 | 50% (42-58) | -0.17 | -1.45 | -222 |  |
| (-0.431, 0.384] | 152 | 47% (40-55) | -0.22 | -1.15 | -175 |  |
| (0.384, 9.926] | 153 | 42% (35-50) | -0.66 | -1.98 | -302 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 153 | 44% (36-52) | -1.01 | -2.07 | -317 |  |
| (0.0571, 0.133] | 152 | 49% (41-57) | +0.19 | -0.91 | -138 |  |
| (0.133, 0.924] | 153 | 47% (39-55) | -0.23 | -1.60 | -244 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.22] | 153 | 46% (38-54) | -0.16 | -1.05 | -160 |  |
| (0.22, 0.345] | 152 | 49% (42-57) | -0.38 | -1.68 | -256 |  |
| (0.345, 2.663] | 153 | 44% (37-52) | -0.51 | -1.85 | -283 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 153 | 48% (40-56) | -0.05 | -1.22 | -187 |  |
| (2.377, 3.303] | 152 | 55% (47-62) | +0.43 | -0.78 | -118 | ▲ |
| (3.303, 19.488] | 153 | 37% (30-45) | -1.43 | -2.57 | -394 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 153 | 48% (41-56) | -0.06 | -0.76 | -116 |  |
| (0.104, 0.167] | 152 | 48% (40-56) | -0.62 | -1.64 | -249 |  |
| (0.167, 0.76] | 153 | 43% (36-51) | -0.37 | -2.18 | -334 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.624] | 111 | 44% (35-53) | -0.99 | -1.76 | -195 |  |
| (-0.624, 0.651] | 110 | 58% (49-67) | +0.82 | +0.21 | +23 | ▲ |
| (0.651, 14.989] | 111 | 53% (44-62) | -0.37 | -1.10 | -122 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.532] | 113 | 50% (41-59) | -0.53 | -1.13 | -128 |  |
| (0.532, 0.855] | 113 | 55% (46-64) | -0.22 | -0.91 | -103 |  |
| (0.855, 3.799] | 113 | 50% (41-59) | +0.03 | -0.79 | -90 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.867] | 113 | 49% (40-58) | -0.90 | -1.49 | -168 |  |
| (0.867, 1.501] | 113 | 53% (44-62) | +0.08 | -0.59 | -67 |  |
| (1.501, 9.058] | 113 | 53% (44-62) | +0.10 | -0.76 | -86 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.382] | 113 | 49% (40-58) | -0.25 | -0.84 | -95 |  |
| (0.382, 0.614] | 113 | 57% (47-65) | -0.46 | -1.16 | -131 | ▲ |
| (0.614, 4.001] | 113 | 50% (41-59) | -0.01 | -0.84 | -95 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 197, stop 190, time_stop 54, eod 17

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 153 | 34% | 32% | 29% |
| (0.104, 0.167] | 152 | 44% | 47% | 5% |
| (0.167, 0.76] | 153 | 46% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
