# Fin swing-track scorecard
_Generated: 2026-12-16 UTC_  
_Window: 2026-08-19 to 2026-12-09 (81 push days). 2958 ticker-days (586 distinct tickers), from 22120 raw push records._

**How to read this.** One sample per ticker per day. Avg R is the headline (stop = -1R, full target = +2R, otherwise marked at the day-7 close). Win% is the share with R > 0, with a 95% Wilson interval. Anything under 30 samples is *insufficient data*. ▲/▼ means the win% interval excludes the baseline -- treat as a hypothesis, not a finding: with this many features tested, a few will look significant by chance, the sample is a few weeks of one market regime, and same-ticker repeats on consecutive days are correlated. Don't retune thresholds from this yet.

**Baseline (all):** n=2958, stop 32%, target 5%, avg R -0.08, win 44% (42-46%)

## Conviction
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tier:STRONG` | 2930 | 583 | 32 | 5 | -0.08 | +0.00 | 44 (42-46) |  |
| `cats:2` | 2420 | 426 | 33 | 5 | -0.08 | +0.00 | 44 (42-46) |  |
| `cats:3` | 538 | 232 | 30 | 5 | -0.08 | -0.00 | 43 (39-47) |  |
| `tier:EXTENDED` | 28 | 20 | 39 | 0 | -0.29 | -0.21 | 32 (18-51) | insufficient data |

## Signal categories
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `cat:news` | 538 | 232 | 30 | 5 | -0.08 | -0.00 | 43 (39-47) |  |

## Technical findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tech:outperform_sp500` | 2744 | 512 | 33 | 5 | -0.08 | -0.00 | 44 (42-46) |  |
| `tech:above_rising_50_200ma` | 2163 | 346 | 32 | 4 | -0.07 | +0.01 | 45 (43-47) |  |
| `tech:rsi_overbought` | 1048 | 272 | 41 | 6 | -0.14 | -0.06 | 40 (37-43) | ▼ |
| `tech:rs_line_new_high` | 849 | 220 | 37 | 4 | -0.12 | -0.04 | 41 (37-44) |  |
| `tech:all_time_high` | 511 | 122 | 36 | 3 | -0.15 | -0.07 | 41 (36-45) |  |
| `tech:52wk_high_below_ath` | 476 | 154 | 37 | 6 | -0.10 | -0.02 | 42 (38-47) |  |
| `tech:macd_bullish_cross` | 293 | 173 | 24 | 5 | -0.02 | +0.06 | 47 (42-53) |  |
| `tech:ma_20_50_cross` | 250 | 166 | 31 | 10 | +0.03 | +0.11 | 46 (40-52) |  |
| `tech:52wk_high_vol_confirmed` | 162 | 113 | 42 | 6 | -0.20 | -0.12 | 36 (29-43) | ▼ |
| `tech:volume_spike` | 153 | 110 | 38 | 7 | -0.16 | -0.08 | 37 (29-44) |  |
| `tech:rsi_oversold` | 138 | 96 | 26 | 6 | +0.03 | +0.11 | 49 (40-57) |  |

## Fundamental findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `fund:eps_growth` | 2540 | 452 | 32 | 5 | -0.06 | +0.02 | 45 (43-47) |  |
| `fund:revenue_growth` | 2517 | 451 | 32 | 4 | -0.08 | -0.00 | 44 (42-46) |  |
| `fund:quality_passed` | 2123 | 315 | 33 | 5 | -0.06 | +0.02 | 45 (43-47) |  |
| `fund:analyst_improving` | 477 | 122 | 35 | 3 | -0.12 | -0.04 | 42 (38-46) |  |
| `fund:earnings_beat` | 141 | 94 | 32 | 11 | +0.02 | +0.10 | 44 (36-52) |  |

## Volatility (ATR % of price)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `atr:mid(3-4.5%)` | 1231 | 287 | 35 | 4 | -0.08 | -0.00 | 44 (41-47) |  |
| `atr:high(>=4.5%)` | 1042 | 257 | 27 | 5 | -0.06 | +0.02 | 45 (42-48) |  |
| `atr:low(<3%)` | 685 | 201 | 36 | 5 | -0.10 | -0.02 | 42 (38-46) |  |

