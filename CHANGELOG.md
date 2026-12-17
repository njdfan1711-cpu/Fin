## 2026-12-16 (scalping research: opening-range breakout backtest on Alpaca history)
- New `scalping/orb_research.py` (local, read-only, places no orders). Opening-range breakout on the
  20 most unusually active stocks each day; 2021-2024 only, 2025-2026 held out.
- Pass line set before any results: long only, 5 bps per side, average >= +0.05% per trade and at
  least 3 of 4 years positive.
- Needs local `alpaca_credentials.txt` (never upload it). Writes orb_results.txt, orb_trades.csv, orb_cache/.
- Tested offline on synthetic data only; not yet run against live Alpaca data.
- Live scalper and screener unchanged.

## 2026-12-11 (volume-confirmed 52-week high no longer adds points)
Built on live `main` (commit f927e5c). Base hashes (sha256, first 12):
config.py d1f7e0880e5a, technicals_scan.py 195fe5daa9e2,
fin_card_guide.html a51d20d2c197, CHANGELOG.md b67c00fc3856.
Tested offline: compile; evaluate_symbol on a synthetic breakout; score breakdown, feature tags and
page render with a 0-point finding. NOT yet seen in a live run.

Why: outcome history split by date (first 60% of push days vs last 40%). Average R vs baseline for
"52-week high confirmed by volume": -0.07 earlier (n=78), -0.19 later (n=79), yet it added +0.75.
Small, correlated samples; re-check with scorecard.md in a few weeks. To undo, set
VOLUME_CONFIRMED_HIGH_POINTS = 0.75.

- `config.py`: new VOLUME_CONFIRMED_HIGH_POINTS = 0.0. Corrected a stale comment: chase-risk and
  +5%-since-first-alert flags DO affect rank for price-checked names (second sort in compose_alerts.py).
- `technicals_scan.py`: uses the new value. The finding is still shown and tagged. A ticker whose only
  technical finding is worth 0 points no longer counts as having a Technical signal.
- `fin_card_guide.html`: entry updated.
- Not changed: the all-time-high / 52-week-high findings, which still add points.

## 2026-11-12 (ntfy link opened an older latest_alerts: run-stamped link + page that waits for the new run)
Built on the live `main` as fetched 2026-11-12 (commit hash not captured). Base hashes (sha256, first 12):
compose_alerts.py 6eeab65cce93, render_alerts_html.py e0a23f0ed36a,
.github/workflows/intraday.yml 0eb4e896fb59, CHANGELOG.md 08d44e12e59d. New files: `.nojekyll`.
Tested offline: compile + YAML; the new renderer over the live latest_alerts.md (1,140 cards, no script errors); the page guard in
a simulated browser (jsdom) with a mocked fetch and timers: no ?r= / same / older run does nothing; a newer ?r= shows the banner,
first check after 8 s, polls latest_run.json (cache-busted, no-store) every 20 s, reloads once the run appears, gives up after
90 checks (30 min) with a message, keeps retrying on fetch errors, caps reload loops at 5, tapping the banner reloads now.
NOT tested: a real run, GitHub Pages itself, or a phone.

Symptom: tapping the ntfy alert opened an older version of latest_alerts.
What was checked: the committed latest_alerts.md and latest_alerts.html on main were from the same run (2026-11-12_1640 ET,
1,140 cards, new points chips present), so a failed render or a stale commit was NOT the cause.
Cause (from the workflow order plus the Actions list): the page is hosted on GitHub Pages ("pages build and deployment" runs).
intraday.yml sends the push in the "Compose and send alerts" step, but commits latest_alerts.* only in its LAST step; an
Intraday run was observed taking about 10 min, and the Pages deployment that follows each commit took 5+ min (5m13s, and a
later one still running after 4 min). A tap right after the push therefore lands on the previous run's deployment for roughly
10-15 min, and the link was the same URL every run, so browsers/CDNs could also serve a cached copy. The repo has no
`.nojekyll` and ~790 .md files (777 in alerts_history/), so each deployment also runs a full Jekyll build of the whole repo,
which is a likely reason the deployments are slow (not measured).

- `compose_alerts.py`: when ALERTS_PAGE_URL is set, the click / "View all" link ends in `?r=<run stamp>` (`&r=` if it already
  has a query), unique per push. Each run also writes `latest_run.json` ({"run": "<run stamp>"}) beside the page.
- `render_alerts_html.py`: the page records its own run in `<meta name="fin-run">`. If the URL's `r` is NEWER than the page's run,
  an amber banner says the newer run is still being published and the page polls the tiny `latest_run.json` (cache-busted)
  every 20 s for up to 30 min, then reloads once with a fresh URL when the wanted run appears (tap the banner to retry now).
  An older or missing `r` does nothing, so tapping an old notification never triggers it.
- `.github/workflows/intraday.yml`: adds `latest_run.json` to the files committed each run.
- `.nojekyll` (new, repo root): tells GitHub Pages to skip the Jekyll build. Expected to shorten each deployment; the effect is
  not measured. Only applies while Pages is deployed from a branch (the current setup); the md files in the repo are then
  served as plain text instead of being passed through Jekyll.
- Known limits: if the host takes longer than 30 min, or the commit step fails, the banner stays until tapped; the guard cannot
  help when ALERTS_PAGE_URL is empty (the link then opens latest_alerts.md in the repo).
- Not changed, for later: the push still goes out before the commit. Also noted: .gitattributes marks latest_alerts.md
  `merge=ours` and has no rule for latest_alerts.html; during `git pull --rebase` "ours" is the upstream side, so if both sides
  ever changed these files the older upstream copy would win (only possible if something else commits them mid-run).

## 2026-11-11 (card reference guide: fin_card_guide.html)
Built on the live `main` as fetched 2026-11-11 (commit hash not captured). Base hash (sha256, first 12):
CHANGELOG.md affbcd11374c. New file `fin_card_guide.html`; no scan, ranking or alert-page code changed.
Tested offline: tag balance and that every tappable item has exactly one explanation panel (49 each); tap / tap
again / several-open / Close-all behaviour in a simulated browser (jsdom); the sample card's points add up
(Fundamentals +1.86, Technical +1.29, News +0.70, raw 3.85, minus two flags = 2.85). NOT tested: how it looks on a
phone (no browser was available).

Why: the alerts page shows many data points (signals, points chips, extension flags, warnings, tiers, trade plan)
and it was hard to tell what each one is and whether it changes the rank.

- `fin_card_guide.html`: standalone page (no external files) with ONE fictional sample card (SAMP) in the same
  style as latest_alerts.html. Every data point on it is tappable: a panel shows What it is / Effect on rank / How
  it shows up, plus a pill (adds points, -0.50 flag, not scored, label only); tap again to hide, "Close all"
  resets. Below the card, a glossary covers data points the sample does not show (other signals, other warnings,
  sharp-drop verdicts, tiers, Fresh chip, stripe colours, No price check, Back tag). All thresholds were read from
  config.py and the scan scripts as of this date (e.g. 0.6 decay per extra finding, -0.50 per flag, 10% / 30% tiers,
  25% extended-above-50-day-MA, 3-day earnings-reaction window, 1.0 / 2.0 ATR chase tests, entry +/-0.25 ATR, stop
  1.5 ATR, take-profit 0.5 ATR, 2:1 full target, $5,000 sizing). If any of those change, this page must be
  updated with them (it is static text, not generated from config at run time).
- Open item noticed while reading config.py: the comment on EARNINGS_REACTION_DAYS says the flag "never excludes
  or re-ranks", but compose_alerts.py counts "just reported earnings" as an extension flag (-0.50, and below
  flag-free names). The guide describes the code's actual behaviour; the comment is stale.

## 2026-11-11 (flag-free names rank first + per-bullet score points on every card)
Built on the live `main` as fetched 2026-11-11 (commit hash not captured). Base hashes (sha256, first 12):
compose_alerts.py d137779410f3, config.py 7f1643a1edc3, signals_store.py b21f3be3cca6,
technicals_scan.py 707703c51f61, fundamentals_scan.py bd0421f23757, drop_check.py 0094a97d1576,
render_alerts_html.py ecb6f2490583, CHANGELOG.md 11b5b8cca600. This render_alerts_html.py ALSO contains the
"alerts page" fix in the entry below, so it replaces any earlier copy of that file.
Tested offline: compile; an end-to-end run of the real compose_alerts.main() against a copy of the repo with
mocked prices/news and six crafted tickers (clean, flagged, no per-finding data, sharp drop): the order,
markdown, push text and rendered page were all inspected, and the same run with RANK_CLEAN_FIRST = False
reproduced the old order (the CoreWeave-style #1); points sum to each category's strength (TXN example
3.39 matches the hand calculation); backfill_features.parse_run returns identical results with and without
the new markdown lines; merge_signals_state keeps the new field. NOT yet seen in a live run: the scans
actually writing per-finding data, and the page with real data.

