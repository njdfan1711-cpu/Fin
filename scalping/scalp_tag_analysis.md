# Scalp signal analysis (fixed exits)

_469 tagged trades, 64 trading days (2026-10-01 to 2026-12-31). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 469 | 41% (37-46) | +0.21 | -0.95 | -448 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 99 | +119 | +1.20 | 370 | -566 | -1.53 | -119 |
| skip first 30 min | 12 | -74 | -6.15 | 457 | -374 | -0.82 | +74 |
| skip when SPY is down on the day | 224 | -209 | -0.93 | 245 | -238 | -0.97 | +209 |
| skip when SPY is below its VWAP | 195 | -250 | -1.28 | 274 | -198 | -0.72 | +250 |
| skip when SPY fell over the last 15 min | 146 | -136 | -0.93 | 323 | -312 | -0.97 | +136 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 114 | -77 | -0.67 | 355 | -371 | -1.05 | +77 |
| skip stock not beating SPY over 15 min | 75 | -105 | -1.40 | 394 | -343 | -0.87 | +105 |
| skip afternoon entries (2:00-3:45 PM) | 92 | -285 | -3.10 | 377 | -163 | -0.43 | +285 |
| skip volume spikes above 5x average | 89 | -207 | -2.33 | 380 | -240 | -0.63 | +207 |
| skip when the stop is inside normal noise (range > stop) | 80 | -40 | -0.51 | 389 | -407 | -1.05 | +40 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.71%) | 88 | -5 | -0.05 | 381 | -443 | -1.16 | +5 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 177 | -371 | -2.10 | 292 | -76 | -0.26 | +371 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 58 | 40% (28-53) | +0.02 | -1.30 | -76 |  |
| 60-240 | 197 | 40% (33-47) | +0.00 | -0.99 | -196 |  |
| 240-375 | 115 | 33% (25-42) | -1.13 | -2.56 | -295 |  |
| 375-390 | 99 | 56% (46-65) | +2.31 | +1.20 | +119 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 149 | 40% (32-48) | +0.05 | -0.85 | -127 |  |
| -0.2 to 0 | 75 | 44% (33-55) | +0.59 | -1.10 | -82 |  |
| 0 to 0.2 | 99 | 41% (32-51) | +0.44 | -0.67 | -67 |  |
| > 0.2 | 146 | 42% (34-50) | +0.03 | -1.18 | -172 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 195 | 41% (34-48) | -0.03 | -1.28 | -250 |  |
| above VWAP | 274 | 42% (36-48) | +0.39 | -0.72 | -198 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.12] | 157 | 41% (33-49) | +0.01 | -0.88 | -139 |  |
| (0.12, 0.367] | 156 | 41% (34-49) | +0.06 | -1.12 | -174 |  |
| (0.367, 5.591] | 156 | 42% (35-50) | +0.57 | -0.86 | -135 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 153 | 48% (40-56) | +0.93 | -0.08 | -12 |  |
| (0.143, 0.462] | 152 | 38% (30-45) | -0.15 | -1.44 | -219 |  |
| (0.462, 4.846] | 152 | 42% (35-50) | +0.30 | -0.94 | -143 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.469] | 157 | 44% (36-52) | +0.48 | -0.75 | -118 |  |
| (-0.469, 0.364] | 156 | 40% (32-48) | -0.05 | -1.02 | -160 |  |
| (0.364, 9.926] | 156 | 40% (33-48) | +0.21 | -1.09 | -170 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0561] | 157 | 39% (32-47) | -0.37 | -1.42 | -223 |  |
| (0.0561, 0.131] | 156 | 45% (37-53) | +0.54 | -0.56 | -88 |  |
| (0.131, 0.924] | 156 | 40% (33-48) | +0.48 | -0.88 | -138 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.221] | 157 | 44% (36-52) | +0.32 | -0.57 | -90 |  |
| (0.221, 0.349] | 156 | 39% (32-47) | -0.10 | -1.39 | -217 |  |
| (0.349, 2.663] | 156 | 41% (34-49) | +0.42 | -0.90 | -141 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.377] | 158 | 39% (32-47) | +0.08 | -1.09 | -172 |  |
| (2.377, 3.291] | 155 | 50% (43-58) | +1.19 | -0.02 | -2 | ▲ |
| (3.291, 19.488] | 156 | 35% (28-42) | -0.62 | -1.75 | -274 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.104] | 157 | 46% (39-54) | +0.31 | -0.40 | -62 |  |
| (0.104, 0.166] | 156 | 38% (31-46) | -0.12 | -1.12 | -174 |  |
| (0.166, 0.76] | 156 | 40% (32-48) | +0.44 | -1.35 | -211 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.628] | 115 | 33% (25-42) | -0.81 | -1.59 | -183 |  |
| (-0.628, 0.632] | 114 | 51% (42-60) | +1.27 | +0.67 | +76 | ▲ |
| (0.632, 14.989] | 114 | 45% (36-54) | +0.63 | -0.11 | -12 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.529] | 117 | 44% (36-53) | +0.00 | -0.61 | -72 |  |
| (0.529, 0.852] | 116 | 43% (34-52) | +0.35 | -0.34 | -40 |  |
| (0.852, 3.799] | 117 | 40% (32-49) | +0.55 | -0.28 | -33 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.0098, 0.88] | 117 | 42% (33-51) | +0.00 | -0.59 | -70 |  |
| (0.88, 1.568] | 116 | 44% (35-53) | +0.48 | -0.18 | -21 |  |
| (1.568, 9.058] | 117 | 42% (33-51) | +0.41 | -0.46 | -54 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.383] | 117 | 40% (32-49) | -0.09 | -0.67 | -79 |  |
| (0.383, 0.615] | 116 | 47% (38-56) | +0.45 | -0.26 | -30 |  |
| (0.615, 4.001] | 117 | 41% (33-50) | +0.54 | -0.30 | -35 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.19%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 49%
- Exit mix: stop 227, target 124, time_stop 90, eod 28

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.104] | 157 | 37% | 17% | 39% |
| (0.104, 0.166] | 156 | 53% | 26% | 13% |
| (0.166, 0.76] | 156 | 55% | 36% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