## Cautions
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `caut:high_on_light_volume` | 865 | 201 | 35 | 4 | -0.11 | -0.03 | 43 (39-46) |  |
| `caut:chase` | 343 | 145 | 42 | 5 | -0.14 | -0.06 | 40 (35-46) |  |
| `caut:news_caution` | 332 | 128 | 22 | 2 | +0.03 | +0.11 | 54 (49-59) | ▲ |
| `caut:extended_above_ma` | 328 | 100 | 46 | 5 | -0.29 | -0.21 | 32 (27-37) | ▼ |
| `caut:negative_net_margin` | 140 | 53 | 35 | 6 | -0.09 | -0.01 | 42 (34-50) |  |
| `caut:earnings_soon` | 109 | 64 | 53 | 21 | -0.02 | +0.06 | 39 (30-48) |  |
| `caut:analyst_deteriorating` | 107 | 46 | 34 | 1 | -0.20 | -0.12 | 36 (27-45) |  |
| `caut:earnings_today` | 74 | 69 | 47 | 14 | -0.09 | -0.01 | 35 (25-46) |  |
| `caut:rsi_overbought` | 9 | 6 | 44 | 0 | -0.48 | -0.40 | 22 (6-55) | insufficient data |
| `caut:post_earnings` | 4 | 4 | 75 | 0 | -0.76 | -0.68 | 0 (0-49) | insufficient data |
| `caut:recent_ipo` | 4 | 2 | 75 | 0 | -0.71 | -0.63 | 25 (5-70) | insufficient data |

## Volume at 52-wk high (time-adjusted)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `volhi:low_adj(<0.8x)` | 211 | 111 | 37 | 5 | -0.22 | -0.14 | 35 (29-41) | ▼ |
| `volhi:normal_adj(0.8-1.5x)` | 139 | 87 | 29 | 5 | -0.07 | +0.01 | 43 (35-51) |  |
| `volhi:high_adj(>=1.5x)` | 100 | 76 | 42 | 10 | -0.18 | -0.10 | 37 (28-47) |  |

## Push timing (ET)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `time:pre_open` | 1159 | 324 | 32 | 4 | -0.05 | +0.02 | 46 (43-49) |  |
| `time:midday` | 799 | 369 | 32 | 5 | -0.14 | -0.06 | 40 (37-44) | ▼ |
| `time:open_hour` | 736 | 338 | 32 | 6 | -0.03 | +0.05 | 45 (42-49) |  |
| `time:after_close` | 128 | 105 | 35 | 5 | -0.17 | -0.09 | 39 (31-48) |  |
| `time:late_session` | 99 | 80 | 33 | 4 | -0.10 | -0.02 | 45 (36-55) |  |

## Signal age / run-up since first push
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `age:recurring(2-4d)` | 811 | 221 | 28 | 4 | -0.05 | +0.03 | 45 (42-49) |  |
| `age:new(1d)` | 704 | 341 | 32 | 5 | -0.07 | +0.01 | 44 (41-48) |  |
| `runup:<2%` | 653 | 206 | 32 | 4 | -0.09 | -0.01 | 44 (40-48) |  |
| `runup:2-5%` | 254 | 100 | 28 | 5 | -0.04 | +0.04 | 48 (42-54) |  |
| `age:stale(5d+)` | 215 | 46 | 53 | 1 | -0.40 | -0.32 | 34 (28-41) | ▼ |
| `runup:>=5%` | 115 | 43 | 57 | 0 | -0.48 | -0.40 | 29 (21-38) | ▼ |

## Take-profit check (entries with path data)
- Take-profit touched before the stop: 1249/2000 (62%, 95% CI 60-65%); stop first: 517 (26%)
- Median best price in window: +3.3% vs entry

## Shadow score check (raw strength vs extension-adjusted)
| Group | n | tickers | stop% | target% | avg R | win% (95% CI) |
|---|--:|--:|--:|--:|--:|---|
| All logged picks | 994 | 252 | 26 | 2 | -0.09 | 44 (41-47) |
| Top third by RAW strength | 331 | 107 | 25 | 3 | -0.01 | 45 (40-51) |
| Top third by ADJUSTED strength | 331 | 110 | 25 | 3 | -0.00 | 46 (40-51) |
| Picks with 0 extension flags | 966 | 247 | 25 | 2 | -0.08 | 44 (41-47) |
| Picks with 1+ extension flags | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |
| Tier STRONG (new) | 966 | 247 | 25 | 2 | -0.08 | 44 (41-47) |
| Tier EXTENDED (new) | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |


_51 distinct features tracked; always-present (hidden): cat:fundamentals, cat:technical. Raw push records without recoverable features are excluded._
