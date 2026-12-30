# Fin swing-track scorecard
_Generated: 2026-12-30 UTC_  
_Window: 2026-08-19 to 2026-12-23 (91 push days). 3410 ticker-days (624 distinct tickers), from 25260 raw push records._

**How to read this.** One sample per ticker per day. Avg R is the headline (stop = -1R, full target = +2R, otherwise marked at the day-7 close). Win% is the share with R > 0, with a 95% Wilson interval. Anything under 30 samples is *insufficient data*. ▲/▼ means the win% interval excludes the baseline -- treat as a hypothesis, not a finding: with this many features tested, a few will look significant by chance, the sample is a few weeks of one market regime, and same-ticker repeats on consecutive days are correlated. Don't retune thresholds from this yet.

**Baseline (all):** n=3410, stop 30%, target 4%, avg R -0.05, win 46% (44-47%)

## Conviction
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tier:STRONG` | 3382 | 621 | 30 | 4 | -0.04 | +0.00 | 46 (44-48) |  |
| `cats:2` | 2871 | 467 | 30 | 4 | -0.04 | +0.01 | 46 (44-48) |  |
| `cats:3` | 539 | 233 | 30 | 5 | -0.08 | -0.04 | 43 (39-47) |  |
| `tier:EXTENDED` | 28 | 20 | 39 | 0 | -0.29 | -0.25 | 32 (18-51) | insufficient data |

## Signal categories
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `cat:news` | 539 | 233 | 30 | 5 | -0.08 | -0.04 | 43 (39-47) |  |

## Technical findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tech:outperform_sp500` | 3157 | 548 | 30 | 4 | -0.05 | -0.00 | 45 (44-47) |  |
| `tech:above_rising_50_200ma` | 2399 | 360 | 31 | 4 | -0.06 | -0.01 | 46 (44-48) |  |
| `tech:rsi_overbought` | 1048 | 272 | 41 | 6 | -0.14 | -0.10 | 40 (37-43) | ▼ |
| `tech:rs_line_new_high` | 871 | 224 | 37 | 4 | -0.12 | -0.07 | 41 (38-45) | ▼ |
| `tech:all_time_high` | 529 | 126 | 35 | 2 | -0.13 | -0.08 | 42 (38-46) |  |
| `tech:52wk_high_below_ath` | 492 | 158 | 36 | 5 | -0.10 | -0.05 | 42 (38-47) |  |
| `tech:macd_bullish_cross` | 371 | 210 | 20 | 5 | +0.05 | +0.09 | 50 (45-55) |  |
| `tech:ma_20_50_cross` | 297 | 187 | 27 | 9 | +0.06 | +0.10 | 48 (43-54) |  |
| `tech:volume_spike` | 181 | 131 | 33 | 7 | -0.08 | -0.03 | 43 (36-50) |  |
| `tech:52wk_high_vol_confirmed` | 166 | 114 | 41 | 5 | -0.19 | -0.14 | 37 (30-44) | ▼ |
| `tech:rsi_oversold` | 146 | 104 | 25 | 5 | +0.03 | +0.08 | 50 (42-58) |  |

## Fundamental findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `fund:eps_growth` | 2972 | 485 | 29 | 4 | -0.03 | +0.02 | 47 (45-48) |  |
| `fund:revenue_growth` | 2945 | 487 | 30 | 4 | -0.05 | -0.00 | 46 (44-48) |  |
| `fund:quality_passed` | 2482 | 343 | 30 | 5 | -0.03 | +0.02 | 47 (45-49) |  |
| `fund:analyst_improving` | 563 | 134 | 32 | 3 | -0.06 | -0.01 | 45 (41-49) |  |
| `fund:earnings_beat` | 141 | 94 | 32 | 11 | +0.02 | +0.06 | 44 (36-52) |  |

## Volatility (ATR % of price)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `atr:mid(3-4.5%)` | 1423 | 308 | 32 | 4 | -0.04 | +0.01 | 46 (44-49) |  |
| `atr:high(>=4.5%)` | 1243 | 277 | 25 | 5 | -0.02 | +0.02 | 47 (44-50) |  |
| `atr:low(<3%)` | 744 | 211 | 35 | 5 | -0.10 | -0.05 | 43 (39-46) |  |

