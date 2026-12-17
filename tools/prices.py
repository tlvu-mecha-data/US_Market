#!/usr/bin/env python3
"""Update share prices in valuation.yaml files.

Usage:
    python3 tools/prices.py set KO 62.15 2026-12-17 "Nasdaq close"   # write one price by hand
    python3 tools/prices.py fetch KO MSFT                              # latest daily close from EODHD
    python3 tools/prices.py fetch --all                                # every hold / watch / researching company

fetch uses the EODHD end-of-day API (same provider as the Vietnam repo). It needs the environment variable
EODHD_API_KEY (set in the cloud environment settings, never in the repo or chat) and eodhd.com allowed in the network
settings. The free plan allows ~20 calls a day. [Untested: no key in the session that wrote this.]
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
    f = sub.add_parser("fetch")
    f.add_argument("tickers", nargs="*")
    f.add_argument("--all", action="store_true")
    a = ap.parse_args()

    if a.cmd == "set":
        p = find_yaml(a.ticker)
        if not p:
            print(f"No folder for {a.ticker}", file=sys.stderr)
            return 1
        return 0 if write_price(p, a.price, a.date, a.source) else 1

    tickers = active_tickers() if a.all else [t.upper() for t in a.tickers]
    for t in tickers:
        try:
            got = eodhd_close(t)
        except Exception as e:  # noqa: BLE001
            print(f"  {t}: fetch failed ({e})")
            continue
        if not got:
            print(f"  {t}: no data")
            continue
        price, date = got
        p = find_yaml(t)
        if p and write_price(p, price, date, "EODHD daily close"):
            print(f"  {t}: ${price:,.2f} ({date}) → {p.relative_to(ROOT)}")
        else:
            print(f"  {t}: ${price:,.2f} ({date}) (no company folder, not written)")
    print("\nNext: python3 tools/portfolio.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