Why: (1) CoreWeave ranked #1 while carrying earnings-reaction and chase-risk flags because ranking sorted by
signal COUNT first (it had 3 signals, everyone else 2) and the flag penalty (0.5 each) only reordered names
with the same count. (2) It was hard to tell why a ticker ranked where it did: bullets are findings inside
a category, a "signal" is a category, and only the category's combined strength was stored.

- Ranking (`config.py`, `compose_alerts.py`): new `RANK_CLEAN_FIRST = True`. Sort key is now
  (flag-free first, signal count, strength minus EXTENSION_PENALTY per flag, daily tiebreak), at both sort
  sites. Flagged names stay in the list, tiered Extended, but sit below every flag-free name, so the top-20
  push is mostly flag-free names (flagged names only fill spare slots). Set it to False to restore the old
  order. Known edge: the priced block (top PRICED_TOP_N) is still ranked above names never price-checked,
  so a chase-flagged name inside that block can sit above an unpriced flag-free name past rank PRICED_TOP_N.
  The scorecard's raw-vs-adjusted shadow check now compares against this ordering.
- Per-finding data (`signals_store.py`, `technicals_scan.py`, `fundamentals_scan.py`): `record_signal` takes
  optional `parts` (the individual findings and their raw strengths) and stores them with the signal;
  new `weighted_parts()` computes each finding's points with the same 0.6 decay as `combine_strengths`, so a
  category's points always add up to its strength. Technical and Fundamentals now pass their findings. News
  and Short Interest are single-finding and need no saved parts. Signals recorded BEFORE this change have
  no parts, so those cards show the category subtotal only until the next scan rewrites them (technical:
  next intraday run; fundamentals: next daily scan).
- Markdown (`compose_alerts.py`): each card gets one new bullet, `- **Score breakdown**: ...`, listing each
  category's subtotal and each finding's points (strongest first). It is deliberately a SEPARATE bullet:
  backfill_features.py and features.py match the Technical / Fundamentals / News lines by exact label and
  text, so those lines are unchanged. The `_Scoring:` line now states the order and the penalty, and a new
  `_Points:` note explains the decay. The trade plan is now the LAST bullet of every card in the markdown
  and in the push (the "Expected timeframe" line stays attached under it).
- Page (`render_alerts_html.py`): each scored bullet shows its points as a blue chip and each category
  shows its subtotal; the extension-flag line says each flag subtracts the penalty; warning callouts are
  tagged "rank -0.50" (earnings reaction, extended / RSI-overbought / chase cautions) or "not scored"
  (earnings quality, other cautions, sharp-drop labels); the legend explains points and order.
- `drop_check.py`: the "unclear" verdict now uses a yellow circle instead of the warning sign, because the
  warning sign made backfill_features count it as a news caution. Verdicts are still display-only and do not
  change rank: a "stay away" name that is otherwise clean still ranks normally (open item).

