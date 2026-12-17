#!/usr/bin/env python3
"""Update share prices in valuation.yaml files.

Usage:
    python3 tools/prices.py set KO 62.15 2026-12-17 "Webull close"   # write one price
    printf "KO 62.15 2026-12-17\nMSFT 480.10 2026-12-17\n" | python3 tools/prices.py set-many "Webull close"
    python3 tools/prices.py fetch KO MSFT                              # latest daily close from Yahoo Finance
    python3 tools/prices.py fetch --all                                # every hold / watch / researching company
    python3 tools/prices.py fetch --all --source eodhd                 # backup source

Preferred source: the Webull connector (owner's brokerage) inside a Claude session. Python can't call it, so Claude
reads closes with mcp__Webull__get_stock_snapshot (up to 100 symbols per call; while trade_status is RTH, use
pre_close = yesterday's close) and writes them with `set` or `set-many`.

Script source for fetch: Yahoo Finance's public chart endpoint (query1.finance.yahoo.com, no key). It is unofficial and may
change without notice; it is called once per ticker, slowly. While the market is open it returns the live price for
today: this tool skips today's row until the regular session has closed, so only completed closes are written.
Backup: EODHD end-of-day API (needs EODHD_API_KEY in the cloud environment settings, never in the repo or chat).
Both hosts must be allowed in the environment's network settings.
Stooq was tried first but now answers with a JavaScript bot check, which this repo does not get around.
Then run `python3 tools/portfolio.py`.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import re
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ACTIVE = ("hold", "watch", "researching")


def find_yaml(ticker: str) -> pathlib.Path | None:
    hits = list(ROOT.glob(f"industries/*/{ticker.upper()}/valuation.yaml"))
    return hits[0] if hits else None


def write_price(path: pathlib.Path, price: float, date: str, source: str) -> bool:
    """Edit price / price_date / price_source in place, keeping the rest of the file and its comments."""
    s = path.read_text(encoding="utf-8")
    s, n1 = re.subn(r"(?m)^(\s*price:\s*)[^#\n]*(#.*)?$", lambda m: f"{m.group(1)}{price:.2f}  # USD per share", s, count=1)
    s, n2 = re.subn(r"(?m)^(\s*price_date:\s*)[^#\n]*", lambda m: f'{m.group(1)}"{date}"', s, count=1)
    s, n3 = re.subn(r"(?m)^(\s*price_source:\s*)[^#\n]*", lambda m: f'{m.group(1)}"{source}"', s, count=1)
    if not (n1 and n2):
        print(f"  ! {path}: price / price_date not found, skipped", file=sys.stderr)
        return False
    path.write_text(s, encoding="utf-8")
    return True


def yahoo_close(ticker: str) -> tuple[float, str] | None:
    sym = ticker.upper().replace(".", "-")
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=10d&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; us-market-research)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.loads(r.read().decode("utf-8"))["chart"]["result"][0]
    meta = res["meta"]
    session_end = (meta.get("currentTradingPeriod") or {}).get("regular", {}).get("end", 0)
    still_open = time.time() < session_end
    off = meta.get("gmtoffset", 0)
    rows = []
    for t, c in zip(res.get("timestamp") or [], res["indicators"]["quote"][0].get("close") or []):
        if c is None:
            continue
        day = dt.datetime.fromtimestamp(t + off, dt.timezone.utc).date().isoformat()
        rows.append((day, c))
    if still_open and rows:
        today = dt.datetime.fromtimestamp(time.time() + off, dt.timezone.utc).date().isoformat()
        rows = [x for x in rows if x[0] < today]
    if not rows:
        return None
    day, close = rows[-1]
    return round(float(close), 2), day


def eodhd_close(ticker: str) -> tuple[float, str] | None:
    key = os.environ.get("EODHD_API_KEY")
    if not key:
        raise RuntimeError("EODHD_API_KEY is not set")
    since = (dt.date.today() - dt.timedelta(days=10)).isoformat()
    url = (f"https://eodhd.com/api/eod/{ticker.upper().replace('.', '-')}.US"
           f"?api_token={key}&fmt=json&from={since}")
    req = urllib.request.Request(url, headers={"User-Agent": "us-market-research"})
    with urllib.request.urlopen(req, timeout=30) as r:
        rows = json.loads(r.read().decode("utf-8"))
    rows = [x for x in rows if x.get("close") is not None]
    if not rows:
        return None
    return float(rows[-1]["close"]), rows[-1]["date"]


def active_tickers() -> list[str]:
    import yaml

    out = []
    for p in sorted(ROOT.glob("industries/*/*/valuation.yaml")):
        d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        if d.get("status") in ACTIVE:
            out.append(p.parent.name)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("set")
    s.add_argument("ticker")
    s.add_argument("price", type=float)
    s.add_argument("date")
    s.add_argument("source", nargs="?", default="manual")
    sm = sub.add_parser("set-many", help="read 'TICKER PRICE DATE' lines from stdin")
    sm.add_argument("source", nargs="?", default="manual")
    f = sub.add_parser("fetch")
    f.add_argument("tickers", nargs="*")
    f.add_argument("--all", action="store_true")
    f.add_argument("--source", choices=["yahoo", "eodhd"], default="yahoo")
    a = ap.parse_args()

    if a.cmd == "set":
        p = find_yaml(a.ticker)
        if not p:
            print(f"No folder for {a.ticker}", file=sys.stderr)
            return 1
        return 0 if write_price(p, a.price, a.date, a.source) else 1

    if a.cmd == "set-many":
        bad = 0
        for line in sys.stdin:
            parts = line.split()
            if len(parts) < 3:
                continue
            t, price, date = parts[0].upper(), float(parts[1]), parts[2]
            p = find_yaml(t)
            if p and write_price(p, price, date, a.source):
                print(f"  {t}: ${price:,.2f} ({date}) → {p.relative_to(ROOT)}")
            else:
                print(f"  {t}: no company folder, not written")
                bad += 1
        print("\nNext: python3 tools/portfolio.py")
        return 1 if bad else 0

    tickers = active_tickers() if a.all else [t.upper() for t in a.tickers]
    for t in tickers:
        try:
            got = yahoo_close(t) if a.source == "yahoo" else eodhd_close(t)
            time.sleep(1)
        except Exception as e:  # noqa: BLE001
            print(f"  {t}: fetch failed ({e})")
            continue
        if not got:
            print(f"  {t}: no data")
            continue
        price, date = got
        p = find_yaml(t)
        if p and write_price(p, price, date, f"{'Yahoo Finance' if a.source == 'yahoo' else 'EODHD'} daily close"):
            print(f"  {t}: ${price:,.2f} ({date}) → {p.relative_to(ROOT)}")
        else:
            print(f"  {t}: ${price:,.2f} ({date}) (no company folder, not written)")
    print("\nNext: python3 tools/portfolio.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
