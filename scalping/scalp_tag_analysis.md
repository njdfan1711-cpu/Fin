# Scalp signal analysis (fixed exits)

_462 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 462 | 41% (37-45) | +0.16 | -1.01 | -465 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 95 | +107 | +1.13 | 367 | -573 | -1.56 | -107 |
| skip first 30 min | 12 | -74 | -6.15 | 450 | -391 | -0.87 | +74 |
| skip when SPY is down on the day | 217 | -227 | -1.04 | 245 | -238 | -0.97 | +227 |
| skip when SPY is below its VWAP | 195 | -250 | -1.28 | 267 | -215 | -0.81 | +250 |
| skip when SPY fell over the last 15 min | 142 | -147 | -1.03 | 320 | -318 | -0.99 | +147 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 113 | -86 | -0.76 | 349 | -379 | -1.09 | +86 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 388 | -351 | -0.90 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 89 | -291 | -3.27 | 373 | -174 | -0.47 | +291 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 373 | -258 | -0.69 | +207 |
| skip when the stop is inside normal noise (range > stop) | 78 | -32 | -0.41 | 384 | -433 | -1.13 | +32 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 86 | -13 | -0.15 | 376 | -453 | -1.20 | +13 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 173 | -371 | -2.14 | 289 | -94 | -0.33 | +371 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | +0.02 | -1.30 | -76 |  |
| 60-240 | 197 | 40% (33-47) | +0.00 | -0.99 | -196 |  |
| 240-375 | 112 | 31% (23-40) | -1.25 | -2.69 | -301 | ▼ |
| 375-390 | 95 | 56% (46-65) | +2.25 | +1.13 | +107 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 142 | 38% (30-46) | -0.12 | -1.02 | -144 |  |
| -0.2 to 0 | 75 | 44% (33-55) | +0.59 | -1.10 | -82 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 195 | 41% (34-48) | -0.03 | -1.28 | -250 |  |
| above VWAP | 267 | 41% (35-47) | +0.30 | -0.81 | -215 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 154 | 41% (33-49) | +0.02 | -0.87 | -134 |  |
| (0.12, 0.367] | 154 | 39% (32-47) | -0.15 | -1.33 | -204 |  |
| (0.367, 5.591] | 154 | 43% (35-51) | +0.62 | -0.82 | -126 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.145] | 150 | 47% (40-55) | +0.85 | -0.16 | -24 |  |
| (0.145, 0.462] | 150 | 37% (30-45) | -0.17 | -1.47 | -221 |  |
| (0.462, 4.846] | 150 | 41% (34-49) | +0.26 | -0.97 | -146 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.44] | 154 | 44% (36-51) | +0.52 | -0.71 | -109 |  |
| (-0.44, 0.373] | 154 | 40% (32-47) | -0.14 | -1.12 | -172 |  |
| (0.373, 9.926] | 154 | 40% (32-47) | +0.12 | -1.19 | -183 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.057] | 156 | 38% (31-46) | -0.38 | -1.42 | -222 |  |
| (0.057, 0.132] | 152 | 44% (36-52) | +0.42 | -0.68 | -104 |  |
| (0.132, 0.924] | 154 | 40% (33-48) | +0.46 | -0.91 | -140 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 154 | 44% (36-51) | +0.31 | -0.57 | -88 |  |
| (0.219, 0.345] | 154 | 40% (32-47) | -0.03 | -1.33 | -204 |  |
| (0.345, 2.663] | 154 | 40% (32-47) | +0.21 | -1.12 | -173 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 155 | 39% (32-47) | +0.10 | -1.07 | -166 |  |
| (2.377, 3.297] | 153 | 50% (42-58) | +1.16 | -0.04 | -6 | ▲ |
| (3.297, 19.488] | 154 | 34% (27-42) | -0.76 | -1.90 | -293 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 154 | 45% (38-53) | +0.25 | -0.45 | -69 |  |
| (0.104, 0.166] | 154 | 38% (30-46) | -0.15 | -1.12 | -173 |  |
| (0.166, 0.76] | 154 | 40% (32-47) | +0.38 | -1.45 | -223 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.559] | 112 | 31% (23-40) | -1.06 | -1.83 | -205 | ▼ |
| (-0.559, 0.634] | 112 | 52% (43-61) | +1.35 | +0.75 | +84 | ▲ |
| (0.634, 14.989] | 112 | 44% (35-53) | +0.59 | -0.14 | -15 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.53] | 115 | 43% (35-53) | -0.05 | -0.65 | -74 |  |
| (0.53, 0.846] | 114 | 42% (33-51) | +0.23 | -0.47 | -53 |  |
| (0.846, 3.799] | 114 | 40% (32-50) | +0.53 | -0.29 | -34 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.869] | 115 | 41% (32-50) | -0.13 | -0.73 | -84 |  |
| (0.869, 1.501] | 114 | 45% (36-54) | +0.55 | -0.11 | -12 |  |
| (1.501, 9.058] | 114 | 40% (32-50) | +0.29 | -0.57 | -65 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.381] | 115 | 40% (32-49) | -0.07 | -0.66 | -76 |  |
| (0.381, 0.613] | 114 | 45% (36-54) | +0.26 | -0.43 | -49 |  |
| (0.613, 4.001] | 114 | 41% (33-50) | +0.51 | -0.32 | -36 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 48% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 226, target 122, time_stop 87, eod 27

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 154 | 38% | 18% | 38% |
| (0.104, 0.166] | 154 | 53% | 26% | 14% |
| (0.166, 0.76] | 154 | 56% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
