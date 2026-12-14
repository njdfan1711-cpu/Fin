# Scalp signal analysis (trail exits)

_403 tagged trades, 52 trading days (2026-10-01 to 2026-12-14). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 403 | 46% (41-51) | -0.41 | -1.65 | -666 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 321 | -780 | -2.43 | -114 |
| skip first 30 min | 6 | -29 | -4.84 | 397 | -637 | -1.61 | +29 |
| skip when SPY is down on the day | 181 | -377 | -2.08 | 222 | -289 | -1.30 | +377 |
| skip when SPY is below its VWAP | 169 | -361 | -2.13 | 234 | -306 | -1.31 | +361 |
| skip when SPY fell over the last 15 min | 130 | -218 | -1.68 | 273 | -448 | -1.64 | +218 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 99 | -140 | -1.41 | 304 | -527 | -1.73 | +140 |
| skip stock not beating SPY over 15 min | 63 | -138 | -2.19 | 340 | -528 | -1.55 | +138 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 319 | -400 | -1.25 | +267 |
| skip volume spikes above 5x average | 83 | -260 | -3.14 | 320 | -406 | -1.27 | +260 |
| skip when the stop is inside normal noise (range > stop) | 71 | -27 | -0.38 | 332 | -639 | -1.93 | +27 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 71 | -11 | -0.15 | 332 | -655 | -1.97 | +11 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 159 | -471 | -2.96 | 244 | -195 | -0.80 | +471 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 46 | 43% (30-58) | -0.99 | -2.46 | -113 |  |
| 60-240 | 171 | 42% (35-50) | -1.11 | -2.15 | -368 |  |
| 240-375 | 104 | 42% (33-52) | -1.38 | -2.87 | -299 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 44% (36-53) | -0.77 | -1.71 | -200 |  |
| -0.2 to 0 | 64 | 45% (34-57) | -0.92 | -2.77 | -177 |  |
| 0 to 0.2 | 91 | 44% (34-54) | -0.34 | -1.49 | -136 |  |
| > 0.2 | 131 | 49% (40-57) | +0.10 | -1.17 | -153 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 169 | 43% (36-51) | -0.80 | -2.13 | -361 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 135 | 45% (37-54) | -0.34 | -1.28 | -173 |  |
| (0.12, 0.368] | 134 | 52% (44-61) | -0.16 | -1.41 | -189 |  |
| (0.368, 5.591] | 134 | 40% (32-49) | -0.75 | -2.28 | -305 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.135] | 133 | 53% (44-61) | +0.32 | -0.69 | -91 |  |
| (0.135, 0.46] | 132 | 41% (33-49) | -1.10 | -2.55 | -337 |  |
| (0.46, 4.846] | 132 | 45% (37-54) | -0.30 | -1.58 | -209 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.482] | 135 | 47% (39-56) | -0.49 | -1.78 | -241 |  |
| (-0.482, 0.385] | 134 | 48% (39-56) | -0.12 | -1.17 | -156 |  |
| (0.385, 9.926] | 134 | 43% (34-51) | -0.64 | -2.01 | -269 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0572] | 135 | 43% (35-51) | -1.09 | -2.21 | -298 |  |
| (0.0572, 0.131] | 134 | 50% (42-58) | +0.21 | -0.93 | -124 |  |
| (0.131, 0.924] | 134 | 45% (37-53) | -0.36 | -1.82 | -244 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 135 | 46% (38-54) | -0.05 | -0.97 | -130 |  |
| (0.218, 0.35] | 134 | 49% (40-57) | -0.55 | -2.01 | -269 |  |
| (0.35, 2.663] | 134 | 43% (35-52) | -0.65 | -1.99 | -267 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 135 | 49% (41-57) | +0.10 | -1.13 | -153 |  |
| (2.381, 3.421] | 134 | 52% (44-61) | +0.08 | -1.19 | -159 |  |
| (3.421, 19.488] | 134 | 37% (29-45) | -1.43 | -2.64 | -354 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 136 | 47% (39-55) | -0.18 | -0.90 | -122 |  |
| (0.106, 0.171] | 133 | 48% (40-57) | -0.62 | -1.69 | -224 |  |
| (0.171, 0.76] | 134 | 43% (34-51) | -0.44 | -2.38 | -319 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.911] | 93 | 42% (32-52) | -1.37 | -2.12 | -197 |  |
| (-0.911, 0.638] | 92 | 58% (47-67) | +0.70 | +0.09 | +8 | ▲ |
| (0.638, 14.989] | 92 | 57% (46-66) | -0.05 | -0.78 | -72 | ▲ |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 95 | 48% (39-58) | -0.70 | -1.31 | -124 |  |
| (0.553, 0.894] | 94 | 57% (47-67) | -0.10 | -0.80 | -75 | ▲ |
| (0.894, 3.799] | 95 | 49% (40-59) | -0.12 | -0.93 | -88 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.921] | 95 | 51% (41-60) | -0.82 | -1.43 | -136 |  |
| (0.921, 1.621] | 94 | 52% (42-62) | -0.12 | -0.78 | -73 |  |
| (1.621, 9.058] | 95 | 53% (43-62) | +0.02 | -0.83 | -79 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.396] | 95 | 46% (37-56) | -0.70 | -1.27 | -121 |  |
| (0.396, 0.627] | 94 | 61% (51-70) | -0.14 | -0.86 | -81 | ▲ |
| (0.627, 4.001] | 95 | 48% (39-58) | -0.08 | -0.90 | -85 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 176, stop 168, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 136 | 35% | 33% | 28% |
| (0.106, 0.171] | 133 | 44% | 48% | 4% |
| (0.171, 0.76] | 134 | 46% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
