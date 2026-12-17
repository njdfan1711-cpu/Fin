# Scalp signal analysis (trail exits)

_428 tagged trades, 55 trading days (2026-10-01 to 2026-12-17). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 428 | 46% (42-51) | -0.40 | -1.62 | -692 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 83 | +115 | +1.39 | 345 | -807 | -2.34 | -115 |
| skip first 30 min | 8 | -44 | -5.46 | 420 | -648 | -1.54 | +44 |
| skip when SPY is down on the day | 202 | -392 | -1.94 | 226 | -300 | -1.33 | +392 |
| skip when SPY is below its VWAP | 187 | -383 | -2.05 | 241 | -309 | -1.28 | +383 |
| skip when SPY fell over the last 15 min | 137 | -241 | -1.76 | 291 | -451 | -1.55 | +241 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 105 | -135 | -1.29 | 323 | -557 | -1.72 | +135 |
| skip stock not beating SPY over 15 min | 68 | -148 | -2.17 | 360 | -544 | -1.51 | +148 |
| skip afternoon entries (2:00-3:45 PM) | 84 | -267 | -3.17 | 344 | -425 | -1.24 | +267 |
| skip volume spikes above 5x average | 85 | -275 | -3.24 | 343 | -417 | -1.22 | +275 |
| skip when the stop is inside normal noise (range > stop) | 75 | -46 | -0.62 | 353 | -646 | -1.83 | +46 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 77 | -36 | -0.46 | 351 | -656 | -1.87 | +36 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 165 | -489 | -2.96 | 263 | -203 | -0.77 | +489 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 51 | 41% (29-55) | -1.30 | -2.74 | -140 |  |
| 60-240 | 188 | 44% (37-51) | -0.97 | -1.98 | -373 |  |
| 240-375 | 106 | 43% (34-53) | -1.30 | -2.78 | -294 |  |
| 375-390 | 83 | 60% (49-70) | +2.57 | +1.39 | +115 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 134 | 46% (38-55) | -0.68 | -1.60 | -215 |  |
| -0.2 to 0 | 68 | 46% (34-57) | -0.82 | -2.61 | -177 |  |
| 0 to 0.2 | 92 | 43% (34-54) | -0.40 | -1.55 | -143 |  |
| > 0.2 | 134 | 49% (41-58) | +0.08 | -1.17 | -157 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 187 | 44% (37-52) | -0.76 | -2.05 | -383 |  |
| above VWAP | 241 | 48% (42-54) | -0.13 | -1.28 | -309 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 143 | 47% (39-55) | -0.29 | -1.22 | -175 |  |
| (0.12, 0.368] | 142 | 51% (43-59) | -0.19 | -1.40 | -199 |  |
| (0.368, 5.591] | 143 | 41% (34-49) | -0.73 | -2.22 | -318 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 140 | 53% (45-61) | +0.23 | -0.82 | -114 |  |
| (0.145, 0.463] | 140 | 42% (34-50) | -0.99 | -2.35 | -328 |  |
| (0.463, 4.846] | 140 | 46% (38-55) | -0.21 | -1.47 | -205 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.465] | 143 | 48% (40-56) | -0.52 | -1.78 | -254 |  |
| (-0.465, 0.397] | 142 | 49% (41-57) | -0.03 | -1.05 | -149 |  |
| (0.397, 9.926] | 143 | 43% (35-51) | -0.67 | -2.02 | -288 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0584] | 144 | 43% (35-51) | -1.05 | -2.14 | -308 |  |
| (0.0584, 0.135] | 141 | 50% (42-58) | +0.29 | -0.87 | -123 |  |
| (0.135, 0.924] | 143 | 46% (38-54) | -0.44 | -1.83 | -261 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.225] | 143 | 47% (39-55) | -0.09 | -1.00 | -143 |  |
| (0.225, 0.351] | 142 | 49% (41-57) | -0.51 | -1.92 | -273 |  |
| (0.351, 2.663] | 143 | 44% (36-52) | -0.61 | -1.93 | -276 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.378] | 143 | 49% (41-57) | +0.13 | -1.09 | -156 |  |
| (2.378, 3.338] | 142 | 54% (45-62) | +0.11 | -1.13 | -160 |  |
| (3.338, 19.488] | 143 | 37% (30-45) | -1.45 | -2.63 | -376 | ▼ |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 143 | 49% (41-57) | -0.02 | -0.74 | -105 |  |
| (0.106, 0.171] | 142 | 49% (41-57) | -0.64 | -1.67 | -237 |  |
| (0.171, 0.76] | 143 | 42% (34-50) | -0.55 | -2.44 | -349 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.711] | 101 | 42% (32-51) | -1.40 | -2.14 | -216 |  |
| (-0.711, 0.669] | 100 | 62% (52-71) | +1.03 | +0.39 | +39 | ▲ |
| (0.669, 14.989] | 101 | 53% (44-63) | -0.35 | -1.08 | -109 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.557] | 103 | 51% (42-61) | -0.42 | -1.04 | -107 |  |
| (0.557, 0.889] | 104 | 57% (47-66) | -0.14 | -0.83 | -87 | ▲ |
| (0.889, 3.799] | 102 | 48% (39-58) | -0.34 | -1.17 | -119 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.165, 0.894] | 103 | 51% (42-61) | -0.73 | -1.34 | -138 |  |
| (0.894, 1.597] | 103 | 52% (43-62) | -0.08 | -0.75 | -78 |  |
| (1.597, 9.058] | 103 | 52% (43-62) | -0.10 | -0.95 | -98 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.398] | 103 | 49% (39-58) | -0.54 | -1.12 | -115 |  |
| (0.398, 0.635] | 103 | 59% (50-68) | -0.25 | -0.96 | -99 | ▲ |
| (0.635, 4.001] | 103 | 49% (39-58) | -0.12 | -0.96 | -99 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.17% | median worst: -0.15%
- Reached +0.175% at some point: 50% of trades
- Reached +0.35% at some point: 12% of trades
- Reached +0.5% at some point: 3% of trades
- Reached +0.75% at some point: 1% of trades
- Fell to -0.20% or worse at some point: 42%
- Exit mix: trail_stop 190, stop 178, time_stop 46, eod 14

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 143 | 34% | 34% | 28% |
| (0.106, 0.171] | 142 | 44% | 49% | 3% |
| (0.171, 0.76] | 143 | 47% | 50% | 1% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
