# Fin swing-track scorecard
_Generated: 2026-12-23 UTC_  
_Window: 2026-08-19 to 2026-12-16 (86 push days). 3164 ticker-days (606 distinct tickers), from 23660 raw push records._

**How to read this.** One sample per ticker per day. Avg R is the headline (stop = -1R, full target = +2R, otherwise marked at the day-7 close). Win% is the share with R > 0, with a 95% Wilson interval. Anything under 30 samples is *insufficient data*. ▲/▼ means the win% interval excludes the baseline -- treat as a hypothesis, not a finding: with this many features tested, a few will look significant by chance, the sample is a few weeks of one market regime, and same-ticker repeats on consecutive days are correlated. Don't retune thresholds from this yet.

**Baseline (all):** n=3164, stop 32%, target 5%, avg R -0.06, win 45% (43-47%)

## Conviction
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tier:STRONG` | 3136 | 603 | 31 | 5 | -0.06 | +0.00 | 45 (43-47) |  |
| `cats:2` | 2625 | 447 | 32 | 5 | -0.05 | +0.00 | 45 (43-47) |  |
| `cats:3` | 539 | 233 | 30 | 5 | -0.08 | -0.02 | 43 (39-47) |  |
| `tier:EXTENDED` | 28 | 20 | 39 | 0 | -0.29 | -0.23 | 32 (18-51) | insufficient data |

## Signal categories
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `cat:news` | 539 | 233 | 30 | 5 | -0.08 | -0.02 | 43 (39-47) |  |

## Technical findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tech:outperform_sp500` | 2935 | 532 | 32 | 5 | -0.06 | -0.00 | 45 (43-47) |  |
| `tech:above_rising_50_200ma` | 2296 | 356 | 32 | 4 | -0.06 | -0.01 | 45 (43-47) |  |
| `tech:rsi_overbought` | 1048 | 272 | 41 | 6 | -0.14 | -0.08 | 40 (37-43) | ▼ |
| `tech:rs_line_new_high` | 864 | 223 | 37 | 4 | -0.12 | -0.06 | 41 (38-44) | ▼ |
| `tech:all_time_high` | 517 | 124 | 36 | 3 | -0.15 | -0.09 | 41 (37-45) |  |
| `tech:52wk_high_below_ath` | 485 | 155 | 36 | 6 | -0.10 | -0.04 | 42 (38-47) |  |
| `tech:macd_bullish_cross` | 309 | 181 | 23 | 5 | -0.00 | +0.05 | 48 (43-54) |  |
| `tech:ma_20_50_cross` | 263 | 172 | 30 | 10 | +0.04 | +0.10 | 46 (40-52) |  |
| `tech:52wk_high_vol_confirmed` | 163 | 113 | 42 | 6 | -0.20 | -0.14 | 36 (29-44) | ▼ |
| `tech:volume_spike` | 163 | 117 | 36 | 7 | -0.13 | -0.07 | 39 (32-47) |  |
| `tech:rsi_oversold` | 141 | 99 | 26 | 6 | +0.02 | +0.08 | 48 (40-56) |  |

## Fundamental findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `fund:eps_growth` | 2737 | 469 | 31 | 5 | -0.04 | +0.02 | 46 (44-48) |  |
| `fund:revenue_growth` | 2712 | 468 | 32 | 4 | -0.06 | -0.00 | 45 (43-47) |  |
| `fund:quality_passed` | 2278 | 327 | 32 | 5 | -0.04 | +0.02 | 46 (44-48) |  |
| `fund:analyst_improving` | 523 | 128 | 33 | 3 | -0.09 | -0.03 | 43 (39-47) |  |
| `fund:earnings_beat` | 141 | 94 | 32 | 11 | +0.02 | +0.08 | 44 (36-52) |  |

## Volatility (ATR % of price)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `atr:mid(3-4.5%)` | 1311 | 296 | 34 | 4 | -0.07 | -0.01 | 44 (42-47) |  |
| `atr:high(>=4.5%)` | 1131 | 269 | 25 | 5 | -0.01 | +0.05 | 48 (45-51) |  |
| `atr:low(<3%)` | 722 | 207 | 37 | 5 | -0.12 | -0.06 | 41 (38-45) | ▼ |

