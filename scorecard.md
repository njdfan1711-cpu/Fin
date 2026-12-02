# Fin swing-track scorecard
_Generated: 2026-12-02 UTC_  
_Window: 2026-08-19 to 2026-11-25 (71 push days). 2543 ticker-days (544 distinct tickers), from 18920 raw push records._

**How to read this.** One sample per ticker per day. Avg R is the headline (stop = -1R, full target = +2R, otherwise marked at the day-7 close). Win% is the share with R > 0, with a 95% Wilson interval. Anything under 30 samples is *insufficient data*. ▲/▼ means the win% interval excludes the baseline -- treat as a hypothesis, not a finding: with this many features tested, a few will look significant by chance, the sample is a few weeks of one market regime, and same-ticker repeats on consecutive days are correlated. Don't retune thresholds from this yet.

**Baseline (all):** n=2543, stop 34%, target 5%, avg R -0.09, win 43% (41-45%)

## Conviction
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tier:STRONG` | 2515 | 541 | 34 | 5 | -0.09 | +0.00 | 43 (41-45) |  |
| `cats:2` | 2005 | 379 | 35 | 5 | -0.09 | -0.00 | 43 (41-45) |  |
| `cats:3` | 538 | 232 | 30 | 5 | -0.08 | +0.01 | 43 (39-47) |  |
| `tier:EXTENDED` | 28 | 20 | 39 | 0 | -0.29 | -0.20 | 32 (18-51) | insufficient data |

## Signal categories
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `cat:news` | 538 | 232 | 30 | 5 | -0.08 | +0.01 | 43 (39-47) |  |

## Technical findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tech:outperform_sp500` | 2340 | 470 | 34 | 5 | -0.09 | -0.00 | 43 (41-45) |  |
| `tech:above_rising_50_200ma` | 1871 | 316 | 33 | 5 | -0.07 | +0.02 | 44 (42-47) |  |
| `tech:rsi_overbought` | 1048 | 272 | 41 | 6 | -0.14 | -0.05 | 40 (37-43) |  |
| `tech:rs_line_new_high` | 793 | 209 | 38 | 5 | -0.12 | -0.03 | 41 (37-44) |  |
| `tech:all_time_high` | 476 | 114 | 37 | 2 | -0.16 | -0.07 | 40 (36-45) |  |
| `tech:52wk_high_below_ath` | 434 | 149 | 38 | 6 | -0.11 | -0.02 | 41 (37-46) |  |
| `tech:ma_20_50_cross` | 224 | 153 | 32 | 10 | +0.02 | +0.11 | 46 (39-52) |  |
| `tech:macd_bullish_cross` | 203 | 128 | 26 | 6 | -0.01 | +0.08 | 46 (39-53) |  |
| `tech:52wk_high_vol_confirmed` | 154 | 107 | 43 | 5 | -0.21 | -0.12 | 36 (29-44) |  |
| `tech:volume_spike` | 138 | 101 | 38 | 7 | -0.14 | -0.06 | 38 (31-47) |  |
| `tech:rsi_oversold` | 129 | 91 | 27 | 6 | +0.02 | +0.11 | 47 (39-56) |  |

## Fundamental findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `fund:eps_growth` | 2161 | 409 | 34 | 5 | -0.07 | +0.01 | 44 (42-46) |  |
| `fund:revenue_growth` | 2139 | 412 | 34 | 4 | -0.10 | -0.01 | 43 (41-45) |  |
| `fund:quality_passed` | 1793 | 293 | 35 | 5 | -0.07 | +0.02 | 44 (42-47) |  |
| `fund:analyst_improving` | 417 | 103 | 35 | 4 | -0.12 | -0.03 | 42 (37-47) |  |
| `fund:earnings_beat` | 134 | 91 | 31 | 12 | +0.04 | +0.13 | 46 (37-54) |  |

## Volatility (ATR % of price)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `atr:mid(3-4.5%)` | 1068 | 260 | 36 | 5 | -0.10 | -0.01 | 43 (40-45) |  |
| `atr:high(>=4.5%)` | 844 | 230 | 30 | 5 | -0.08 | +0.01 | 45 (41-48) |  |
| `atr:low(<3%)` | 631 | 188 | 36 | 6 | -0.09 | +0.00 | 43 (39-47) |  |