## 2026-11-11 (alerts page: trade plan always last, scored News stays with signals, drop callout)
Built on the live `main` as fetched 2026-11-11 (commit hash not captured). Base hashes (sha256, first 12):
render_alerts_html.py ecb6f2490583, CHANGELOG.md 11b5b8cca600. Only the styled page (latest_alerts.html)
changes: latest_alerts.md, the ntfy push, scoring and ranking are untouched.
Tested offline: compile; the new renderer run over the live latest_alerts.md (all 1,197 cards render, none
has anything after the trade plan; before, CoreWeave's card did); CoreWeave's card re-rendered; the three
sharp-drop bullets rendered as callouts in a synthetic file. NOT yet seen: the next live run's page.

Why: on CoreWeave's card the scored News headline appeared at the very bottom, under the trade plan, inside a
block titled "News (context, not scored)", while the card header said 3 signals. Cause: parse_md sent
every bullet whose label starts with "NEWS" to the context-only block, so the scored "News" signal was pulled
out of the signals list and relabelled; two different entries (scored "news" and unscored "news_neutral")
were merged under the not-scored title. The markdown file and the scoring were always correct.
A second flaw, introduced by the 2026-11-10 drop_check change: the page parser did not recognise the
"stay away" / "possible dip" bullets (their icons are not the warning sign), so they would have shown as raw
text with literal asterisks below the trade plan. Fixed here.

- `render_alerts_html.py`: (1) only "News (context, not scored)" goes to the context block; the scored
  "News" signal is shown with Fundamentals / Technical. (2) New card order: signals, context news,
  sharp-drop callout, warnings, other lines, TRADE PLAN LAST (always the final block). (3) Sharp-drop
  bullets get their own callout: red = stay away, blue = possible dip, amber = unclear; they also count in
  the card's warning chip.
- Card order is now: summary header, signals (scored), context news, sharp-drop callout, warnings (earnings
  quality / earnings reaction / caution), trade plan.

## 2026-11-11 (alerts page: trade plan always last, scored News stays with signals, drop callout)
Built on the live `main` as fetched 2026-11-11 (commit hash not captured). Base hashes (sha256, first 12):
render_alerts_html.py ecb6f2490583, CHANGELOG.md 11b5b8cca600. Only the styled page (latest_alerts.html)
changes: latest_alerts.md, the ntfy push, scoring and ranking are untouched.
Tested offline: compile; the new renderer run over the live latest_alerts.md (all 1,197 cards render, none
has anything after the trade plan; before, CoreWeave's card did); CoreWeave's card re-rendered; the three
sharp-drop bullets rendered as callouts in a synthetic file. NOT yet seen: the next live run's page.

Why: on CoreWeave's card the scored News headline appeared at the very bottom, under the trade plan, inside a
block titled "News (context, not scored)", while the card header said 3 signals. Cause: parse_md sent
every bullet whose label starts with "NEWS" to the context-only block, so the scored "News" signal was pulled
out of the signals list and relabelled; two different entries (scored "news" and unscored "news_neutral")
were merged under the not-scored title. The markdown file and the scoring were always correct.
A second flaw, introduced by the 2026-11-10 drop_check change: the page parser did not recognise the
"stay away" / "possible dip" bullets (their icons are not the warning sign), so they would have shown as raw
text with literal asterisks below the trade plan. Fixed here.

- `render_alerts_html.py`: (1) only "News (context, not scored)" goes to the context block; the scored
  "News" signal is shown with Fundamentals / Technical. (2) New card order: signals, context news,
  sharp-drop callout, warnings, other lines, TRADE PLAN LAST (always the final block). (3) Sharp-drop
  bullets get their own callout: red = stay away, blue = possible dip, amber = unclear; they also count in
  the card's warning chip.
- Card order is now: summary header, signals (scored), context news, sharp-drop callout, warnings (earnings
  quality / earnings reaction / caution), trade plan.

## 2026-11-10 (sharp-drop check on pushed picks + offering/dilution news keywords)
Built on the live `main` as fetched 2026-11-10 (commit hash not captured). Base hashes (sha256, first 12):
news_scan.py c564e4beb353, compose_alerts.py 73f04ad934a6, intraday.yml e61d4008f17e,
.gitattributes 50b8070f3cb0, CHANGELOG.md 449735582c2e. drop_check.py is a new file.
Tested offline: compile + YAML checks; the real repo modules imported with the patched compose_alerts.py
and format_ticker_line rendered with and without a drop; the verdict logic (offering found -> stay away,
no news + intact trend + rebound/market selloff -> possible dip, a failed data source -> unclear);
assess_drop with mocked EDGAR / Finnhub / yfinance (trigger, verdicts, once-a-day log). NOT yet seen in a
live run: the real EDGAR, Finnhub company-news and yfinance calls, and a full compose_alerts.main().

Why: a top-ranked pick (FA) stayed #1 while down ~8% on news of a 15M-share offering. Review of the code
found four causes: (a) bearish news is display-only by design, so it can never lower a rank; (b) the
bearish keyword list had no offering/dilution phrases; (c) news_scan only reads general feeds (Finnhub
general, Yahoo, CNBC, MarketWatch) with a 40-minute window, and offerings are usually press releases or SEC
filings, often after the close or premarket; (d) the only price caution (chase risk) fires on UP moves
only, and fundamentals / short-interest signals stay active until their validity window ends.

- `drop_check.py` (new): for each PUSHED pick that is down >= 1.5 ATR or >= 5% vs the prior close, runs a
  diagnosis and labels it STAY AWAY / POSSIBLE DIP / UNCLEAR. Checks: SEC EDGAR filings from the last 3 days
  (424B4/424B5 offering prospectuses, and 8-K items 1.03, 1.05, 2.05, 2.06, 3.01, 4.01, 4.02, 5.02), Finnhub
  company news from the last 48 hours (bearish by the same keyword list as news_scan), SPY's move today,
  the 200-day average, and where today's close sits in the day's range. STAY AWAY = a company-specific bad
  event was found. POSSIBLE DIP = nothing bad found, price above the 200-day, and either SPY is down >= 1%
  (stock not > 3 points worse than SPY) or the stock is closing in the upper half of the range. UNCLEAR =
  everything else, and also whenever EDGAR or Finnhub failed (so "no bad news" can't be confirmed).
  DISPLAY-ONLY: it never changes rank or tier. Every failure path returns nothing / "unclear"; it cannot
  break the push. Each flagged symbol is logged once per ET day to `drop_checks.jsonl` (inputs + verdict)
  so the verdicts can be backtested later, the same forward-logging idea as the screen-criteria log.
- `compose_alerts.py`: imports drop_check; computes `drop_infos` once for the push list (right after
  tiers are assigned); `format_ticker_line` takes `drop_info` and adds one bullet after the chase caution;
  the same line is written to latest_alerts.md. The per-run history snapshots and daily_pushes records
  are unchanged.
- `news_scan.py`: BEARISH_KEYWORDS gains offering/dilution phrases ("public offering", "secondary
  offering", "stock offering", "share offering", "proposed offering", "prices offering", "pricing of
  public offering", "pricing of upsized", "selling stockholders", "dilution", "dilutive", "at-the-market",
  "share sale", "convertible senior notes"). Plain "offering" is deliberately excluded. Bearish headlines
  are still caution-only, not scored.
- `.github/workflows/intraday.yml`: passes the `SEC_USER_AGENT` secret to the compose step and adds
  `drop_checks.jsonl` to the files committed each run.
- `.gitattributes`: `drop_checks.jsonl merge=union` (append-only log; keeps both sides on a rebase).
- Setup needed: add an Actions secret `SEC_USER_AGENT` (e.g. "Fin YourName you@email.com"). SEC asks for a
  contact in the User-Agent. Without it the code falls back to a placeholder address and EDGAR may refuse.
- Known limits: "no bad news found" is not proof there is none; daily bars cannot see a premarket gap;
  volume / candle-shape inputs use the in-progress bar mid-session; sector ETF comparison is not included
  (SPY only). Next step after 4-6 weeks of logs: backtest each verdict bucket with swing_backtest.py and only
  then consider letting STAY AWAY demote rank.

## 2026-11-05 (trade data moved to a separate private repo)
Built on live `main` (commit 2dc0edf). Base hashes (sha256, first 12): position_monitor.py
0a3a705777cf, trade_drawdown_report.py b99da6db493d,
swing_backtest.py 1dcd5db04e4d, trade_drawdown.yml 1f5ae684856f,
swing_backtest.yml 7dd76da8ed54; config.py and intraday.yml are the files already listed
in earlier entries today, now at newer versions.
Tested offline with mocked prices: quiet logs and private writes for all three scripts, the
missing-data warning and once-a-day push, and that local runs without FIN_PRIVATE_DIR behave exactly
as before. The workflows were only YAML-validated; they have not run against a real private repo yet.

Why: this repo is public, so open_positions.json (symbols, prices, share counts, dates) and the
files derived from it were readable by anyone, and so are the Actions logs of a public repo.
GitHub cannot hide one file inside a public repo, and making the whole repo private would cap free
Actions minutes and disable Pages, so trade data now lives in a second, private repo.

- `config.py`: `FIN_PRIVATE_DIR` (env, empty = old behavior), `QUIET_TRADE_LOGS`, and
  `OPEN_POSITIONS_FILE` now points into that directory when it is set.
- `position_monitor.py`: reads the trade log from the private checkout. While it is set, nothing
  about positions (symbols, prices, P&L, yfinance error text) goes to the log. If the private data
  can't be read it logs a `::warning::` annotation and sends ONE high-priority push per ET day
  ("Position monitoring is OFF") instead of silently skipping. `position_monitor_state.json` stays in
  this repo (it holds only opaque trade ids and condition names).
- `trade_drawdown_report.py` / `swing_backtest.py`: read the trade log from, and write EVERY output
  to, FIN_PRIVATE_DIR (the swing outputs mix your trades into the summary and report, so all of
  them move). The console report is withheld in this mode.
- `.github/workflows/intraday.yml`: checks out the private repo (read-only use) with
  `continue-on-error`, so a missing or expired token can never stop the alerts; only position
  monitoring pauses, loudly. `trade_drawdown.yml` and `swing_backtest.yml` check it out, run with
  FIN_PRIVATE_DIR=private, and commit their outputs to the PRIVATE repo; their permissions on this
  repo dropped to read-only. Private repo name defaults to `<owner>/fin-private` (override with the
  `PRIVATE_REPO` repository variable); access is the `PRIVATE_REPO_TOKEN` secret (fine-grained
  token, Contents read/write on that one repo).
- `.gitignore`: ignores `private/`.
- Still public afterwards: older commits keep earlier versions of the moved files, older Actions
  logs show earlier per-position output until they expire, and this changelog names a few traded
  symbols (entries about the blank-entry-date trades and the drawdown report). See
  PRIVATE_DATA_SETUP.md for cleanup options.

## 2026-11-05 (extension-aware ranking, relative tiers, RSI overbought demoted to a caution)
Built on live `main` (commit 2dc0edf) plus the two 2026-11-04 change sets below. New base hashes
(sha256, first 12): technicals_scan.py e100c1f68d15, track_outcomes.py 67a1313cdfb9,
scorecard.py 8a99b63305b9. config.py, compose_alerts.py, features.py are the files already listed
below, now at newer versions (their original base hashes are unchanged below).
Tested offline: a full mocked run of compose_alerts.main() on 200 synthetic tickers (ranking, tiers,
.md, push, logged records, page parsing), unit tests of the new helpers, the RSI move through
evaluate_symbol, the page's JavaScript in jsdom, and a what-if on the real 1,201-ticker list.
Not yet seen in a live run.

Why: the 2026-11 scorecard review showed (a) the raw-strength ranking did not predict results
(top-quintile strength did worst), (b) picks carrying "extension" flags did clearly worse
(0 flags avg R +0.08, 1 flag -0.12, 2 flags -0.21, 4 flags -0.40; worse in both halves of the
window), (c) RSI overbought was scored as a POSITIVE signal (+0.4) and was the most common technical
finding (52% of picks, avg R -0.15), and (d) 992 of 1,201 tickers were labelled STRONG, so the label
meant almost nothing. All three are in-sample on ~10 weeks, one regime, with flags chosen after
seeing the data: treat as a hypothesis to be confirmed by the shadow check below, not a result.

- `technicals_scan.py`: RSI overbought is now a CAUTION ("pullback risk, not a buy signal"), never a
  scored finding. RSI oversold is unchanged. A ticker whose only technical finding was RSI overbought
  no longer has a technical category (1 of the 1,201 in the current list); 399 tickers carry the flag.
- `config.py`: EXTENSION_PENALTY = 0.5, STALE_ALERT_DAY = 5, EXTENSION_RUNUP_PCT = 5.0,
  STRONG_TOP_PCT = 0.10, MODERATE_TOP_PCT = 0.40 (all tunable; EXTENSION_PENALTY = 0 turns the
  ranking change off).
- `compose_alerts.py`: extension flags = extended above 50-day MA, RSI overbought, just reported
  earnings, stale alert (Day >= 5) [known for every ticker, used for RANKING] plus chase risk and
  already +5% since first alert [need a live price, used for the TIER and Extended filter].
  Ranking key is still (category count, strength, tiebreak) but strength is now raw minus 0.5 per
  flag. Only the priced block (first PRICED_TOP_N after the first sort) is re-sorted once price-based
  flags are known, so a name that was never price-checked can never leapfrog one that was.
  Tiers are relative, computed among CLEAN (flag-free) tickers each run: STRONG = top 10% (also needs
  the old absolute floor AND a live price check), MODERATE = on to 40%, WATCH = rest; any flagged
  ticker is EXTENDED whatever its score. The old conviction_tier() is kept as the STRONG floor.
  Push header tags: STRONG / Moderate / Watch / Extended; the push title counts new-STRONG.
  latest_alerts.md: header shows adjusted strength with "(raw X, N extension flags)" when flagged, a
  new "Extension flags" bullet, and a `_Scoring:` marker line so the page knows the file is new-format.
- Shadow logging: every pushed record now also stores `adj_strength`, `ext_flags` and `old_tier`
  (`strength` stays RAW for continuity; `tier` is the NEW tier). `track_outcomes.py` carries them
  into outcome_history.json.
- `scorecard.py`: new "Shadow score check" section (top third by raw vs adjusted strength, 0 vs 1+
  flags, new tiers). Shows "insufficient data" until 90 picks carry both scores.
- `features.py`: new tag `caut:rsi_overbought`; `tech:rsi_overbought` stays for old records only.
- `render_alerts_html.py`: understands the new header, the "Extension flags" bullet and the
  EXTENDED/WATCH tiers (new Watch filter pill); with new-format files Fresh/Extended come straight
  from the logged flags, older files still use the heuristics.
- Behavior changes to expect: far fewer STRONG (what-if on the current list: 79 of 1,201 vs 992, and
  fewer still until more names are price-checked), most of today's top 20 drop out of the top 20, the
  push is mostly clean names, qualifying counts shift slightly. Tail names (beyond the priced block)
  never get STRONG.
- Open items: strength weights themselves are untouched; the "poised to break out" setup detector
  (tight range near resistance, volatility contraction) is not built; thresholds are not tuned.

## 2026-11-04 (styled alerts page + priced tier beyond the push cap)
Second change set on top of the earnings-reaction / recent-IPO entry below; same base commit
(2dc0edf). New-file hashes n/a. Base hashes: intraday.yml dc644625efec,
.gitattributes 50b8070f3cb0; config.py, compose_alerts.py, fundamentals_scan.py,
features.py are the already-listed files, now at their newer versions.
Tested offline: renderer against the real 1,201-ticker latest_alerts.md (all 1,201 cards and all
3,021 bullets preserved, 20 trade plans parsed into the grid), a visual render of sample cards,
and the extra-tier fetch with mocked batches (failed batch isolated, time budget honored).
Not yet seen in a live run: the Yahoo fetch timing for the extra tier.

- NEW `render_alerts_html.py`: turns latest_alerts.md into a self-contained latest_alerts.html
  (no external fonts/scripts). ntfy-style cards with a tier/warning-colored stripe, sectioned
  Signals / warning callouts (red = chase risk, amber = other cautions, blue = info) / Trade plan
  grid / muted news; sticky header with counts, filter pills (All, Strong, Moderate, Trade plan,
  No warnings), ticker/name search, expand/collapse all. Top 20 cards start expanded. Palette and
  pill/rounded-card shapes follow the Yarrow EHR and Survivor apps; light/dark follows the phone.
  Markdown stays the source of truth: unknown bullet labels render as generic rows, never dropped.
  Also runs standalone: `python render_alerts_html.py`.
- `compose_alerts.py`: writes latest_alerts.html right after latest_alerts.md (try/except, can
  never affect the alert, push or .md). New `fetch_extra_tier()` prices ranks 21..PRICED_TOP_N in
  best-effort batches (no individual retries, time budget) so those entries also get the trade
  plan, chase caution and Recent IPO flag in latest_alerts.md. The top-20 fetch runs first and is
  unchanged. `fetch_prices_and_atr()` gained an optional `max_retries` arg (default unchanged).
  `[timing]` lines in the Actions log show what each fetch cost. ntfy click-through uses
  ALERTS_PAGE_URL when set, otherwise the .md link as before.
- `config.py`: `PRICED_TOP_N = 60` (set to 20 to turn the extra pass off), `PRICED_BATCH_SIZE = 30`,
  `PRICED_EXTRA_TIME_BUDGET_SECONDS = 120`, `ALERTS_PAGE_URL` (env, empty by default).
- `fundamentals_scan.py` / `compose_alerts.py`: reaction and IPO caution sentences no longer contain
  a semicolon (the page splits the combined earnings-quality line on "; ").
- `.github/workflows/intraday.yml`: commits latest_alerts.html; passes the optional ALERTS_PAGE_URL
  repo variable. `.gitattributes`: `latest_alerts.html merge=ours` like the .md.
- `render_alerts_html.py` (follow-up, same day): filters are now multi-select (tap several to
  combine). New filters: Fresh setup and Extended, alongside Strong, Moderate, Trade plan, No
  warnings, plus Clear. Strong/Moderate combine as "either"; everything else combines as "and";
  Fresh and Extended are opposites so picking one unpicks the other. Extended = any of: extended
  above 50-day MA caution, RSI overbought, chase caution, earnings-reaction caution, or already
  +5% since the first alert. Fresh = not extended and a young alert (no streak tag, or Day <= 4).
  Both are display-only, defined from scorecard findings, thresholds at the top of the file
  (FRESH_MAX_DAY, EXTENDED_RUNUP_PCT). They use data that exists for every ticker, so they no
  longer depend on whether a price was fetched; the chase caution just adds to Extended when it
  exists. Card stripe now follows that status (red chasing, amber extended, green fresh, blue
  neither) instead of the Strong/Moderate tier, and cards with no price check get a dashed
  "No price check" chip so a missing check never looks like a passed one. Tested by running the
  page's real JavaScript in jsdom against the 1,201-ticker file.
- `render_alerts_html.py` (follow-up): "Hide filters / Show filters" toggle collapses the stats, filter
  pills and legend so only the title row stays pinned; the button shows how many filters are on
  while collapsed, and filtering keeps working. Remembers the choice via localStorage (not
  verified in a real browser, only in jsdom).
- Ranks 61+ still have no trade plan, chase caution or IPO flag (only the earnings-reaction and
  existing cautions, which need no price fetch).

## 2026-11-04 (post-earnings caution + recent-IPO flag)
Built from live `main` (commit 2dc0edf, pulled 2026-11-04). Base file hashes (sha256, first 12):
config.py 2abb66f9cc9a, fundamentals_scan.py 76700ba2c70e,
compose_alerts.py b77c89b18955, features.py 2c9ff503df92.
Tested offline with mocked earnings-calendar and yfinance data (reaction map, feature tags,
IPO-age helper, push-line rendering); not yet seen in a live run.

Why: LIFE (public since 2026-01-29) alerted the day after its Q3 report, on the gap-up to a new
all-time high, and was back below the pre-earnings close within 48 hours. Fin already scored the
earnings beat but had nothing that said "you are inside the reaction window", and nothing that
said the company is newly public.

- `config.py`: new `EARNINGS_REACTION_DAYS = 3` (must stay <= EARNINGS_RECENCY_DAYS) and
  `RECENT_IPO_DAYS = 365`, `IPO_LOCKUP_DAYS = 180`. Thresholds are starting points, not tested.
- `fundamentals_scan.py`: `build_earnings_surprise_map()` now returns a third map and records a
  caution for any eligible symbol that reported 0-3 calendar days ago with a printed EPS (beat OR
  miss). It has its OWN category, `earnings_reaction`, shown as the "Earnings reaction" warning,
  separate from the margin-quality "Earnings quality" warning. No scoring effect; recorded every
  run and cleared once the report ages out of the window. A same-day report that has printed
  replaces the "scheduled today" caution; one that has not printed stays "scheduled". No extra
  API calls (same bulk calendar call). Call site unpacks 3 values now.
- `config.py` (also): `"earnings_reaction"` added to `SIGNAL_VALIDITY_HOURS` (same 5-day window as
  earnings_quality; the daily clear is what actually ends it).
- `compose_alerts.py`: new `fetch_first_trade_dates()` (one batched yfinance weekly full-history
  download for the shortlist only, first bar = first trade date; failure = no flag) and
  `format_recent_ipo_caution()`. Names public < 365 days get a "Recent IPO" warning bullet in
  the push and in latest_alerts.md; inside 180 days it also mentions the lock-up window.
  Display-only: never excludes or re-ranks. Like the trade plan and chase caution, it only covers
  the shortlist (top TOP_N_ALERTS = 20); names ranked below that get no IPO flag.
- `compose_alerts.py` (also): `EARNINGS_REACTION_CATEGORY` added to `CAUTION_STYLE_CATEGORIES`
  with label "Earnings reaction" (push and latest_alerts.md pick it up automatically).
- `features.py`: new tags `caut:post_earnings` and `caut:recent_ipo`, so the scorecard can test
  whether either flag separates outcomes. New `recent_ipo_flagged` argument (default None).
- Not done (needs price levels): "wait for a close above the pre-earnings close" is only
  advice in the caution text for now, not a computed check. Candidate next step.
- Limits: weekly bars put the IPO date within ~7 days of the true first trade; spin-offs and
  relistings can show a short history; a ticker yfinance cannot fetch simply gets no flag.

## 2026-10-22 -- swing_backtest.py: replay of your own logged trades

Files: swing_backtest.py (replace), .github/workflows/swing_backtest.yml (replace; adds
swing_backtest_my_trades.csv to the commit list). trade_drawdown_report.py is unchanged.

- New section "Your logged trades replayed under the same rules": reads open_positions.json
  and, for each trade with an entry date, replays your real entry price/date under rules A
  (take-profit +0.5 ATR, stop 1.5 ATR, inactivity stop, 7-day max) and D (no stop), with
  ATR = simple 14-day average true range the day before entry. Compares with what you did
  (net %, days held, worst dip, whether Fin's stop level was reached), and shows each
  trade's rank among that day's Fin first-alerts plus Fin's top pick that day under rules A.
- Writes swing_backtest_my_trades.csv; summary also added to swing_backtest_summary.json
  ("your_trades_replayed") and swing_backtest.md.
- Overlaps with trade_drawdown_report.py (worst dip, stop reached); that report is kept.
- Tested offline only (ATR unit test, replay of the real 19-trade log on synthetic prices).

First live results of the base backtest (2026-10-22 run, 1,765 first-alerts): top-1/day
account under rules A: 50 trades, 74% win, -$5.26/trade; full target (B): +$2.13/trade;
no stop (D): +$12.89/trade (50 trades, noisy).


2026-10-21 -- New: swing_backtest.py (what if an API acted on Fin alerts?)
New files (no existing file changed): swing_backtest.py (repo root),
.github/workflows/swing_backtest.yml (workflow_dispatch only).
Outputs: swing_backtest_trades.csv, swing_backtest_summary.json, swing_backtest.md.
Replays every first-alert-of-the-day per symbol from outcome_history.json (Aug 13 on)
and daily_pushes.json against real daily bars (yfinance). Rules: Fin's stop
(STOP_ATR_MULT x ATR below entry); take-profit (TAKE_PROFIT_ATR_MULT x ATR) or the
full 3-ATR target; INACTIVITY stop (default: after 3 closes, if no close outside
+/-0.25 ATR of entry, sell at the close); 7-trading-day max hold; $3,500 position;
0.10% round-trip cost (assumption).
Entry timing: regular-session alert fills at price_at_push with exits checked from the
NEXT day; pre-open/weekend/after-close alerts fill at the next session's open.
Conservative conventions: stop counts first if a day touches both; gaps fill at the open.
Two views per scenario: "all" first-alerts (alert quality) and a "top1" account
(max 1 new position/day by Fin strength, max 5 open, no duplicate symbols).
Scenarios: A take-profit+stop+inactivity (base); B full target; C no inactivity stop;
D no stop (diagnostic for "hold through dips"). Plus an inactivity-rule sensitivity
grid and a cost sensitivity -- in-sample, do not tune on them.
Not replayed: your manual screen (Barchart/Google consensus, Snowflake, earnings
reaction) -- needs point-in-time data to avoid look-ahead.
Tested offline only (14 unit tests on synthetic bars covering every exit path and
entry timing, plus an end-to-end run on fake prices). First live run needs watching.
First read from existing path-tracked outcomes (450 first-alert symbol-days, Fin's own
tracking, no inactivity rule, no costs): take-profit reached before the stop 64.7% of
the time vs ~75% break-even; avg -0.91%/trade (about -$32 per $3,500). Top-1/day by
strength: 9 take-profit / 4 stop over 13 days (about break-even, tiny sample).

# Changelog

Manual code/config changes only — automated data commits (scans, trade log
syncs) are not logged here. Check this file at the start of any work
session before diagnosing or re-fixing something, since commit messages
for automated runs all look identical and won't show what's already
been touched.

## 2026-10-13 (neutral news no longer scores)
Built from live `main` (news_scan.py, config.py, compose_alerts.py pulled
2026-10-13; compose_alerts.py also carries the 2026-10-12 price/ATR changes).
Tested with mocked headlines and by re-scoring the published
`latest_alerts.md` (15:37 ET run); not yet seen in a live run.

Why: the 10-13 ASTS alert showed the headline "AST SpaceMobile's stock is
feeling the heat from SpaceX's wireless plans" as a positive **News** signal.
`classify_headline_sentiment()` is a keyword check, and that headline matched
neither list, so it was called "neutral". Neutral headlines were recorded
under the scored `news` category, which made ASTS 3 categories / strength 2.10
= STRONG. Without that line it is 2 categories / 1.40 = Moderate.

- `news_scan.py`: neutral headlines are now recorded under a new
  `news_neutral` category (shown on the alert, never scored). Only a headline
  that matches the bullish list is recorded as a scored `news` signal.
  Bearish still goes to `news_caution`, and bearish still wins if sources
  disagree. The run log summary now reports bullish / caution / neutral counts.
- `news_scan.py`: bearish keyword list widened with decline/pressure phrasing
  ("feeling the heat", "under pressure", "under fire", "threat(ens)", "slides",
  "slumps", "tumbles", "sinks", "falls", "drops", "sell-off", "disappoints",
  "setback", "outage", "delay(s)(ed)", "fined", "slashes", "cuts forecast /
  outlook / price target", "lowers guidance / outlook", "short seller / report",
  "SEC charges"). Generic words like "falls" and "drops" can mis-fire; a
  false bearish only moves a headline to a warning line, it never adds score.
- `compose_alerts.py`: new `NEWS_NEUTRAL_CATEGORY`, excluded in
  `score_ticker()` (so it can't count toward `MIN_SIGNAL_CATEGORIES` or the
  STRONG tier) and labelled "News (context, not scored)" in the push and in
  `latest_alerts.md`.
- `config.py`: add `"news_neutral": 8,` to `SIGNAL_VALIDITY_HOURS` (same 8-hour
  window as `news`). Done as a one-line edit, not a file replacement. If it is
  missing, the neutral line simply lives 24 hours instead of 8.
- Effect on the 10-13 alerts (807 qualifying; only 5 had a News line):
  ASTS STRONG -> Moderate with a News caution warning; DB stays STRONG (2
  categories, 2.07); FUN, AI, and Z would drop below 2 categories and stop
  alerting. FUN ("Six Flags' stock slumps toward 16-year low") now reads as
  bearish. AI and Z were ticker-symbol false matches (a Meta/AI-model story and
  "Gen Z renters"), not real company news.
- Going forward `features.py` "news" tags and outcome stats only cover
  bullish-headline pushes; earlier history includes neutral ones.
- Not changed, worth a look: single/short-letter ticker symbols (Z, AI) still
  match unrelated headlines. They no longer score, but they still display.
- Signals already stored under `news` before this change expire on their
  normal 8-hour window, so the old behavior can show for up to 8 hours after
  deploy.

## 2026-10-12 (Fin Trade Log: ticker edit, and how the app works)
The Trade Log is a single-file HTML app, `Fin_Trade_Log.html`, kept on Greg's
device. It is NOT in this repo. This entry records how it functions, since
nothing else does. Only the Edit flow was changed today (see "Change").

Why: ISNW was entered instead of INSW and Edit could not change a ticker, so
the drawdown report showed "no price data" for that trade. Edit also could not
set an entry date, so the three older trades with a blank entry date (PSIX,
ETOR, one A) could not be fixed either.

Change (only `editTrade()` was touched; the rest of the file is identical):
- Edit now asks, in order: ticker, entry price, shares, entry date, and for
  closed trades exit price and exit date. Ticker is trimmed and uppercased and
  must match letters/digits/"."/"-" (1-10 chars, starting with a letter, so
  BRK.B works). Entry date must be YYYY-MM-DD, or blank to keep the current
  one. A bad ticker or date shows an alert and changes nothing. Cancel at any
  prompt before the last abandons the edit with nothing changed.
- The trade's id, notes, status and exit data are kept when the ticker is
  renamed, so nothing needs to be deleted and re-added.
- Tested by running the edit function in Node (rename a closed trade, blank
  date keeps old, fill a missing entry date, invalid ticker, invalid date,
  cancel at first prompt, cancel mid-way, open trade). Not yet tried in a
  browser on the device.
- After an edit, the normal save triggers a GitHub sync, which writes the
  corrected symbol to `open_positions.json`. Re-run "Trade drawdown report"
  afterwards.

How the Trade Log works:
- Storage: the browser's localStorage, key `trades` (a JSON array). Per
  device and browser; clearing site data erases it, and opening the file in a
  different browser or from a different location can show an empty log.
  Export is the backup.
- Trade record: `id`, `symbol`, `entryPrice`, `shares`, `entryDate`, `notes`,
  `status` (open/closed), `exitPrice`, `exitDate`.
- Add Trade form: symbol (uppercased), entry price, shares, entry date
  (defaults to today), notes. New trades start as open.
- Close: type the exit price in the open trade's row and tap Close. Sets
  status closed, `exitPrice`, and `exitDate` = today.
- Edit: prompts described above. Notes are not editable.
- Del: removes the trade immediately, with no confirmation.
- Summary cards: realized P&L (sum over closed trades), open position count,
  open cost basis.
- P&L Over Time chart (Chart.js 4.4.1 from cdnjs, so the chart needs internet
  but the trade list does not): Daily (last 30 days), Weekly (52), Monthly
  (12), Yearly, YTD. Trades are bucketed by exit date (entry date if there is
  no exit date). Four widgets for the selected period: period P&L, average
  P&L per trade, win rate, trades closed.
- Trade table: filter All / Open / Closed; open trades first, then by date
  descending. Columns: symbol (+ notes), status, entry price/shares/date,
  exit price/date, P&L in $ and %.
- Export downloads `fin-trades-export-YYYY-MM-DD.json` containing
  `{exportedFrom, exportedAt, trades}`. Import accepts that file (or a bare
  array), skips rows missing symbol/entryPrice/shares, and REPLACES the whole
  log after a confirmation.
- GitHub sync: after every save (add, close, edit, delete, import) and on
  "Sync now", the app reads the current sha of `open_positions.json` and PUTs
  the full `{exportedFrom, exportedAt, trades}` to `main` in
  njdfan1711-cpu/Fin, using a fine-grained token (Contents: read and write)
  stored in localStorage as `gh_sync_token`. The status line shows the result.
  The file contains ALL trades, open and closed (the on-screen note says "open
  positions", which undersells it). The app is the source of truth: any manual
  edit to `open_positions.json` is overwritten at the next save.
  `position_monitor.py` and `trade_drawdown_report.py` read this file.
- Also: dark/light theme (localStorage `theme`) and a phone vs desktop layout
  chosen from the browser's user agent.
- Known quirks, not changed: new-trade and close dates use the UTC date, so
  closing a trade after about 8 PM Eastern records the next calendar day;
  Delete has no confirmation; the sync note text says "open positions".

## 2026-10-12 (price/ATR retry, trade drawdown report)
Built from live `main` (compose_alerts.py pulled 2026-10-12). Tested against
simulated Yahoo data only; first live run still to be checked in the Actions log.

Why: PENG ranked #7 on the 10-12 intraday push (15:37 ET) with no trade plan
and no chase/low-volatility caution. All three need price + ATR from
`fetch_prices_and_atr()`, so that ticker's data came back empty or unusable.
Cause could not be confirmed from here (no access to the run log); the two
candidates were a blank Yahoo batch result for PENG, or gap bars (NaN
High/Low) inside the 14-day ATR window, which made the whole rolling mean NaN
and silently dropped the plan.

- `compose_alerts.py` `compute_atr()`: drops bars with missing High/Low/Close
  before computing, so one gap bar no longer turns the ATR into None. Result
  on clean data is identical to before.
- `compose_alerts.py` `fetch_prices_and_atr()`: any ticker that comes back
  with no price, or a price but no ATR, from the batch call is now retried on
  its own (`period="3mo"`, capped at `MAX_PRICE_RETRIES = 15`). If the whole
  batch download throws, every ticker gets that retry. A ticker that still
  has a price but no ATR (e.g. a very new listing) is kept price-only, as
  before. Per-symbol parsing moved into new helper `_parse_price_atr()`; the
  prior-close / 5-day-close logic is unchanged.
- `compose_alerts.py`: every ticker missing after the batch is now logged by
  name with the reason, then logged again as "recovered on individual retry"
  or "STILL MISSING after retry". Search the Actions log for `price/ATR`.
  Closes the old "known gap" from the 9/24 entry (silent per-symbol skips).
- New `trade_drawdown_report.py` (repo root) + `.github/workflows/trade_drawdown.yml`
  (manual dispatch only). Reads `open_positions.json`, pulls daily bars, and
  commits `trade_drawdown_report.md`: per trade, worst dip below entry, closes
  under entry, Fin's default stop level (entry - `STOP_ATR_MULT` x ATR as of
  the day before entry), and whether price reached it while held. Entry and
  exit days use closes only (daily bars can't show intraday order), so the
  worst dip is never overstated. Trades with a blank `entryDate` in the log
  (PSIX, ETOR, one A) are skipped. Purpose: all 16 closed trades are wins, but
  holding through dips keeps would-be losses open, so this checks how deep the
  wins dipped and whether Fin's stop would have fired on any of them.
- Still open: `DEFAULT_POSITION_SIZE_USD` in `config.py` is still 3000 while
  live position size is ~3,500 (rising to ~4,700); it only affects the
  suggested share count. Delete stray `compose_alerts-1.py` if still present.

## 2026-10-08 (strict streaks, Back marker, NEW = never seen)
Built from live `main` (HEAD c62eb78, pulled 2026-10-08; the streak-tag batch
below verified live by file hash). Display only. Swing track only. Supersedes
the "gaps of up to 4 calendar days" streak rule in the entry below.

Why: that rule counted days pushed, tolerating missed days, so an on-again/
off-again ticker read as a long streak. On the real log (10-08), DHT (pushed
every day except 10-06) showed "Day 8" when strictly it is Day 2, HPE showed
Day 6 vs 3, PTC/PBR showed Day 3 vs 1; 4 of 20 tickers shown at Day 3+ had
broken runs.

- `daily_pushes.py` `symbol_history()`: a streak is now an UNBROKEN run of
  trading days ending the day before today; one missed day resets it. A
  "trading day" is any day with a key in the push log (weekends/holidays have
  no pushes and are skipped, so no holiday calendar). New return fields
  `ever_pushed` (anywhere in the retained log, today included) and `prev_run`
  (length of the most recent broken run). `prior_days`/`first_price`/
  `pushed_today` keep their names. Side effect: the scorecard's `age:` and
  `runup:` tags (via `compose_alerts.py` -> `features.py`) now use the strict
  streak too; they started collecting 10-07, so only a day or two of
  looser-rule data exists.
- `compose_alerts.py`: streak tag shown at Day 3+ (`STREAK_TAG_MIN_DAYS`
  unchanged) only for unbroken runs. New `\u21A9 Back (was Day N)` marker for a
  ticker whose previous run was N >= 3 and was broken by a missed day. Runs of
  1-2 days that broke get no marker. Applies to the ntfy header line and the
  `## N.` header in `alerts_history`.
- `compose_alerts.py`: NEW now means never pushed anywhere in the retained log
  (~10 days), so a ticker that dropped for a day and returned is no longer
  re-labelled NEW. The "N new" count in the push title uses the same rule.
- Replay on the push log: Day 3+ tags 16 of 28 tickers pushed 10-08 (was 20);
  DHT 10-07 -> "Back (was Day 6)"; HPE 10-08 -> Day 3; PTC/PBR -> no tag, not NEW.
- Caveats: the log keeps ~10 days, so streaks cap there; a workflow outage
  that leaves a trading day with no pushes at all breaks every streak that
  day (conservative).

## 2026-10-07 (streak tag + NEW logic fix)
Built from live `main` (HEAD b5454ef, pulled 2026-10-07; the scorecard-features
and pre-open-fix batches below verified live by file hash). Display only: no
ranking, trade-plan or signal changes. Swing track only.

Bug: the NEW tag meant "not pushed in the last DEDUPE_HOURS (12h)". Since the
overnight gap (4:36 PM -> next morning) is longer than 12h, every repeat ticker
was re-labelled NEW on its first push of the next day (and after weekends).
Example: Agilent (A) was pushed all day 10-05 and 10-06 (last 16:36 ET), yet its
first 10-07 push (10:36 ET) showed NEW. `alert_log.py` is a spam-control
timer, not a "have I seen this before" memory.

- `compose_alerts.py`: NEW now means never pushed in the current streak (no
  prior trading day, and not already pushed earlier today). The "N new" count
  in the push title uses the same rule. `was_recently_alerted` is no longer
  used here; `alert_log.py` and `mark_alerted()` are untouched.
- `compose_alerts.py`: new display-only streak tag, e.g.
  `📅 Day 8 (+11.1% since 1st alert)`, appended to the ntfy header line
  and to the `## N.` header of the GitHub `alerts_history` file, shown once a
  ticker has been pushed on `STREAK_TAG_MIN_DAYS` (3) or more consecutive
  trading days. "Day N" = prior streak days + 1; the % is current price vs the
  price at the streak's first push. A streak survives gaps of up to 4 calendar
  days (weekends/holidays). Only tickers that were actually pushed to ntfy can
  have a streak; the log keeps ~10 days (`DAILY_PUSHES_RETENTION_DAYS`), so
  displayed streaks cap around there.
- `daily_pushes.py` `symbol_history()`: rewritten to one pass over the log
  (now called for every ranked ticker, ~850) and now also returns
  `pushed_today`. Same `prior_days` / `first_price` keys as before.
- `config.py`: new `STREAK_TAG_MIN_DAYS = 3`.
- Replay against `daily_pushes.json`: A on 10-07 -> Day 3, not NEW;
  INSW on 10-07 -> Day 8, +11.7% since 1st alert.
- Upload check: `compose_alerts.py`, `features.py`, `daily_pushes.py`,
  `backfill_features.py`, `scorecard.py`, `scorecard.md` and `CHANGELOG.md` were
  byte-identical to the delivered builds; `outcome_features.json` had since been
  regenerated by the workflow (a superset of the delivered entries).

## 2026-10-07 (pre-open prior-close fix)
Built from live `main` (HEAD 2c15594, pulled 2026-10-07) and shipped in the
same upload as the 2026-10-07 scorecard-features batch below, so `compose_alerts.py`
and this changelog are cumulative (both changes). Swing track only.

Bug: `fetch_prices_and_atr` took `prev_close = closes.iloc[-2]`. Before the open
(and on weekends/holidays) yfinance has no bar for today, so `iloc[-1]` is the
last completed session and `iloc[-2]` is the close the day before it. Chase
risk then reported yesterday's move as "up X% today" and named a stale
"prior close" as the pullback level. Checked against `daily_pushes.json`:
39 of 41 pre-open pushes that were re-pushed later the same day had a
`prev_close` equal to the stale value; their pre-open price equalled the
correct `prev_close` seen after the open (e.g. NAT 10-05: $8.17 vs $8.42).
Trade-plan levels (entry/stop/target) use price and ATR only and were not affected.

- `compose_alerts.py` `fetch_prices_and_atr`: `prev_close` is `iloc[-2]` only
  when the last bar's date is today (ET); otherwise it is the last close, so
  the day change is 0 until a session exists. `close_5d` is unchanged.
- `compose_alerts.py` `format_chase_caution`: when there is no day move but the
  5-day run still flags, the caution reads "Chase risk: +X% over ~5 days (N ATR)
  ... consider waiting for a pullback" with no stale price level or "today" claim.
  Wording for in-session pushes is unchanged.
- Effect: pre-open pushes no longer get a day-move chase flag from yesterday's
  session (the 5-day trigger still applies), so some pre-open `caut:chase` tags
  will change. Historical stored `chase` fields and outcome entries are not
  rewritten; scorecard `caut:chase` rows mix old and new definitions until
  enough new pushes accumulate.
- Not changed / still open: `technicals_scan.py` takes `volumes.iloc[-1]` as
  "today's volume" and has the same possible last-bar assumption pre-open
  (not yet checked against data); the `time:`/`volhi:` tags skip pre-10:00 ET
  pushes for that reason.

## 2026-10-07 (scorecard features: volume timing, push time, signal age)
Built from live `main` (HEAD 2c15594, pulled 2026-10-07). Tag/logging only:
no ranking, trade-plan, caution-text or alert-content changes. Swing track only.

Why: the relative-volume ratio in `technicals_scan.py` is volume SO FAR today /
the 20-day average of FULL days, so it reads low mid-session (alert-history
medians: ~0.2-0.6x between 10:00-15:00 ET, ~0.9-1.0x only after the close).
The "new 52-week high on light volume" caution therefore fires on most highs
and says little about real volume. Raw ratio and thresholds are unchanged;
the scorecard can now test volume on a time-adjusted basis.

- `features.py`: new tags. `time:` (pre_open / open_hour / midday /
  late_session / after_close / closed, ET push time); `volhi:` (low_adj <0.8x,
  normal_adj 0.8-1.5x, high_adj >=1.5x: raw ratio parsed from the existing
  light/confirmed-volume text, divided by an approximate cumulative
  intraday-volume share; skipped before 10:00 ET); `age:` (new / recurring
  2-4d / stale 5d+ from prior push days) and `runup:` (<2% / 2-5% / >=5% since
  the first push of the current streak). The intraday curve is a heuristic,
  not measured from this repo. Also: the chase caution line in alert text now
  maps to `caut:chase` when backfilling from alerts_history (it previously
  fell into `caut:news_caution`). `extract_features` gained optional
  `asof`, `prior_push_days`, `runup_pct` args (all default None).
- `daily_pushes.py`: new read-only `symbol_history()` (prior push days in the
  current streak, gaps up to 4 calendar days; price at the streak's first push).
- `compose_alerts.py`: `build_push_features` takes `history`/`asof`;
  `symbol_history()` is called before `record_push()`. Stored push `features`
  now include the new tags going forward.
- `backfill_features.py`: new `--refresh` flag recomputes every entry; passes
  the alert-run timestamp so history gets `time:`/`volhi:` tags. `age:`/`runup:`
  cannot be backfilled (needs push history that was pruned) and accumulate
  from live pushes only.
- `scorecard.py`: three new report sections for the tags above.
- `outcome_features.json` / `scorecard.md`: regenerated with
  `backfill_features.py --refresh` then `scorecard.py --force`.
  Window is now 2026-08-19 to 09-30 (1055 ticker-days) because more outcomes
  resolved since 10-03, so the baseline moved (win 44%, avg R -0.04).
- Early read (hypotheses only; one regime, many tags tested): time-adjusted
  volume at highs shows no clear pattern (low 37% n=111, normal 43% n=104,
  high 36% n=70, baseline 44%). `time:pre_open` pushes look better (57%, n=208)
  and midday/after-close worse; may reflect measurement/price-timing effects.
  Don't retune thresholds on this.

## 2026-10-06 (cleanup)
Built from live `main` (HEAD 662ea41, pulled 2026-10-06). Housekeeping only;
no ranking, trade-plan or alert-content changes. Swing track only.

- Deploy note: the 2026-10-03 (scorecard) package below, plus the
  `track_outcomes.py` and `scan.yml` edits, were uploaded to `main` on
  2026-10-06 (commits 185189b, 088a73d, 662ea41), not 10-03.
- `config.py`: added `"caution": 4` to `SIGNAL_VALIDITY_HOURS`. The
  technicals scan writes cautions under the `"caution"` category and
  rewrites them every run, but with no key they fell through to the 24h
  default and could linger well past the 4h `"technical"` window.
- `compose_alerts.py`: two stale comments (in `tiebreak_key` and the
  ranking step) referred to an upstream "evidence-count bonus" that no
  longer exists; they now point to `combine_strengths` (9/26 change).
- `compose_alerts.py`: the per-symbol `except` in `fetch_prices_and_atr`
  now logs `[price/ATR parse error] SYM: ...` to stderr instead of
  silently skipping the ticker.
- Still open: delete stray `compose_alerts-1.py` (manual, via GitHub UI);
  `intraday.yml` guard step mentioned in `scalping/CHANGELOG.md` is absent.

## 2026-10-03 (scorecard)
Built from live `main` (HEAD 0deca82, pulled 2026-10-03). Per-feature
scorecard for the swing track only (not scalping). Tested offline
(synthetic data + a real backfill run); first live runs should be watched.

- New `features.py`: turns a push's signal/caution text into stable tags
  (`tech:rsi_oversold`, `fund:eps_growth`, `caut:extended_above_ma`,
  `atr:low(<3%)`, `caut:chase`, `tier:*`, `cats:*`, ...). Pure functions.
- `compose_alerts.py`: new `build_push_features()`; `record_push()` now
  stores a `features` list per push (daily_pushes.json is pruned long
  before outcomes resolve, so the tags must be saved at push time).
- `track_outcomes.py`: copies `features` into each new outcome_history
  entry.
- New `backfill_features.py` (idempotent): recovers features for entries
  resolved before this existed, by matching each to its run in
  `alerts_history/*.md` (push timestamp + symbol) and rejecting any match
  whose tier / signal count / strength disagrees with the entry. Writes
  the sidecar `outcome_features.json` (a separate static-ish file, so it
  never clobbers `outcome_history.json`). First run: 4,554 of 5,220
  entries recovered, 0 rejected. Unrecoverable: pushes before 2026-08-19
  (alerts_history starts 8/19 18:05), 5 on 9/21, and 142 no_data entries.
- New `scorecard.py` -> `scorecard.md`: per feature, n, distinct tickers,
  stop%, target%, avg R-multiple (stop = -1R, target = +2R, else marked at
  the day-7 close), win% with a 95% Wilson interval, lift vs baseline;
  < 30 samples labelled insufficient data; always-present features hidden;
  one sample per ticker per day; includes a take-profit/path section that
  fills in as path-tracked entries resolve. Regenerates weekly (skips if
  the report is < 7 days old; `--force` overrides). Stop-outs are capped
  at -1R by construction (gap-throughs not modelled).
- `scan.yml`: two new `continue-on-error` steps after "Track outcomes"
  (backfill, then scorecard); `outcome_features.json` and `scorecard.md`
  added to the commit list. The backfill step is a no-op once every
  pre-feature push has resolved (~1-2 weeks).
- Early read (hypotheses, NOT tuning guidance): baseline over 958
  ticker-days (8/19-9/25): stop 32%, target 5%, avg R -0.11, win 41%.
  `caut:extended_above_ma` (n=183) and `caut:analyst_deteriorating`
  (n=53) did worse than baseline with intervals excluding it;
  `atr:high(>=4.5%)` did better. `atr:low(<3%)` was roughly average,
  which does not support the premise behind LOW_ATR_PCT_CAUTION (0/171
  targets in a smaller sample) -- revisit with more data, don't retune
  yet. ~30 features were tested, so a few flags are expected by chance.

Open items found while checking the repo (not changed here):
- Stray `compose_alerts-1.py` in the repo root (from an "Add files via
  upload" commit; differs from `compose_alerts.py`, nothing imports it).
  Safe to delete once confirmed it is not wanted.
- `scalping/CHANGELOG.md` (10/02) says a guard step was added to
  `intraday.yml`; the live `intraday.yml` has no such step. Unresolved.

## 2026-10-03
Built from live `main` (pulled 2026-10-03). Four changes from the review of
13 closed trades (13 wins, +$579.62, avg +2.1%, ~4d hold) and the 1,075
unique resolved pushes in `outcome_history.json`. Offline tests only so far
(synthetic bars / mocked yfinance); first live runs should be watched.

- Take-profit level: `compose_alerts.py` `compute_trade_plan()` now adds
  `take_profit = price + TAKE_PROFIT_ATR_MULT * ATR` (new
  `TAKE_PROFIT_ATR_MULT = 0.5` in `config.py`, ~+1.9% at the median ATR).
  Shown in the push and `latest_alerts.md` ("take-profit $X (+Y%)"); the
  full 3-ATR target stays but is labelled "full target". Why: only ~5% of
  pushes hit the full target inside 7 days; real exits cluster near +2%.
  `position_monitor.py` adds a `take_profit_reached` alert, measured from
  the price actually paid (ATR is recovered from the plan's entry band, so
  it also works on plans recorded before this change).
- Chase flag: `compose_alerts.py` `fetch_prices_and_atr()` now also returns
  `prev_close` and `close_5d`; new `compute_chase_info()` /
  `format_chase_caution()` add a display-only "Chase risk" caution when a
  pick is up >= `CHASE_DAY_ATR_MULT` (1.0) ATR today or
  >= `CHASE_5D_ATR_MULT` (2.0) ATR over ~5 bars. Does not affect ranking.
  Logged per push as `chase` in `daily_pushes.json`. Caveat: a back-test on
  526 consecutive-day push pairs was inconclusive (stop rate ~35% both for
  >=1 ATR run-ups and flat days), so treat as a prompt, not a proven edge.
- Path tracking: `track_outcomes.py` new `compute_path_metrics()` adds
  `max_favorable_pct`, `max_adverse_pct`, `tp1_level`, `tp1_outcome`
  (`tp1_first` / `stop_first` / `neither`; same-day double breach counts as
  stop-first) and `days_to_tp1` to every newly resolved entry, plus
  `atr_at_push` and `chase`. Only entries resolved after this deploys have
  them (no backfill; yfinance history is not stored). Use these to re-tune
  `TAKE_PROFIT_ATR_MULT` and to build the per-filter scorecard.
- Time-based reassess: `position_monitor.py` new `review_due` condition at
  `REVIEW_HOLD_MULTIPLIER` (1.0) x median days-to-target (~6d), softer and
  earlier than `overdue` (2.0x, unchanged). Message states days held and
  P&L vs entry. Suppressed once a stop, take-profit or `overdue` fires.
- `config.py`: added `TAKE_PROFIT_ATR_MULT`, `CHASE_DAY_ATR_MULT`,
  `CHASE_5D_ATR_MULT`, `REVIEW_HOLD_MULTIPLIER`.

Notes:
- Reward/risk reality check: with a 1.5-ATR stop and a 0.5-ATR take-profit,
  taking profit at the first level only pays if it is reached roughly 75%+
  of the time before the stop. Lower-bound hit rate from history is ~29%
  (upper ~61%; stop_hit paths unknown). Path tracking will settle this.
- Still open from earlier entries: stale "evidence-count bonus" comments in
  `compose_alerts.py`, unlogged inner `except` in `fetch_prices_and_atr`,
  and no `"caution"` key in `SIGNAL_VALIDITY_HOURS`.

## 2026-09-30
Audit of this log against the live files (pulled from `main`, 2026-09-30 19:38 UTC).
Corrections to earlier entries are listed first, then changes made.

Corrections:
- 9/24 "migrated off native `schedule:`" was incomplete: cron-job.org
  was added, but the native `schedule:` blocks stayed in `scan.yml` and
  `intraday.yml`, so both triggers fired. Removed below.
- 9/24 "added `timeout=` to `yf.download()` in `filters.py` and
  `compose_alerts.py`" was only true for `filters.py`. The call in
  `compose_alerts.py` (`fetch_prices_and_atr`) had no timeout. Fixed
  below.
- The ranking overhaul from a parallel session (`confidence_score()`,
  widening `REVENUE_EPS_GROWTH_DIVISOR` 30->60 and
  `OUTPERFORMANCE_DIVISOR` 15->40, raising
  `PER_CATEGORY_STRENGTH_CEILING`) is NOT in the repo. Live code still
  uses `/30` (fundamentals) and `/15` (technicals) saturating caps, and
  `score_ticker()` still returns raw total strength. Tie-clustering is
  addressed only by the 9/26 `combine_strengths()` change.

Changes:
- `scan.yml`, `intraday.yml`: removed the native `schedule:` blocks;
  both are now `workflow_dispatch`-only, triggered by cron-job.org.
  Late native runs were overlapping cron-job.org runs in the concurrency
  group (one pending slot, so extras were cancelled) and risking
  duplicate scans/alerts. `watchdog.yml` keeps its native schedule on
  purpose (separate backstop).
- `compose_alerts.py`: added `PRICE_FETCH_TIMEOUT_SECONDS = 30` and
  passed it as `timeout=` to the `yf.download()` in
  `fetch_prices_and_atr()`.
- `technicals_scan.py`, `signals_store.py` (already live, logged here):
  added `clear_signals_batch()`; each intraday cycle now clears stale
  "technical" and "caution" signals for tickers that were evaluated
  successfully but produced no findings. Tickers whose fetch failed are
  left untouched.

Known gaps (not changed):
- `compose_alerts.py`: comments near `tiebreak_key()` and the `ranked =`
  sort still reference the removed "evidence-count bonus".
- `compose_alerts.py`: inner per-symbol `except Exception: continue` in
  `fetch_prices_and_atr()` is still unlogged (see 9/24 note).
- `config.py`: `SIGNAL_VALIDITY_HOURS` has no `"caution"` key, so
  caution signals fall back to the 24h default. Consider `"caution": 4`.

## 2026-09-26
- Rewrote category strength combining (`fundamentals_scan.py`,
  `technicals_scan.py`) from `max(strengths) + capped bonus` to a new
  `combine_strengths()` helper in `signals_store.py`: sorts findings
  strongest-first, sums with geometric decay (0.6x per rank). Fixes
  large exact-tie clusters in rankings (e.g. 9 tickers tied at 2.04 on
  9/24) caused by `max()` discarding all but the top finding. Preserves
  relative signal weighting — top finding still counts most.
  - Note: raises the achievable ceiling per category (a category with
    3-4 findings can now land ~1.6-1.8 vs the old ~1.03-1.05 cap).
    `STRONG_TIER_STRENGTH_FOR_TWO` (1.5) and `MIN_QUALIFYING_STRENGTH`
    (1.0) in `config.py` were tuned against the old scale — watch
    whether more tickers hit STRONG-via-2-categories than expected and
    retune those two constants if so.

## 2026-09-24
- `compose_alerts.py`: removed verbose disclaimer footer and repetitive
  "most signals don't resolve" text from every ticker alert.
- `compose_alerts.py`: added stderr logging for silent price/ATR fetch
  failures in the outer batch-level exception handler. (Known gap: the
  *inner* per-symbol `except Exception: continue` in
  `fetch_prices_and_atr()` still isn't logged — this is why TSLA's
  missing trade plan on 9/24 couldn't be root-caused from logs alone.
  Add logging there next before investigating further per-symbol fetch
  gaps.)
- `filters.py`, `compose_alerts.py`: added `timeout=` to `yf.download()`
  calls — fixed wildly variable daily-scan runtime (15 min vs 2 hrs).
- Migrated `scan.yml` and `intraday.yml` off GitHub Actions' native
  `schedule:` trigger (confirmed unreliable — delayed hours or not
  firing at all, a known GitHub platform issue) to cron-job.org calling
  the `workflow_dispatch` REST API directly. Added `watchdog.py` +
  `watchdog.yml` to alert if the daily scan hasn't started by ~9am ET.
- `news_scan.py`: fixed three regex bugs in the ticker-to-headline
  matcher — single-letter ticker colliding with sentence-initial
  capitalization, digit-stripping breaking tickers like "Five9", and
  single-letter tickers matching inside dotted abbreviations (e.g. "U"
  in "U.S.").
- `delisting_risk_scan.py`: added retries + fail-open behavior so a
  single SEC EDGAR error no longer crashes the entire daily scan
  pipeline.
- `position_monitor.py`: added `drawdown_threshold` condition (alerts
  once when a position drops ≥10% from entry, independent of
  stop/target). Wired into `intraday.yml` to run every 30 min during
  market hours. Added `POSITION_DRAWDOWN_ALERT_PCT = 10.0` to
  `config.py`.
- Considered demoting News from a full confluence signal to
  informational-only — declined for now in favor of the regex fixes.
