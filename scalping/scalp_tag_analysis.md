# Scalp signal analysis (fixed exits)

_427 tagged trades, 54 trading days (2026-10-01 to 2026-12-16). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 427 | 41% (37-46) | +0.22 | -0.99 | -423 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 83 | +101 | +1.22 | 344 | -524 | -1.52 | -101 |
| skip first 30 min | 8 | -48 | -6.05 | 419 | -375 | -0.90 | +48 |
| skip when SPY is down on the day | 202 | -212 | -1.05 | 225 | -212 | -0.94 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 240 | -190 | -0.79 | +233 |
| skip when SPY fell over the last 15 min | 136 | -139 | -1.02 | 291 | -284 | -0.98 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 105 | -97 | -0.92 | 322 | -327 | -1.01 | +97 |
| skip stock not beating SPY over 15 min | 68 | -113 | -1.65 | 359 | -311 | -0.87 | +113 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 343 | -149 | -0.43 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 342 | -224 | -0.66 | +199 |
| skip when the stop is inside normal noise (range > stop) | 75 | -41 | -0.54 | 352 | -383 | -1.09 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 77 | -14 | -0.18 | 350 | -409 | -1.17 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -391 | -2.37 | 262 | -32 | -0.12 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | +0.46 | -0.98 | -50 |  |
| 60-240 | 187 | 40% (33-47) | +0.02 | -1.00 | -187 |  |
| 240-375 | 106 | 31% (23-40) | -1.23 | -2.71 | -287 | ▼ |
| 375-390 | 83 | 57% (46-67) | +2.40 | +1.22 | +101 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 68 | 44% (33-56) | +0.65 | -1.15 | -78 |  |
| 0 to 0.2 | 92 | 40% (31-50) | +0.38 | -0.77 | -71 |  |
| > 0.2 | 133 | 43% (35-51) | +0.20 | -1.06 | -141 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 240 | 41% (35-48) | +0.37 | -0.79 | -190 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 143 | 41% (33-49) | -0.00 | -0.93 | -133 |  |
| (0.12, 0.368] | 142 | 42% (34-50) | +0.27 | -0.94 | -134 |  |
| (0.368, 5.591] | 142 | 41% (33-49) | +0.40 | -1.10 | -156 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 140 | 48% (40-56) | +0.86 | -0.18 | -25 |  |
| (0.144, 0.463] | 139 | 37% (30-46) | -0.03 | -1.39 | -193 |  |
| (0.463, 4.846] | 140 | 41% (33-49) | +0.14 | -1.12 | -157 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.467] | 143 | 43% (35-51) | +0.34 | -0.93 | -132 |  |
| (-0.467, 0.394] | 142 | 42% (34-50) | +0.24 | -0.79 | -112 |  |
| (0.394, 9.926] | 142 | 39% (32-48) | +0.09 | -1.26 | -179 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 144 | 39% (31-47) | -0.35 | -1.43 | -206 |  |
| (0.0584, 0.134] | 141 | 45% (37-54) | +0.60 | -0.56 | -79 |  |
| (0.134, 0.924] | 142 | 39% (32-48) | +0.42 | -0.98 | -139 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 143 | 45% (37-53) | +0.53 | -0.37 | -53 |  |
| (0.225, 0.352] | 142 | 39% (32-48) | -0.08 | -1.50 | -213 |  |
| (0.352, 2.663] | 142 | 39% (32-48) | +0.21 | -1.11 | -158 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 143 | 41% (33-49) | +0.28 | -0.93 | -133 |  |
| (2.377, 3.335] | 142 | 49% (41-57) | +1.01 | -0.23 | -33 |  |
| (3.335, 19.488] | 142 | 35% (27-43) | -0.63 | -1.81 | -257 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 143 | 46% (38-54) | +0.29 | -0.43 | -61 |  |
| (0.106, 0.171] | 142 | 39% (32-48) | +0.11 | -0.92 | -131 |  |
| (0.171, 0.76] | 142 | 38% (30-46) | +0.27 | -1.63 | -231 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.72] | 101 | 29% (21-38) | -1.42 | -2.17 | -219 | ▼ |
| (-0.72, 0.658] | 100 | 56% (46-65) | +1.88 | +1.25 | +125 | ▲ |
| (0.658, 14.989] | 100 | 44% (35-54) | +0.72 | -0.01 | -1 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.556] | 103 | 45% (35-54) | +0.08 | -0.54 | -55 |  |
| (0.556, 0.889] | 103 | 46% (36-55) | +0.75 | +0.06 | +6 |  |
| (0.889, 3.799] | 102 | 37% (28-47) | +0.13 | -0.70 | -71 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.903] | 103 | 45% (35-54) | +0.32 | -0.30 | -31 |  |
| (0.903, 1.601] | 102 | 44% (35-54) | +0.58 | -0.09 | -9 |  |
| (1.601, 9.058] | 103 | 39% (30-48) | +0.07 | -0.77 | -80 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.4] | 103 | 40% (31-49) | -0.16 | -0.74 | -76 |  |
| (0.4, 0.639] | 102 | 48% (39-58) | +0.85 | +0.13 | +13 |  |
| (0.639, 4.001] | 103 | 40% (31-49) | +0.28 | -0.55 | -57 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.20%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 210, target 115, time_stop 79, eod 23

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 143 | 38% | 17% | 39% |
| (0.106, 0.171] | 142 | 52% | 28% | 12% |
| (0.171, 0.76] | 142 | 57% | 35% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
