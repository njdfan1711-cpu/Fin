# Fin swing-track scorecard
_Generated: 2026-12-09 UTC_  
_Window: 2026-08-19 to 2026-12-02 (76 push days). 2737 ticker-days (565 distinct tickers), from 20520 raw push records._

**How to read this.** One sample per ticker per day. Avg R is the headline (stop = -1R, full target = +2R, otherwise marked at the day-7 close). Win% is the share with R > 0, with a 95% Wilson interval. Anything under 30 samples is *insufficient data*. ▲/▼ means the win% interval excludes the baseline -- treat as a hypothesis, not a finding: with this many features tested, a few will look significant by chance, the sample is a few weeks of one market regime, and same-ticker repeats on consecutive days are correlated. Don't retune thresholds from this yet.

**Baseline (all):** n=2737, stop 32%, target 5%, avg R -0.06, win 45% (43-47%)

## Conviction
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tier:STRONG` | 2709 | 562 | 32 | 5 | -0.06 | +0.00 | 45 (43-47) |  |
| `cats:2` | 2199 | 404 | 33 | 5 | -0.06 | +0.00 | 45 (43-47) |  |
| `cats:3` | 538 | 232 | 30 | 5 | -0.08 | -0.02 | 43 (39-47) |  |
| `tier:EXTENDED` | 28 | 20 | 39 | 0 | -0.29 | -0.23 | 32 (18-51) | insufficient data |

## Signal categories
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `cat:news` | 538 | 232 | 30 | 5 | -0.08 | -0.02 | 43 (39-47) |  |

## Technical findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `tech:outperform_sp500` | 2528 | 491 | 33 | 5 | -0.07 | -0.00 | 45 (43-47) |  |
| `tech:above_rising_50_200ma` | 1996 | 327 | 32 | 5 | -0.05 | +0.02 | 46 (44-48) |  |
| `tech:rsi_overbought` | 1048 | 272 | 41 | 6 | -0.14 | -0.08 | 40 (37-43) | ▼ |
| `tech:rs_line_new_high` | 808 | 211 | 38 | 4 | -0.11 | -0.05 | 41 (38-45) | ▼ |
| `tech:all_time_high` | 488 | 116 | 37 | 3 | -0.15 | -0.08 | 41 (37-45) |  |
| `tech:52wk_high_below_ath` | 450 | 151 | 37 | 6 | -0.09 | -0.03 | 43 (38-47) |  |
| `tech:macd_bullish_cross` | 265 | 163 | 24 | 6 | +0.00 | +0.07 | 48 (42-54) |  |
| `tech:ma_20_50_cross` | 232 | 156 | 31 | 10 | +0.03 | +0.09 | 46 (40-53) |  |
| `tech:52wk_high_vol_confirmed` | 156 | 108 | 42 | 6 | -0.19 | -0.13 | 36 (29-44) | ▼ |
| `tech:volume_spike` | 145 | 104 | 38 | 8 | -0.13 | -0.07 | 39 (31-47) |  |
| `tech:rsi_oversold` | 135 | 95 | 26 | 6 | +0.04 | +0.10 | 50 (41-58) |  |

## Fundamental findings
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `fund:eps_growth` | 2339 | 431 | 32 | 5 | -0.05 | +0.02 | 46 (44-48) |  |
| `fund:revenue_growth` | 2318 | 433 | 33 | 4 | -0.07 | -0.00 | 45 (43-47) |  |
| `fund:quality_passed` | 1948 | 305 | 33 | 5 | -0.04 | +0.02 | 46 (44-48) |  |
| `fund:analyst_improving` | 439 | 106 | 34 | 4 | -0.10 | -0.03 | 43 (39-48) |  |
| `fund:earnings_beat` | 135 | 92 | 31 | 12 | +0.04 | +0.11 | 45 (37-54) |  |

## Volatility (ATR % of price)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `atr:mid(3-4.5%)` | 1142 | 274 | 34 | 5 | -0.06 | +0.00 | 45 (42-48) |  |
| `atr:high(>=4.5%)` | 939 | 242 | 28 | 5 | -0.04 | +0.02 | 47 (43-50) |  |
| `atr:low(<3%)` | 656 | 192 | 36 | 5 | -0.09 | -0.03 | 42 (39-46) |  |

## Cautions
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `caut:high_on_light_volume` | 822 | 192 | 36 | 4 | -0.10 | -0.03 | 43 (40-46) |  |
| `caut:chase` | 343 | 145 | 42 | 5 | -0.14 | -0.08 | 40 (35-46) |  |
| `caut:extended_above_ma` | 328 | 100 | 46 | 5 | -0.29 | -0.22 | 32 (27-37) | ▼ |
| `caut:news_caution` | 207 | 78 | 11 | 1 | +0.26 | +0.33 | 70 (63-75) | ▲ |
| `caut:negative_net_margin` | 137 | 52 | 34 | 6 | -0.09 | -0.02 | 42 (34-51) |  |
| `caut:earnings_soon` | 108 | 63 | 53 | 21 | -0.01 | +0.05 | 39 (30-48) |  |
| `caut:analyst_deteriorating` | 105 | 45 | 32 | 1 | -0.19 | -0.12 | 36 (28-46) |  |
| `caut:earnings_today` | 74 | 69 | 47 | 14 | -0.09 | -0.03 | 35 (25-46) |  |
| `caut:rsi_overbought` | 9 | 6 | 44 | 0 | -0.48 | -0.42 | 22 (6-55) | insufficient data |
| `caut:post_earnings` | 4 | 4 | 75 | 0 | -0.76 | -0.70 | 0 (0-49) | insufficient data |
| `caut:recent_ipo` | 4 | 2 | 75 | 0 | -0.71 | -0.65 | 25 (5-70) | insufficient data |

## Volume at 52-wk high (time-adjusted)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `volhi:low_adj(<0.8x)` | 202 | 105 | 38 | 5 | -0.20 | -0.14 | 35 (29-42) | ▼ |
| `volhi:normal_adj(0.8-1.5x)` | 137 | 86 | 28 | 5 | -0.05 | +0.01 | 44 (36-52) |  |
| `volhi:high_adj(>=1.5x)` | 99 | 76 | 42 | 10 | -0.18 | -0.12 | 36 (28-46) |  |

## Push timing (ET)
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `time:pre_open` | 1061 | 307 | 33 | 4 | -0.04 | +0.02 | 47 (44-50) |  |
| `time:midday` | 767 | 355 | 31 | 5 | -0.12 | -0.05 | 42 (38-45) |  |
| `time:open_hour` | 655 | 319 | 32 | 6 | -0.01 | +0.05 | 46 (42-50) |  |
| `time:after_close` | 125 | 104 | 35 | 5 | -0.16 | -0.10 | 39 (31-48) |  |
| `time:late_session` | 92 | 75 | 32 | 4 | -0.08 | -0.02 | 46 (36-56) |  |

## Signal age / run-up since first push
| Feature | n | tickers | stop% | target% | avg R | R vs base | win% (95% CI) | |
|---|--:|--:|--:|--:|--:|--:|---|---|
| `age:recurring(2-4d)` | 688 | 199 | 29 | 4 | -0.03 | +0.03 | 47 (43-51) |  |
| `age:new(1d)` | 606 | 308 | 31 | 6 | -0.01 | +0.05 | 47 (43-51) |  |
| `runup:<2%` | 557 | 183 | 33 | 4 | -0.08 | -0.01 | 45 (41-49) |  |
| `runup:2-5%` | 227 | 90 | 30 | 5 | -0.03 | +0.04 | 48 (42-54) |  |
| `age:stale(5d+)` | 215 | 46 | 53 | 1 | -0.40 | -0.34 | 34 (28-41) | ▼ |
| `runup:>=5%` | 115 | 43 | 57 | 0 | -0.48 | -0.41 | 29 (21-38) | ▼ |

## Take-profit check (entries with path data)
- Take-profit touched before the stop: 1123/1779 (63%, 95% CI 61-65%); stop first: 467 (26%)
- Median best price in window: +3.4% vs entry

## Shadow score check (raw strength vs extension-adjusted)
| Group | n | tickers | stop% | target% | avg R | win% (95% CI) |
|---|--:|--:|--:|--:|--:|---|
| All logged picks | 773 | 211 | 24 | 2 | -0.04 | 47 (44-51) |
| Top third by RAW strength | 257 | 84 | 21 | 3 | +0.07 | 49 (43-55) |
| Top third by ADJUSTED strength | 257 | 85 | 22 | 4 | +0.06 | 49 (43-55) |
| Picks with 0 extension flags | 745 | 206 | 23 | 2 | -0.03 | 48 (44-51) |
| Picks with 1+ extension flags | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |
| Tier STRONG (new) | 745 | 206 | 23 | 2 | -0.03 | 48 (44-51) |
| Tier EXTENDED (new) | 28 | 20 | 39 | 0 | -0.29 | 32 (18-51) |


_51 distinct features tracked; always-present (hidden): cat:fundamentals, cat:technical. Raw push records without recoverable features are excluded._