## Cautions
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `caut:high_on_light_volume` | 895 | 208 | 34 | 4 | -0.09 | -0.05 | 43 (40-47) |  |
| `caut:news_caution` | 722 | 197 | 18 | 3 | +0.10 | +0.15 | 55 (52-59) | ▲ |
| `caut:chase` | 343 | 145 | 42 | 5 | -0.14 | -0.10 | 40 (35-46) | ▼ |
| `caut:extended_above_ma` | 328 | 100 | 46 | 5 | -0.29 | -0.24 | 32 (27-37) | ▼ |
| `caut:negative_net_margin` | 156 | 56 | 32 | 5 | -0.02 | +0.02 | 47 (39-55) |  |
| `caut:analyst_deteriorating` | 129 | 57 | 32 | 1 | -0.20 | -0.16 | 37 (29-46) |  |
| `caut:earnings_soon` | 110 | 64 | 53 | 21 | -0.02 | +0.03 | 39 (30-48) |  |
| `caut:earnings_today` | 75 | 69 | 47 | 13 | -0.10 | -0.05 | 35 (25-46) |  |
| `caut:recent_ipo` | 12 | 6 | 42 | 0 | -0.29 | -0.25 | 33 (14-61) | insufficient data |
| `caut:rsi_overbought` | 9 | 6 | 44 | 0 | -0.48 | -0.43 | 22 (6-55) | insufficient data |
| `caut:post_earnings` | 4 | 4 | 75 | 0 | -0.76 | -0.72 | 0 (0-49) | insufficient data |

## Volume at 52-wk high (time-adjusted)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `volhi:low_adj(<0.8x)` | 223 | 118 | 36 | 4 | -0.18 | -0.14 | 37 (31-44) | ▼ |
| `volhi:normal_adj(0.8-1.5x)` | 141 | 89 | 30 | 5 | -0.07 | -0.02 | 43 (35-52) |  |
| `volhi:high_adj(>=1.5x)` | 101 | 77 | 42 | 10 | -0.18 | -0.13 | 37 (28-46) |  |

## Push timing (ET)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `time:pre_open` | 1336 | 359 | 30 | 4 | -0.02 | +0.02 | 48 (45-50) |  |
| `time:midday` | 889 | 401 | 30 | 5 | -0.10 | -0.06 | 42 (39-45) | ▼ |
| `time:open_hour` | 874 | 369 | 28 | 5 | -0.01 | +0.04 | 46 (43-50) |  |
| `time:after_close` | 166 | 136 | 27 | 4 | -0.05 | -0.00 | 48 (41-56) |  |
| `time:late_session` | 108 | 87 | 31 | 4 | -0.07 | -0.02 | 48 (39-57) |  |

## Signal age / run-up since first push
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `age:recurring(2-4d)` | 1053 | 271 | 26 | 4 | -0.01 | +0.04 | 48 (45-51) |  |
| `age:new(1d)` | 914 | 399 | 27 | 5 | -0.00 | +0.04 | 48 (45-51) |  |
| `runup:<2%` | 854 | 253 | 28 | 4 | -0.05 | -0.01 | 46 (42-49) |  |
| `runup:2-5%` | 295 | 116 | 26 | 5 | +0.03 | +0.07 | 52 (46-57) | ▲ |
| `age:stale(5d+)` | 215 | 46 | 53 | 1 | -0.40 | -0.36 | 34 (28-41) | ▼ |
| `runup:>=5%` | 115 | 43 | 57 | 0 | -0.48 | -0.43 | 29 (21-38) | ▼ |

## Take-profit check (entries with path data)
- Take-profit touched before the stop: 1549/2452 (63%, 95% CI 61-65%); stop first: 571 (23%)
- Median best price in window: +3.4% vs entry

## Shadow score check (raw strength vs extension-adjusted)
| Group | n | tickers | stop% | target% | avg R | win% (95% CI) |
|---|--:|--:|--:|--:|--:|---|
| All logged picks | 1446 | 320 | 22 | 2 | -0.00 | 48 (46-51) |
| Top third by RAW strength | 482 | 144 | 23 | 3 | +0.04 | 49 (45-54) |
| Top third by ADJUSTED strength | 482 | 148 | 22 | 3 | +0.05 | 50 (46-55) |
| Picks with 0 extension flags | 1418 | 315 | 22 | 3 | +0.00 | 49 (46-51) |
| Picks with 1+ extension flags | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |
| Tier STRONG (new) | 1418 | 315 | 22 | 3 | +0.00 | 49 (46-51) |
| Tier EXTENDED (new) | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |


_51 distinct features tracked; always-present (hidden): cat:fundamentals, cat:technical. Raw push records without recoverable features are excluded._
