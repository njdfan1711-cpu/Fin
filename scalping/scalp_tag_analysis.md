# Scalp signal analysis (fixed exits)

_387 tagged trades, 50 trading days (2026-10-01 to 2026-12-10). Costs: measured median spread per symbol (flat 2c fallback)._

**Hypotheses, not findings.** Many features are tested on a small sample from a few days of one market regime, and trades cluster in time and in a few symbols. ▲/▼ mean the win-rate interval excludes the baseline. Do not retune thresholds from this yet.

## Baseline
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| all trades | 387 | 40% (35-45) | +0.09 | -1.17 | -453 |  |

## What-if filters (judged by what they would have removed)

A rule helps when the *removed* trades have a clearly negative average net and the total net of the kept trades improves.

| rule | removed | removed total net | removed avg net | kept | kept total net | kept avg net | change in total net |
|---|--:|--:|--:|--:|--:|--:|--:|
| skip first 15 min and last 15 min | 79 | +70 | +0.88 | 308 | -522 | -1.70 | -70 |
| skip first 30 min | 5 | -27 | -5.42 | 382 | -426 | -1.11 | +27 |
| skip when SPY is down on the day | 178 | -232 | -1.30 | 209 | -221 | -1.06 | +232 |
| skip when SPY is below its VWAP | 161 | -224 | -1.39 | 226 | -229 | -1.01 | +224 |
| skip when SPY fell over the last 15 min | 122 | -127 | -1.04 | 265 | -326 | -1.23 | +127 |
| skip over-extended (30-min run in top quarter, > 0.56%) | 96 | -140 | -1.45 | 291 | -313 | -1.08 | +140 |
| skip stock not beating SPY over 15 min | 60 | -97 | -1.62 | 327 | -355 | -1.09 | +97 |
| skip afternoon entries (2:00-3:45 PM) | 80 | -272 | -3.39 | 307 | -181 | -0.59 | +272 |
| skip volume spikes above 5x average | 79 | -176 | -2.23 | 308 | -277 | -0.90 | +176 |
| skip when the stop is inside normal noise (range > stop) | 64 | -31 | -0.48 | 323 | -422 | -1.31 | +31 |
| skip entries after a big burst (10-min bounce in top quarter, > 0.72%) | 67 | -26 | -0.39 | 320 | -427 | -1.33 | +26 |
| trade only tight spreads (<= 0.03%) -- unmeasured symbols kept | 158 | -384 | -2.43 | 229 | -69 | -0.30 | +384 |

## Results by market condition

### Minutes since the open
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| 15-60 | 43 | 47% (33-61) | +1.23 | -0.32 | -14 |  |
| 60-240 | 165 | 38% (31-46) | -0.18 | -1.25 | -206 |  |
| 240-375 | 100 | 29% (21-39) | -1.51 | -3.03 | -303 | ▼ |
| 375-390 | 79 | 54% (43-65) | +2.09 | +0.88 | +70 | ▲ |

### SPY return since the open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| < -0.2 | 115 | 37% (29-47) | -0.20 | -1.14 | -131 |  |
| -0.2 to 0 | 63 | 41% (30-54) | +0.26 | -1.61 | -101 |  |
| 0 to 0.2 | 88 | 41% (31-51) | +0.48 | -0.69 | -60 |  |
| > 0.2 | 121 | 41% (33-50) | +0.01 | -1.33 | -160 |  |

### SPY vs its VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| below VWAP | 161 | 40% (33-48) | -0.03 | -1.39 | -224 |  |
| above VWAP | 226 | 40% (34-46) | +0.18 | -1.01 | -229 |  |

### Stock minus SPY, last 15 min (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.536, 0.123] | 129 | 40% (32-48) | -0.03 | -1.04 | -135 |  |
| (0.123, 0.372] | 129 | 40% (32-49) | +0.03 | -1.22 | -157 |  |
| (0.372, 5.591] | 129 | 40% (32-49) | +0.28 | -1.25 | -161 |  |

### Stock move over the last 30 min (%) -- how extended
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.958, 0.143] | 128 | 48% (40-57) | +1.05 | -0.02 | -3 |  |
| (0.143, 0.462] | 127 | 36% (28-45) | -0.19 | -1.62 | -206 |  |
| (0.462, 4.846] | 127 | 37% (29-46) | -0.40 | -1.70 | -216 |  |

