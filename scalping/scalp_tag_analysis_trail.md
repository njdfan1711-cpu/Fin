# Scalp signal analysis (trail exits)

_400 tagged trades, 52 trading days (2026-10-01 to 2026-12-14). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 400 | 46% (41-51) | -0.40 | -1.65 | -659 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 82 | +114 | +1.39 | 318 | -773 | -2.43 | -114 |
| skip first 30 min | 6 | -29 | -4.84 | 394 | -630 | -1.60 | +29 |
| skip when SPY is down on the day | 181 | -377 | -2.08 | 219 | -281 | -1.29 | +377 |
| skip when SPY is below its VWAP | 166 | -353 | -2.13 | 234 | -306 | -1.31 | +353 |
| skip when SPY fell over the last 15 min | 128 | -217 | -1.70 | 272 | -441 | -1.62 | +217 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 99 | -140 | -1.41 | 301 | -519 | -1.72 | +140 |
| skip stock not beating SPY over 15 min | 62 | -131 | -2.11 | 338 | -527 | -1.56 | +131 |
| skip afternoon entries (2:00-3:45 PM) | 83 | -272 | -3.28 | 317 | -386 | -1.22 | +272 |
| skip volume spikes above 5x average | 83 | -260 | -3.14 | 317 | -398 | -1.26 | +260 |
| skip when the stop is inside normal noise (range > stop) | 71 | -27 | -0.38 | 329 | -632 | -1.92 | +27 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 70 | -12 | -0.17 | 330 | -647 | -1.96 | +12 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -464 | -2.94 | 242 | -194 | -0.80 | +464 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 46 | 43% (30-58) | -0.99 | -2.46 | -113 |  |
| 60-240 | 169 | 43% (35-50) | -1.05 | -2.10 | -355 |  |
| 240-375 | 103 | 42% (33-51) | -1.46 | -2.96 | -304 |  |
| 375-390 | 82 | 60% (49-70) | +2.58 | +1.39 | +114 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 44% (36-53) | -0.77 | -1.71 | -200 |  |
| -0.2 to 0 | 64 | 45% (34-57) | -0.92 | -2.77 | -177 |  |
| 0 to 0.2 | 89 | 45% (35-55) | -0.22 | -1.38 | -123 |  |
| > 0.2 | 130 | 48% (40-57) | +0.05 | -1.22 | -159 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 166 | 43% (36-51) | -0.78 | -2.13 | -353 |  |
| above VWAP | 234 | 48% (42-54) | -0.14 | -1.31 | -306 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 134 | 45% (37-53) | -0.28 | -1.28 | -171 |  |
| (0.122, 0.37] | 133 | 53% (44-61) | -0.22 | -1.45 | -193 |  |
| (0.37, 5.591] | 133 | 41% (33-49) | -0.71 | -2.21 | -294 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 132 | 53% (45-61) | +0.33 | -0.73 | -96 |  |
| (0.143, 0.462] | 131 | 41% (33-50) | -1.05 | -2.45 | -321 |  |
| (0.462, 4.846] | 131 | 45% (37-54) | -0.33 | -1.62 | -212 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.495] | 134 | 48% (39-56) | -0.46 | -1.76 | -236 |  |
| (-0.495, 0.368] | 133 | 47% (38-55) | -0.21 | -1.27 | -168 |  |
| (0.368, 9.926] | 133 | 44% (35-52) | -0.54 | -1.91 | -254 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0578] | 134 | 43% (35-52) | -1.05 | -2.17 | -291 |  |
| (0.0578, 0.131] | 133 | 50% (41-58) | +0.16 | -0.99 | -131 |  |
| (0.131, 0.924] | 133 | 45% (37-54) | -0.32 | -1.78 | -237 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 134 | 46% (37-54) | -0.09 | -1.02 | -137 |  |
| (0.219, 0.351] | 133 | 49% (41-57) | -0.51 | -1.97 | -262 |  |
| (0.351, 2.663] | 133 | 44% (35-52) | -0.61 | -1.95 | -260 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 134 | 49% (40-57) | +0.05 | -1.18 | -159 |  |
| (2.381, 3.339] | 133 | 53% (44-61) | +0.11 | -1.17 | -156 |  |
| (3.339, 19.488] | 133 | 37% (29-45) | -1.37 | -2.59 | -344 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 135 | 47% (39-56) | -0.14 | -0.86 | -116 |  |
| (0.106, 0.171] | 132 | 48% (39-56) | -0.68 | -1.74 | -230 |  |
| (0.171, 0.76] | 133 | 43% (35-51) | -0.40 | -2.35 | -312 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 92 | 42% (33-53) | -1.32 | -2.07 | -191 |  |
| (-0.913, 0.624] | 91 | 58% (48-68) | +0.77 | +0.16 | +15 | ▲ |
| (0.624, 14.989] | 91 | 56% (46-66) | -0.12 | -0.85 | -77 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.553] | 94 | 49% (39-59) | -0.64 | -1.25 | -118 |  |
| (0.553, 0.894] | 93 | 57% (47-67) | -0.17 | -0.87 | -81 | ▲ |
| (0.894, 3.799] | 94 | 50% (40-60) | -0.06 | -0.86 | -81 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.93] | 94 | 52% (42-62) | -0.69 | -1.29 | -121 |  |
| (0.93, 1.621] | 93 | 52% (42-62) | -0.14 | -0.80 | -74 |  |
| (1.621, 9.058] | 94 | 52% (42-62) | -0.05 | -0.90 | -84 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 94 | 48% (38-58) | -0.61 | -1.18 | -111 |  |
| (0.4, 0.638] | 93 | 59% (49-69) | -0.24 | -0.97 | -90 | ▲ |
| (0.638, 4.001] | 94 | 49% (39-59) | -0.03 | -0.84 | -79 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.15%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 175, stop 166, time_stop 45, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 135 | 35% | 33% | 28% |
| (0.106, 0.171] | 132 | 44% | 48% | 4% |
| (0.171, 0.76] | 133 | 46% | 50% | 2% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