## Cautions
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `caut:high_on_light_volume` | 879 | 205 | 35 | 4 | -0.11 | -0.05 | 43 (40-46) |  |
| `caut:news_caution` | 515 | 163 | 21 | 3 | +0.11 | +0.17 | 56 (52-60) | ▲ |
| `caut:chase` | 343 | 145 | 42 | 5 | -0.14 | -0.08 | 40 (35-46) |  |
| `caut:extended_above_ma` | 328 | 100 | 46 | 5 | -0.29 | -0.23 | 32 (27-37) | ▼ |
| `caut:negative_net_margin` | 148 | 56 | 34 | 5 | -0.05 | +0.01 | 45 (37-53) |  |
| `caut:analyst_deteriorating` | 116 | 51 | 34 | 1 | -0.22 | -0.16 | 35 (27-44) | ▼ |
| `caut:earnings_soon` | 110 | 64 | 53 | 21 | -0.02 | +0.04 | 39 (30-48) |  |
| `caut:earnings_today` | 74 | 69 | 47 | 14 | -0.09 | -0.03 | 35 (25-46) |  |
| `caut:rsi_overbought` | 9 | 6 | 44 | 0 | -0.48 | -0.42 | 22 (6-55) | insufficient data |
| `caut:post_earnings` | 4 | 4 | 75 | 0 | -0.76 | -0.70 | 0 (0-49) | insufficient data |
| `caut:recent_ipo` | 4 | 2 | 75 | 0 | -0.71 | -0.65 | 25 (5-70) | insufficient data |

## Volume at 52-wk high (time-adjusted)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `volhi:low_adj(<0.8x)` | 217 | 116 | 37 | 5 | -0.20 | -0.15 | 36 (30-43) | ▼ |
| `volhi:normal_adj(0.8-1.5x)` | 141 | 89 | 30 | 5 | -0.07 | -0.01 | 43 (35-52) |  |
| `volhi:high_adj(>=1.5x)` | 100 | 76 | 42 | 10 | -0.18 | -0.12 | 37 (28-47) |  |

## Push timing (ET)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `time:pre_open` | 1239 | 342 | 32 | 4 | -0.03 | +0.02 | 47 (44-50) |  |
| `time:midday` | 859 | 392 | 31 | 5 | -0.12 | -0.06 | 41 (38-45) | ▼ |
| `time:open_hour` | 789 | 352 | 31 | 6 | -0.02 | +0.04 | 46 (42-49) |  |
| `time:after_close` | 135 | 111 | 33 | 5 | -0.13 | -0.07 | 41 (34-50) |  |
| `time:late_session` | 105 | 86 | 31 | 4 | -0.07 | -0.01 | 48 (38-57) |  |

## Signal age / run-up since first push
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `age:recurring(2-4d)` | 924 | 242 | 28 | 4 | -0.02 | +0.04 | 47 (44-50) |  |
| `age:new(1d)` | 797 | 370 | 30 | 5 | -0.03 | +0.03 | 47 (43-50) |  |
| `runup:<2%` | 747 | 226 | 31 | 4 | -0.06 | -0.00 | 45 (42-49) |  |
| `runup:2-5%` | 273 | 105 | 27 | 5 | -0.01 | +0.05 | 49 (43-55) |  |
| `age:stale(5d+)` | 215 | 46 | 53 | 1 | -0.40 | -0.34 | 34 (28-41) | ▼ |
| `runup:>=5%` | 115 | 43 | 57 | 0 | -0.48 | -0.42 | 29 (21-38) | ▼ |

## Take-profit check (entries with path data)
- Take-profit touched before the stop: 1396/2206 (63%, 95% CI 61-65%); stop first: 553 (25%)
- Median best price in window: +3.4% vs entry

## Shadow score check (raw strength vs extension-adjusted)
| Group | n | tickers | stop% | target% | avg R | win% (95% CI) |
|---|--:|--:|--:|--:|--:|---|
| All logged picks | 1200 | 285 | 25 | 3 | -0.03 | 47 (44-49) |
| Top third by RAW strength | 400 | 124 | 24 | 4 | +0.03 | 48 (43-53) |
| Top third by ADJUSTED strength | 400 | 123 | 24 | 4 | +0.03 | 48 (43-53) |
| Picks with 0 extension flags | 1172 | 280 | 24 | 3 | -0.03 | 47 (44-50) |
| Picks with 1+ extension flags | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |
| Tier STRONG (new) | 1172 | 280 | 24 | 3 | -0.03 | 47 (44-50) |
| Tier EXTENDED (new) | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |


_51 distinct features tracked; always-present (hidden): cat:fundamentals, cat:technical. Raw push records without recoverable features are excluded._
