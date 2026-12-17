# Scalp signal analysis (fixed exits)

_429 tagged trades, 55 trading days (2026-10-01 to 2026-12-17). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 429 | 41% (37-46) | +0.23 | -0.98 | -420 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 83 | +101 | +1.22 | 346 | -521 | -1.51 | -101 |
| skip first 30 min | 8 | -48 | -6.05 | 421 | -372 | -0.88 | +48 |
| skip when SPY is down on the day | 202 | -212 | -1.05 | 227 | -208 | -0.92 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 242 | -187 | -0.77 | +233 |
| skip when SPY fell over the last 15 min | 136 | -139 | -1.02 | 293 | -281 | -0.96 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 105 | -96 | -0.92 | 324 | -324 | -1.00 | +96 |
| skip stock not beating SPY over 15 min | 69 | -103 | -1.49 | 360 | -317 | -0.88 | +103 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 345 | -145 | -0.42 | +275 |
| skip volume spikes above 5x average | 86 | -189 | -2.20 | 343 | -231 | -0.67 | +189 |
| skip when the stop is inside normal noise (range > stop) | 75 | -41 | -0.54 | 354 | -379 | -1.07 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 78 | -4 | -0.06 | 351 | -415 | -1.18 | +4 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -391 | -2.37 | 264 | -29 | -0.11 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | +0.46 | -0.98 | -50 |  |
| 60-240 | 189 | 40% (33-47) | +0.04 | -0.97 | -184 |  |
| 240-375 | 106 | 31% (23-40) | -1.23 | -2.71 | -287 | ▼ |
| 375-390 | 83 | 57% (46-67) | +2.40 | +1.22 | +101 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 68 | 44% (33-56) | +0.65 | -1.15 | -78 |  |
| 0 to 0.2 | 92 | 40% (31-50) | +0.38 | -0.77 | -71 |  |
| > 0.2 | 135 | 43% (35-51) | +0.23 | -1.02 | -138 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 242 | 41% (35-48) | +0.38 | -0.77 | -187 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.119] | 143 | 41% (34-49) | +0.11 | -0.81 | -116 |  |
| (0.119, 0.367] | 143 | 41% (34-49) | +0.18 | -1.04 | -149 |  |
| (0.367, 5.591] | 143 | 41% (34-49) | +0.41 | -1.09 | -155 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 141 | 48% (40-56) | +0.93 | -0.11 | -15 |  |
| (0.143, 0.463] | 140 | 37% (30-45) | -0.07 | -1.43 | -201 |  |
| (0.463, 4.846] | 140 | 41% (33-49) | +0.14 | -1.11 | -156 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.463] | 143 | 43% (35-51) | +0.34 | -0.93 | -132 |  |
| (-0.463, 0.395] | 143 | 42% (34-50) | +0.31 | -0.71 | -102 |  |
| (0.395, 9.926] | 143 | 39% (32-47) | +0.05 | -1.30 | -186 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0582] | 143 | 40% (32-48) | -0.25 | -1.34 | -192 |  |
| (0.0582, 0.135] | 143 | 45% (37-53) | +0.57 | -0.58 | -83 |  |
| (0.135, 0.924] | 143 | 39% (32-47) | +0.38 | -1.02 | -145 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.224] | 143 | 45% (37-53) | +0.54 | -0.36 | -52 |  |
| (0.224, 0.351] | 143 | 39% (32-47) | -0.13 | -1.54 | -220 |  |
| (0.351, 2.663] | 143 | 40% (32-48) | +0.28 | -1.04 | -148 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.379] | 143 | 41% (33-49) | +0.28 | -0.93 | -133 |  |
| (2.379, 3.366] | 143 | 49% (41-57) | +1.07 | -0.16 | -23 |  |
| (3.366, 19.488] | 143 | 34% (27-42) | -0.66 | -1.84 | -263 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 143 | 46% (38-54) | +0.33 | -0.38 | -55 |  |
| (0.106, 0.171] | 143 | 39% (32-47) | +0.03 | -0.99 | -142 |  |
| (0.171, 0.76] | 143 | 38% (31-47) | +0.33 | -1.56 | -223 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.703] | 101 | 29% (21-38) | -1.42 | -2.17 | -219 | ▼ |
| (-0.703, 0.664] | 101 | 56% (47-66) | +1.97 | +1.34 | +135 | ▲ |
| (0.664, 14.989] | 101 | 44% (34-53) | +0.65 | -0.08 | -8 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 104 | 45% (36-55) | +0.18 | -0.43 | -45 |  |
| (0.556, 0.889] | 104 | 45% (36-55) | +0.69 | -0.00 | -0 |  |
| (0.889, 3.799] | 102 | 37% (28-47) | +0.13 | -0.70 | -71 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.891] | 104 | 44% (35-54) | +0.26 | -0.35 | -37 |  |
| (0.891, 1.593] | 103 | 45% (35-54) | +0.67 | -0.00 | -0 |  |
| (1.593, 9.058] | 103 | 39% (30-48) | +0.07 | -0.77 | -80 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.397] | 104 | 39% (31-49) | -0.13 | -0.70 | -73 |  |
| (0.397, 0.631] | 103 | 49% (39-58) | +0.85 | +0.13 | +14 |  |
| (0.631, 4.001] | 103 | 40% (31-49) | +0.28 | -0.55 | -57 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.20%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 211, target 116, time_stop 79, eod 23

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 143 | 38% | 18% | 38% |
| (0.106, 0.171] | 143 | 52% | 27% | 13% |
| (0.171, 0.76] | 143 | 57% | 36% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