## Cautions
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `caut:high_on_light_volume` | 796 | 188 | 36 | 4 | -0.11 | -0.03 | 42 (38-45) |  |
| `caut:chase` | 343 | 145 | 42 | 5 | -0.14 | -0.05 | 40 (35-46) |  |
| `caut:extended_above_ma` | 328 | 100 | 46 | 5 | -0.29 | -0.20 | 32 (27-37) | ▼ |
| `caut:news_caution` | 141 | 70 | 10 | 1 | +0.27 | +0.36 | 71 (63-78) | ▲ |
| `caut:negative_net_margin` | 134 | 50 | 35 | 6 | -0.11 | -0.02 | 41 (33-50) |  |
| `caut:earnings_soon` | 108 | 63 | 53 | 21 | -0.01 | +0.08 | 39 (30-48) |  |
| `caut:analyst_deteriorating` | 102 | 42 | 31 | 1 | -0.18 | -0.09 | 36 (28-46) |  |
| `caut:earnings_today` | 74 | 69 | 47 | 14 | -0.09 | -0.00 | 35 (25-46) |  |
| `caut:rsi_overbought` | 9 | 6 | 44 | 0 | -0.48 | -0.39 | 22 (6-55) | insufficient data |
| `caut:post_earnings` | 4 | 4 | 75 | 0 | -0.76 | -0.67 | 0 (0-49) | insufficient data |
| `caut:recent_ipo` | 4 | 2 | 75 | 0 | -0.71 | -0.62 | 25 (5-70) | insufficient data |

## Volume at 52-wk high (time-adjusted)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `volhi:low_adj(<0.8x)` | 197 | 101 | 39 | 5 | -0.22 | -0.13 | 34 (28-41) | ▼ |
| `volhi:normal_adj(0.8-1.5x)` | 137 | 86 | 28 | 5 | -0.05 | +0.03 | 44 (36-52) |  |
| `volhi:high_adj(>=1.5x)` | 99 | 76 | 42 | 10 | -0.18 | -0.09 | 36 (28-46) |  |

## Push timing (ET)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `time:pre_open` | 963 | 291 | 35 | 4 | -0.07 | +0.02 | 45 (42-48) |  |
| `time:midday` | 748 | 344 | 32 | 5 | -0.13 | -0.04 | 41 (38-45) |  |
| `time:open_hour` | 587 | 295 | 34 | 6 | -0.05 | +0.04 | 43 (39-47) |  |
| `time:after_close` | 119 | 99 | 37 | 5 | -0.17 | -0.08 | 39 (30-48) |  |
| `time:late_session` | 89 | 73 | 31 | 4 | -0.09 | -0.00 | 45 (35-55) |  |

## Signal age / run-up since first push
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `age:recurring(2-4d)` | 582 | 182 | 32 | 4 | -0.08 | +0.01 | 44 (40-48) |  |
| `age:new(1d)` | 518 | 280 | 34 | 7 | -0.07 | +0.02 | 43 (39-48) |  |
| `runup:<2%` | 481 | 170 | 35 | 4 | -0.11 | -0.03 | 43 (39-48) |  |
| `age:stale(5d+)` | 215 | 46 | 53 | 1 | -0.40 | -0.31 | 34 (28-41) | ▼ |
| `runup:2-5%` | 197 | 78 | 33 | 6 | -0.10 | -0.01 | 45 (38-52) |  |
| `runup:>=5%` | 115 | 43 | 57 | 0 | -0.48 | -0.39 | 29 (21-38) | ▼ |

## Take-profit check (entries with path data)
- Take-profit touched before the stop: 972/1585 (61%, 95% CI 59-64%); stop first: 445 (28%)
- Median best price in window: +3.1% vs entry

## Shadow score check (raw strength vs extension-adjusted)
| Group | n | tickers | stop% | target% | avg R | win% (95% CI) |
|---|--:|--:|--:|--:|--:|---|
| All logged picks | 579 | 180 | 28 | 2 | -0.13 | 41 (37-45) |
| Top third by RAW strength | 193 | 73 | 26 | 1 | -0.09 | 41 (34-48) |
| Top third by ADJUSTED strength | 193 | 74 | 27 | 2 | -0.11 | 40 (34-47) |
| Picks with 0 extension flags | 551 | 174 | 27 | 2 | -0.13 | 42 (38-46) |
| Picks with 1+ extension flags | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |
| Tier STRONG (new) | 551 | 174 | 27 | 2 | -0.13 | 42 (38-46) |
| Tier EXTENDED (new) | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |


_51 distinct features tracked; always-present (hidden): cat:fundamentals, cat:technical. Raw push records without recoverable features are excluded._
