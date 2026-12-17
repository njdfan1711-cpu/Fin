# Scalp signal analysis (fixed exits)

_428 tagged trades, 55 trading days (2026-10-01 to 2026-12-17). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 428 | 41% (37-46) | +0.21 | -1.00 | -430 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 83 | +101 | +1.22 | 345 | -531 | -1.54 | -101 |
| skip first 30 min | 8 | -48 | -6.05 | 420 | -382 | -0.91 | +48 |
| skip when SPY is down on the day | 202 | -212 | -1.05 | 226 | -218 | -0.97 | +212 |
| skip when SPY is below its VWAP | 187 | -233 | -1.25 | 241 | -197 | -0.82 | +233 |
| skip when SPY fell over the last 15 min | 136 | -139 | -1.02 | 292 | -291 | -1.00 | +139 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 105 | -96 | -0.92 | 323 | -334 | -1.03 | +96 |
| skip stock not beating SPY over 15 min | 68 | -113 | -1.65 | 360 | -317 | -0.88 | +113 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -275 | -3.27 | 344 | -155 | -0.45 | +275 |
| skip volume spikes above 5x average | 85 | -199 | -2.34 | 343 | -231 | -0.67 | +199 |
| skip when the stop is inside normal noise (range > stop) | 75 | -41 | -0.54 | 353 | -389 | -1.10 | +41 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 77 | -14 | -0.18 | 351 | -416 | -1.18 | +14 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -391 | -2.37 | 263 | -39 | -0.15 | +391 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | +0.46 | -0.98 | -50 |  |
| 60-240 | 188 | 40% (33-47) | -0.01 | -1.03 | -194 |  |
| 240-375 | 106 | 31% (23-40) | -1.23 | -2.71 | -287 | ▼ |
| 375-390 | 83 | 57% (46-67) | +2.40 | +1.22 | +101 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 39% (31-47) | -0.08 | -1.00 | -134 |  |
| -0.2 to 0 | 68 | 44% (33-56) | +0.65 | -1.15 | -78 |  |
| 0 to 0.2 | 92 | 40% (31-50) | +0.38 | -0.77 | -71 |  |
| > 0.2 | 134 | 43% (34-51) | +0.15 | -1.10 | -148 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 41% (34-48) | +0.04 | -1.25 | -233 |  |
| above VWAP | 241 | 41% (35-47) | +0.34 | -0.82 | -197 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 143 | 41% (33-49) | -0.00 | -0.93 | -133 |  |
| (0.12, 0.368] | 142 | 42% (34-50) | +0.22 | -1.00 | -142 |  |
| (0.368, 5.591] | 143 | 41% (34-49) | +0.41 | -1.09 | -155 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 140 | 48% (40-56) | +0.86 | -0.18 | -25 |  |
| (0.145, 0.463] | 140 | 37% (30-45) | -0.07 | -1.43 | -201 |  |
| (0.463, 4.846] | 140 | 41% (33-49) | +0.14 | -1.11 | -156 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.465] | 143 | 43% (35-51) | +0.34 | -0.93 | -132 |  |
| (-0.465, 0.397] | 142 | 42% (34-50) | +0.24 | -0.79 | -112 |  |
| (0.397, 9.926] | 143 | 39% (32-47) | +0.05 | -1.30 | -186 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 144 | 39% (31-47) | -0.35 | -1.43 | -206 |  |
| (0.0584, 0.135] | 141 | 45% (37-54) | +0.60 | -0.56 | -79 |  |
| (0.135, 0.924] | 143 | 39% (32-47) | +0.38 | -1.02 | -145 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 143 | 45% (37-53) | +0.53 | -0.37 | -53 |  |
| (0.225, 0.351] | 142 | 39% (31-47) | -0.20 | -1.61 | -229 |  |
| (0.351, 2.663] | 143 | 40% (32-48) | +0.28 | -1.04 | -148 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 143 | 41% (33-49) | +0.28 | -0.93 | -133 |  |
| (2.378, 3.338] | 142 | 49% (41-57) | +1.01 | -0.23 | -33 |  |
| (3.338, 19.488] | 143 | 34% (27-42) | -0.66 | -1.84 | -264 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 143 | 46% (38-54) | +0.29 | -0.43 | -61 |  |
| (0.106, 0.171] | 142 | 39% (31-47) | +0.00 | -1.03 | -146 |  |
| (0.171, 0.76] | 143 | 38% (31-47) | +0.33 | -1.56 | -223 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.711] | 101 | 29% (21-38) | -1.42 | -2.17 | -219 | ▼ |
| (-0.711, 0.669] | 100 | 56% (46-65) | +1.88 | +1.25 | +125 | ▲ |
| (0.669, 14.989] | 101 | 44% (34-53) | +0.65 | -0.08 | -8 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.557] | 103 | 45% (35-54) | +0.08 | -0.54 | -55 |  |
| (0.557, 0.889] | 104 | 45% (36-55) | +0.69 | -0.00 | -0 |  |
| (0.889, 3.799] | 102 | 37% (28-47) | +0.13 | -0.70 | -71 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.894] | 103 | 44% (35-53) | +0.16 | -0.45 | -47 |  |
| (0.894, 1.597] | 103 | 45% (35-54) | +0.67 | -0.00 | -0 |  |
| (1.597, 9.058] | 103 | 39% (30-48) | +0.07 | -0.77 | -80 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 103 | 39% (30-48) | -0.23 | -0.81 | -83 |  |
| (0.398, 0.635] | 103 | 49% (39-58) | +0.85 | +0.13 | +14 |  |
| (0.635, 4.001] | 103 | 40% (31-49) | +0.28 | -0.55 | -57 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.20%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 27% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 211, target 115, time_stop 79, eod 23

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 143 | 38% | 17% | 39% |
| (0.106, 0.171] | 142 | 53% | 27% | 12% |
| (0.171, 0.76] | 143 | 57% | 36% | 4% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
