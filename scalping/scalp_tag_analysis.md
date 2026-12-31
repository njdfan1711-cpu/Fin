# Scalp signal analysis (fixed exits)

_463 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 463 | 41% (37-46) | +0.17 | -1.00 | -462 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 95 | +107 | +1.13 | 368 | -570 | -1.55 | -107 |
| skip first 30 min | 12 | -74 | -6.15 | 451 | -388 | -0.86 | +74 |
| skip when SPY is down on the day | 218 | -224 | -1.03 | 245 | -238 | -0.97 | +224 |
| skip when SPY is below its VWAP | 195 | -250 | -1.28 | 268 | -212 | -0.79 | +250 |
| skip when SPY fell over the last 15 min | 142 | -147 | -1.03 | 321 | -315 | -0.98 | +147 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 113 | -86 | -0.76 | 350 | -376 | -1.07 | +86 |
| skip stock not beating SPY over 15 min | 74 | -114 | -1.54 | 389 | -348 | -0.90 | +114 |
| skip afternoon entries (2:00-3:45 PM) | 90 | -288 | -3.20 | 373 | -174 | -0.47 | +288 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 374 | -255 | -0.68 | +207 |
| skip when the stop is inside normal noise (range > stop) | 78 | -32 | -0.41 | 385 | -430 | -1.12 | +32 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 86 | -13 | -0.15 | 377 | -450 | -1.19 | +13 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 174 | -368 | -2.11 | 289 | -94 | -0.33 | +368 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | +0.02 | -1.30 | -76 |  |
| 60-240 | 197 | 40% (33-47) | +0.00 | -0.99 | -196 |  |
| 240-375 | 113 | 32% (24-41) | -1.20 | -2.64 | -298 | ▼ |
| 375-390 | 95 | 56% (46-65) | +2.25 | +1.13 | +107 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 143 | 38% (31-47) | -0.09 | -0.99 | -142 |  |
| -0.2 to 0 | 75 | 44% (33-55) | +0.59 | -1.10 | -82 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 195 | 41% (34-48) | -0.03 | -1.28 | -250 |  |
| above VWAP | 268 | 41% (36-47) | +0.32 | -0.79 | -212 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 155 | 41% (33-49) | -0.02 | -0.91 | -142 |  |
| (0.12, 0.367] | 154 | 40% (32-47) | -0.08 | -1.26 | -194 |  |
| (0.367, 5.591] | 154 | 43% (35-51) | +0.62 | -0.82 | -126 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.146] | 151 | 47% (39-55) | +0.81 | -0.21 | -31 |  |
| (0.146, 0.462] | 150 | 38% (31-46) | -0.11 | -1.41 | -211 |  |
| (0.462, 4.846] | 150 | 41% (34-49) | +0.26 | -0.97 | -146 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.447] | 155 | 44% (36-52) | +0.54 | -0.69 | -106 |  |
| (-0.447, 0.368] | 154 | 40% (32-47) | -0.14 | -1.12 | -172 |  |
| (0.368, 9.926] | 154 | 40% (32-47) | +0.12 | -1.19 | -183 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.057] | 157 | 39% (32-47) | -0.35 | -1.39 | -219 |  |
| (0.057, 0.131] | 152 | 44% (36-52) | +0.42 | -0.68 | -104 |  |
| (0.131, 0.924] | 154 | 40% (33-48) | +0.46 | -0.91 | -140 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.218] | 155 | 44% (36-52) | +0.33 | -0.55 | -85 |  |
| (0.218, 0.345] | 154 | 40% (32-47) | -0.03 | -1.33 | -204 |  |
| (0.345, 2.663] | 154 | 40% (32-47) | +0.21 | -1.12 | -173 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 156 | 40% (32-48) | +0.12 | -1.05 | -163 |  |
| (2.377, 3.291] | 153 | 50% (42-58) | +1.16 | -0.04 | -6 | ▲ |
| (3.291, 19.488] | 154 | 34% (27-42) | -0.76 | -1.90 | -293 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 155 | 46% (38-54) | +0.28 | -0.42 | -66 |  |
| (0.104, 0.166] | 154 | 38% (30-46) | -0.15 | -1.12 | -173 |  |
| (0.166, 0.76] | 154 | 40% (32-47) | +0.38 | -1.45 | -223 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.618] | 113 | 32% (24-41) | -1.02 | -1.79 | -202 | ▼ |
| (-0.618, 0.632] | 112 | 52% (43-61) | +1.35 | +0.75 | +84 | ▲ |
| (0.632, 14.989] | 112 | 44% (35-53) | +0.59 | -0.14 | -15 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.529] | 115 | 43% (35-53) | -0.05 | -0.65 | -75 |  |
| (0.529, 0.845] | 114 | 42% (33-51) | +0.17 | -0.52 | -60 |  |
| (0.845, 3.799] | 115 | 41% (32-50) | +0.61 | -0.21 | -24 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.872] | 115 | 41% (32-50) | -0.13 | -0.73 | -84 |  |
| (0.872, 1.502] | 114 | 45% (36-54) | +0.55 | -0.11 | -12 |  |
| (1.502, 9.058] | 115 | 41% (32-50) | +0.32 | -0.54 | -62 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.381] | 115 | 40% (32-49) | -0.07 | -0.66 | -76 |  |
| (0.381, 0.609] | 114 | 46% (37-55) | +0.35 | -0.35 | -40 |  |
| (0.609, 4.001] | 115 | 41% (32-50) | +0.46 | -0.37 | -43 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 226, target 122, time_stop 88, eod 27

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 155 | 37% | 17% | 38% |
| (0.104, 0.166] | 154 | 53% | 26% | 14% |
| (0.166, 0.76] | 154 | 56% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
