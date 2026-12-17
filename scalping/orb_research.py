"""Opening-range breakout on unusually active stocks. Research only, no orders.

Rules are fixed up front (after Zarattini, Barbon & Aziz's study):
  universe : price > $5, 14-day avg volume >= 1M shares, 14-day ATR > $0.50
  pick     : top 20 by first-5-minute volume vs its 14-day average (>= 1.0x)
  entry    : break of the first 5-minute candle's high (green) or low (red)
  stop     : 10% of ATR; otherwise exit at the close
Development years only: 2021-2024. 2025-2026 stays untouched.
Pass line (long only, 5 bps per side): average >= +0.05% per trade AND
at least 3 of the 4 years positive.
Safe to stop and rerun: finished downloads are cached in orb_cache/.
"""
import csv, json, re, time
import urllib.error, urllib.parse, urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
CACHE = HERE / "orb_cache"
START, END = "2021-01-01", "2024-12-31"   # do not extend until rules are frozen
WARMUP = "2020-11-01"
DATA = "https://data.alpaca.markets/v2/stocks/bars"
TRADE = "https://paper-api.alpaca.markets/v2/"
COSTS = (0, 2, 5, 10)                     # slippage, basis points per side
_last = [0.0]


def api(url, params):
    keys = [x.strip() for x in (HERE / "alpaca_credentials.txt")
            .read_text(encoding="utf-8-sig").splitlines() if x.strip()]
    req = urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers={
        "APCA-API-KEY-ID": keys[0], "APCA-API-SECRET-KEY": keys[1]})
    for attempt in range(8):
        time.sleep(max(0, 0.33 - (time.time() - _last[0])))   # stay under rate limit
        _last[0] = time.time()
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace')[:200]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            pass
        time.sleep(5 * (attempt + 1))
    raise RuntimeError("Alpaca not responding. Run the script again to resume.")


def bars(symbols, timeframe, start, end, adjustment="raw"):
    symbols, out, token = list(symbols), {}, None
    while symbols:
        p = dict(symbols=",".join(symbols), timeframe=timeframe, start=start, end=end,
                 adjustment=adjustment, feed="sip", limit=10000)
        if token:
            p["page_token"] = token
        try:
            j = api(DATA, p)
        except RuntimeError as e:
            bad = re.search(r"invalid symbol: ([A-Z.]+)", str(e))
            if not bad or bad.group(1) not in symbols:
                raise
            symbols.remove(bad.group(1))
            out, token = {}, None
            continue
        for s, b in (j.get("bars") or {}).items():
            out.setdefault(s, []).extend(b)
        token = j.get("next_page_token")
        if not token:
            break
    return out


def cached(name, fn):
    path = CACHE / f"{name}.json"
    if path.exists():
        return json.loads(path.read_text())
    value = fn()
    CACHE.mkdir(exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value))
    tmp.replace(path)
    return value


def utc(day, hhmm):
    """US Eastern wall time -> UTC string (handles daylight saving)."""
    d = date.fromisoformat(day)
    def sunday(month, n):
        first = date(d.year, month, 1)
        return first + timedelta((6 - first.weekday()) % 7 + 7 * (n - 1))
    offset = 4 if sunday(3, 2) <= d < sunday(11, 1) else 5
    t = datetime.fromisoformat(f"{day}T{hhmm}") + timedelta(hours=offset)
    return t.strftime("%Y-%m-%dT%H:%M:00Z")


def symbols():
    found = set()
    for status in ("active", "inactive"):          # inactive = delisted names too
        for a in api(TRADE + "assets", {"status": status, "asset_class": "us_equity"}):
            if a["exchange"] not in ("ARCA", "BATS") and \
                    re.fullmatch(r"[A-Z]{1,5}(\.[A-Z])?", a["symbol"]):
                found.add(a["symbol"])
    return sorted(found)


def eligible_days(chunk):
    """{day: {symbol: [ATR in that day's raw dollars]}} using prior days only."""
    a = (chunk, "1Day", WARMUP, END)
    raw, adj = bars(*a), bars(*a, adjustment="split")
    out = {}
    for s, rows in adj.items():
        rmap = {b["t"][:10]: b for b in raw.get(s, [])}
        rows = [b for b in rows if b["t"][:10] in rmap]
        tr = [0.0] + [max(b["h"] - b["l"], abs(b["h"] - p["c"]), abs(b["l"] - p["c"]))
                      for p, b in zip(rows, rows[1:])]
        for i in range(15, len(rows)):
            prev = rmap[rows[i - 1]["t"][:10]]
            vol = sum(rmap[b["t"][:10]]["v"] for b in rows[i - 14:i]) / 14
            atr = sum(tr[i - 14:i]) / 14 * prev["c"] / rows[i - 1]["c"]
            if prev["c"] > 5 and vol >= 1_000_000 and atr > 0.5:
                out.setdefault(rows[i]["t"][:10], {})[s] = atr
    return out