### Stock move since its day open (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-7.547000000000001, -0.543] | 129 | 42% (34-50) | +0.20 | -1.08 | -139 |  |
| (-0.543, 0.364] | 129 | 37% (29-46) | -0.10 | -1.21 | -156 |  |
| (0.364, 9.926] | 129 | 41% (33-50) | +0.18 | -1.22 | -158 |  |

### Entry distance above VWAP (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-0.0009, 0.0571] | 129 | 39% (31-47) | -0.41 | -1.56 | -201 |  |
| (0.0571, 0.129] | 129 | 43% (34-51) | +0.30 | -0.86 | -111 |  |
| (0.129, 0.924] | 129 | 39% (31-47) | +0.40 | -1.09 | -140 |  |

### 3-minute momentum at entry (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.149, 0.219] | 129 | 43% (34-51) | +0.30 | -0.64 | -82 |  |
| (0.219, 0.351] | 129 | 39% (31-47) | -0.09 | -1.58 | -204 |  |
| (0.351, 2.663] | 129 | 39% (31-47) | +0.07 | -1.29 | -166 |  |

### Volume vs 20-minute average (x)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (2.0, 2.381] | 129 | 38% (30-47) | -0.02 | -1.27 | -164 |  |
| (2.381, 3.334] | 129 | 47% (38-55) | +0.91 | -0.40 | -51 |  |
| (3.334, 19.488] | 129 | 36% (28-44) | -0.60 | -1.84 | -237 |  |

### Recent volatility (avg 1-min range, % of price)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.033299999999999996, 0.106] | 129 | 43% (35-52) | +0.17 | -0.55 | -71 |  |
| (0.106, 0.168] | 129 | 38% (30-47) | -0.18 | -1.27 | -164 |  |
| (0.168, 0.76] | 129 | 39% (31-47) | +0.30 | -1.69 | -218 |  |

### Gap at the open vs yesterday's close (%)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (-26.103, -0.894] | 87 | 29% (20-39) | -1.34 | -2.10 | -182 | ▼ |
| (-0.894, 0.658] | 88 | 51% (41-61) | +1.40 | +0.79 | +70 | ▲ |
| (0.658, 14.989] | 86 | 44% (34-55) | +0.60 | -0.14 | -12 |  |

### Recent 1-min range / stop distance (x; > 1 = stop inside noise)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.223, 0.551] | 90 | 41% (32-51) | -0.15 | -0.76 | -68 |  |
| (0.551, 0.888] | 89 | 45% (35-55) | +0.52 | -0.19 | -17 |  |
| (0.888, 3.799] | 89 | 37% (28-47) | +0.09 | -0.72 | -64 |  |

### Distance below the day's high so far (%; 0 = at the high)
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.173, 0.94] | 90 | 42% (33-53) | +0.06 | -0.54 | -49 |  |
| (0.94, 1.67] | 89 | 43% (33-53) | +0.48 | -0.20 | -18 |  |
| (1.67, 9.058] | 89 | 38% (29-49) | -0.08 | -0.93 | -82 |  |

### Bounce off the last 10 minutes' low (%) -- buying after the burst
| bucket | trades | win% (95% CI) | avg gross | avg net | total net | |
|---|--:|---|--:|--:|--:|---|
| (0.168, 0.408] | 90 | 38% (28-48) | -0.27 | -0.84 | -76 |  |
| (0.408, 0.644] | 89 | 46% (36-56) | +0.57 | -0.17 | -15 |  |
| (0.644, 4.001] | 89 | 39% (30-50) | +0.16 | -0.66 | -59 |  |

## Price path after entry (for tuning exits)

- Median best price reached: +0.16% | median worst: -0.20%
- Reached +0.175% at some point: 49% of trades
- Reached +0.35% at some point: 26% of trades
- Reached +0.5% at some point: 5% of trades
- Reached +0.75% at some point: 2% of trades
- Fell to -0.20% or worse at some point: 50%
- Exit mix: stop 193, target 101, time_stop 71, eod 22

Stop-outs by volatility (a fixed 0.20% stop may be too tight for jumpy stocks):

| volatility bucket | trades | stopped out | hit target / trail | timed out |
|---|--:|--:|--:|--:|
| (0.033299999999999996, 0.106] | 129 | 40% | 18% | 37% |
| (0.106, 0.168] | 129 | 54% | 26% | 12% |
| (0.168, 0.76] | 129 | 56% | 35% | 5% |

_Limits: tags exist only for trades found since tagging began (yfinance keeps 7 days of 1-minute bars). The backtest allows one position per symbol at a time, while the live bot will hold one position in total, so competing simultaneous signals are all counted here._
