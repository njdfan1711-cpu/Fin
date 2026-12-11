# Scalp signal analysis (fixed exits)

_391 tagged trades, 50 trading days (2026-10-01 to 2026-12-10). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 391 | 40% (35-45) | +0.12 | -1.14 | -447 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 81 | +89 | +1.10 | 310 | -536 | -1.73 | -89 |
| skip first 30 min | 5 | -27 | -5.42 | 386 | -420 | -1.09 | +27 |
| skip when SPY is down on the day | 181 | -236 | -1.30 | 210 | -211 | -1.01 | +236 |
| skip when SPY is below its VWAP | 163 | -237 | -1.45 | 228 | -210 | -0.92 | +237 |
| skip when SPY fell over the last 15 min | 123 | -133 | -1.08 | 268 | -314 | -1.17 | +133 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 97 | -131 | -1.35 | 294 | -316 | -1.07 | +131 |
| skip stock not beating SPY over 15 min | 61 | -103 | -1.70 | 330 | -343 | -1.04 | +103 |
| skip afternoon entries (2:00-3:45 PM) | 81 | -279 | -3.44 | 310 | -168 | -0.54 | +279 |
| skip volume spikes above 5x average | 80 | -182 | -2.28 | 311 | -265 | -0.85 | +182 |
| skip when the stop is inside normal noise (range > stop) | 67 | -34 | -0.51 | 324 | -412 | -1.27 | +34 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.73%) | 68 | -26 | -0.38 | 323 | -421 | -1.30 | +26 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -384 | -2.43 | 233 | -63 | -0.27 | +384 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 44 | 45% (32-60) | +1.07 | -0.44 | -20 |  |
| 60-240 | 165 | 38% (31-46) | -0.18 | -1.25 | -206 |  |
| 240-375 | 101 | 29% (21-38) | -1.56 | -3.08 | -311 | ▼ |
| 375-390 | 81 | 56% (45-66) | +2.29 | +1.10 | +89 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 117 | 37% (29-46) | -0.29 | -1.23 | -144 |  |
| -0.2 to 0 | 64 | 42% (31-54) | +0.42 | -1.44 | -92 |  |
| 0 to 0.2 | 89 | 42% (32-52) | +0.59 | -0.57 | -51 |  |
| > 0.2 | 121 | 41% (33-50) | +0.01 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 163 | 40% (33-48) | -0.10 | -1.45 | -237 |  |
| above VWAP | 228 | 40% (34-47) | +0.27 | -0.92 | -210 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.122] | 131 | 40% (32-48) | +0.01 | -1.00 | -131 |  |
| (0.122, 0.374] | 131 | 41% (33-50) | +0.14 | -1.12 | -147 |  |
| (0.374, 5.591] | 129 | 40% (32-48) | +0.21 | -1.31 | -169 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.144] | 129 | 48% (40-57) | +1.00 | -0.07 | -9 |  |
| (0.144, 0.464] | 128 | 36% (28-45) | -0.24 | -1.67 | -214 |  |
| (0.464, 4.846] | 129 | 38% (30-47) | -0.23 | -1.52 | -197 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.537] | 131 | 42% (34-51) | +0.22 | -1.06 | -139 |  |
| (-0.537, 0.364] | 130 | 37% (29-45) | -0.13 | -1.23 | -160 |  |
| (0.364, 9.926] | 130 | 42% (33-50) | +0.26 | -1.14 | -148 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.057] | 131 | 39% (31-47) | -0.37 | -1.51 | -197 |  |
| (0.057, 0.131] | 130 | 43% (35-52) | +0.37 | -0.80 | -103 |  |
| (0.131, 0.924] | 130 | 38% (31-47) | +0.35 | -1.12 | -146 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 131 | 43% (35-51) | +0.33 | -0.61 | -80 |  |
| (0.219, 0.352] | 130 | 38% (31-47) | -0.13 | -1.67 | -218 |  |
| (0.352, 2.663] | 130 | 39% (31-48) | +0.15 | -1.15 | -149 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.38] | 131 | 38% (30-47) | +0.01 | -1.24 | -162 |  |
| (2.38, 3.333] | 130 | 47% (39-55) | +0.98 | -0.32 | -42 |  |
| (3.333, 19.488] | 130 | 35% (28-44) | -0.64 | -1.87 | -243 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 131 | 44% (36-53) | +0.28 | -0.44 | -57 |  |
| (0.106, 0.169] | 130 | 38% (31-47) | -0.13 | -1.21 | -158 |  |
| (0.169, 0.76] | 130 | 38% (30-46) | +0.20 | -1.78 | -232 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.913] | 89 | 29% (21-39) | -1.26 | -2.02 | -179 | ▼ |
| (-0.913, 0.638] | 88 | 51% (41-61) | +1.44 | +0.83 | +73 | ▲ |
| (0.638, 14.989] | 88 | 44% (34-55) | +0.60 | -0.13 | -12 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 91 | 42% (32-52) | -0.03 | -0.64 | -59 |  |
| (0.551, 0.889] | 91 | 44% (34-54) | +0.38 | -0.33 | -30 |  |
| (0.889, 3.799] | 90 | 38% (28-48) | +0.21 | -0.60 | -54 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.93] | 91 | 44% (34-54) | +0.35 | -0.26 | -23 |  |
| (0.93, 1.67] | 90 | 41% (32-51) | +0.24 | -0.44 | -39 |  |
| (1.67, 9.058] | 91 | 38% (29-49) | -0.04 | -0.88 | -81 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 91 | 37% (28-48) | -0.33 | -0.90 | -82 |  |
| (0.408, 0.644] | 90 | 47% (37-57) | +0.68 | -0.06 | -5 |  |
| (0.644, 4.001] | 91 | 40% (30-50) | +0.20 | -0.62 | -56 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 195, target 103, time_stop 71, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 131 | 39% | 18% | 37% |
| (0.106, 0.169] | 130 | 54% | 26% | 12% |
| (0.169, 0.76] | 130 | 57% | 35% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