def simulate(mins, atr, worst=True):
    """mins: raw 1-minute bars 9:30 to close. Returns (side, entry, exit) or None."""
    day = mins[0]["t"][:10]
    cut = utc(day, "09:35")[:16]
    opening = [b for b in mins if b["t"] < cut]
    rest = [b for b in mins if b["t"] >= cut]
    if not opening or not rest or opening[-1]["c"] == opening[0]["o"]:
        return None
    side = 1 if opening[-1]["c"] > opening[0]["o"] else -1
    level = max(b["h"] for b in opening) if side == 1 else min(b["l"] for b in opening)
    entry = stop = None
    for b in rest:
        # mirror prices for shorts so one set of comparisons covers both
        o, hi, lo, c = (b["o"], b["h"], b["l"], b["c"]) if side == 1 else \
                       (-b["o"], -b["l"], -b["h"], -b["c"])
        if entry is None:
            if hi < side * level:
                continue
            entry = max(o, side * level)
            stop = entry - 0.10 * atr
            # order inside one minute is unknown: worst case assumes stopped
            if (lo if worst else c) <= stop:
                return side, side * entry, side * stop
        elif lo <= stop:
            return side, side * entry, side * min(stop, o)
    if entry is None:
        return None
    return side, side * entry, rest[-1]["c"]


def run():
    cal = cached("calendar", lambda: api(TRADE + "calendar", {"start": WARMUP, "end": END}))
    days = [c["date"] for c in cal]
    close = {c["date"]: c["close"] for c in cal}
    syms = cached("symbols", symbols)
    print(f"{len(syms)} symbols. Step 1 of 2: daily history")
    elig = {}
    for i in range(0, len(syms), 200):
        part = cached(f"daily_{i}", lambda: eligible_days(syms[i:i + 200]))
        for d, m in part.items():
            elig.setdefault(d, {}).update(m)
        print(f"  {min(i + 200, len(syms))}/{len(syms)}", end="\r")

    print("\nStep 2 of 2: opening volume and trades")
    first = next(i for i, d in enumerate(days) if d >= START)
    history, trades = {}, []
    for i in range(first - 14, len(days)):
        day = days[i]

        def opening():
            want = sorted({s for d in days[i:i + 15] for s in elig.get(d, {})})
            got = {}
            for k in range(0, len(want), 200):
                res = bars(want[k:k + 200], "5Min", utc(day, "09:30"), utc(day, "09:30"), "split")
                got.update({s: b[0]["v"] for s, b in res.items()})
            return got

        vols = cached(f"open_{day}", opening)
        if i >= first:
            ranked = []
            for s, atr in elig.get(day, {}).items():
                past = [history[d][s] for d in days[i - 14:i] if s in history.get(d, {})]
                if len(past) >= 10 and s in vols and sum(past):
                    rv = vols[s] / (sum(past) / len(past))
                    if rv >= 1:
                        ranked.append((rv, s, atr))
            picks = sorted(ranked, reverse=True)[:20]
            mins = cached(f"min_{day}", lambda: bars(
                [p[1] for p in picks], "1Min", utc(day, "09:30"),
                utc(day, (datetime.strptime(close[day], "%H:%M")
                          - timedelta(minutes=1)).strftime("%H:%M")))) if picks else {}
            for rv, s, atr in picks:
                if s not in mins:
                    continue
                w, o = simulate(mins[s], atr), simulate(mins[s], atr, worst=False)
                if w:
                    trades.append((day, s, w[0], round(rv, 2), w[1], w[2], o[2]))
        history[day] = vols
        print(f"  {day}  trades so far: {len(trades)}", end="\r")
    report(trades)


def report(trades):
    with open(HERE / "orb_trades.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow("day symbol side relvol entry exit_worst exit_optimistic".split())
        w.writerows(trades)

    def avg(rows, bps, col=5):
        if not rows:
            return 0.0
        return sum(t[2] * (t[col] - t[4]) / t[4] * 100 - 2 * bps / 100 for t in rows) / len(rows)

    lines = ["Average % per trade after slippage (bps per side). Worst-case fills."]
    years = sorted({t[0][:4] for t in trades})
    for label, side in (("LONG", 1), ("SHORT", -1)):
        rows = [t for t in trades if t[2] == side]
        lines += ["", f"{label}:  year   trades " + "".join(f"{c:>6}bps" for c in COSTS)
                  + "   optimistic@5"]
        for y in years + ["ALL"]:
            r = [t for t in rows if y == "ALL" or t[0][:4] == y]
            lines.append(f"       {y:>5} {len(r):>7} " + "".join(f"{avg(r, c):+9.3f}" for c in COSTS)
                         + f"{avg(r, 5, 6):+12.3f}")
    longs = [t for t in trades if t[2] == 1]
    good = sum(avg([t for t in longs if t[0][:4] == y], 5) > 0 for y in years)
    ok = avg(longs, 5) >= 0.05 and good >= 3
    lines += ["", f"VERDICT (long only): {'PASS' if ok else 'FAIL'} "
              f"(avg {avg(longs, 5):+.3f}%, {good} of {len(years)} years positive)"]
    text = "\n".join(lines)
    (HERE / "orb_results.txt").write_text(text + "\n")
    print("\n\n" + text)


if __name__ == "__main__":
    run()
