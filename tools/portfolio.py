#!/usr/bin/env python3
"""Portfolio review: read every industries/*/*/valuation.yaml, value it again, then
   - rewrite the generated table in portfolio/watchlist.md
   - write data/watchlist.csv (read by the dashboard in dashboard/)

Usage:
    python3 tools/portfolio.py             # print and write both files
    python3 tools/portfolio.py --dry-run   # print only
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from valuation import gap, load, pct, usd, value, vs_value  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
WATCHLIST_MD = ROOT / "portfolio" / "watchlist.md"
WATCHLIST_CSV = ROOT / "data" / "watchlist.csv"
START, END = "<!-- AUTO_TABLE:START -->", "<!-- AUTO_TABLE:END -->"
STATUS_NAMES = {"hold": "Holding", "watch": "Watch", "researching": "Researching",
                "too_hard": "Too hard", "rejected": "Rejected"}
CSV_COLUMNS = ["ticker", "name", "industry", "tailwind", "roe_avg_5y", "bvps", "payout_ratio", "risk", "notes",
               "intrinsic_value", "buy_price", "price", "price_date", "status", "margin_of_safety",
               "expected_return_at_price", "retained_earnings_return", "too_hard_reason", "ev_oe", "pb",
               "updated", "path", "not_valued"]


def collect() -> tuple[list[dict], list[str]]:
    items, errors = [], []
    for p in sorted(ROOT.glob("industries/*/*/valuation.yaml")):
        data = load(p)
        m = data.get("market") or {}
        item = {
            "ticker": data.get("ticker", p.parent.name), "name": data.get("name", ""),
            "industry": p.parent.parent.name, "tailwind": data.get("tailwind", ""),
            "risk": data.get("risk", ""), "notes": data.get("notes", ""),
            "status": data.get("status", "researching"), "too_hard_reason": data.get("too_hard_reason", ""),
            "price": m.get("price"), "price_date": m.get("price_date"), "updated": data.get("updated"),
            "path": p.parent.relative_to(ROOT).as_posix(),
        }
        if item["status"] in ("hold", "watch", "researching"):
            try:
                res, _ = value(p)
                item.update(res)
                if res.get("type") == "operating":
                    eq = ((data.get("history") or [{}])[-1]).get("equity_end")
                    sh = m.get("diluted_shares_m")
                    item["bvps"] = eq / sh if eq and sh else None
            except Exception as e:  # noqa: BLE001 — report per file, keep going
                errors.append(f"{item['ticker']}: {e}")
        items.append(item)
    return items, errors


def table(items: list[dict], errors: list[str]) -> str:
    L = [f"_Generated {dt.date.today().isoformat()} by `tools/portfolio.py`. Do not edit between the markers._\n"]
    for st in ("hold", "watch", "researching"):
        grp = [x for x in items if x["status"] == st and x.get("buy_price") is not None]
        if not grp:
            continue
        grp.sort(key=lambda x: x["price"] / x["buy_price"] if x["buy_price"] > 0 else 9e9)
        L.append(f"### {STATUS_NAMES[st]}\n")
        L.append("| | Ticker | Industry | Wind | Price | Price date | Intrinsic value | Buy price | Gap | Price vs intrinsic value | ROE (5y, start equity) | $ earned per $1 retained | Multiple | Data as of |")
        L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for x in grp:
            flag = "✅" if x["price"] <= x["buy_price"] else ""
            mult = f"EV/OE {x['ev_oe']:.1f}x" if x.get("ev_oe") else f"P/B {x['pb']:.2f}x" if x.get("pb") else "—"
            L.append(f"| {flag} | [{x['ticker']}](../{x['path']}/research.md) | {x['industry']} | {x['tailwind'] or '—'} | "
                     f"{usd(x['price'])} | {x.get('price_date') or '—'} | {usd(x['intrinsic_value'])} | **{usd(x['buy_price'])}** | "
                     f"{gap(x['price'], x['buy_price']).replace('price is ', '').replace(' the buy price', '')} | "
                     f"{vs_value(x['price'], x['intrinsic_value']).replace(' fair value', '')} | {pct(x.get('roe_avg'))} | "
                     f"{pct(x.get('retained_earnings_return'))} | {mult} | {x.get('updated') or '—'} |")
        L.append("")
    nv = [x for x in items if x["status"] in ("hold", "watch", "researching") and x.get("not_valued")]
    if nv:
        L.append("### Held or tracked without a buy price\n")
        L.append("| Ticker | Industry | Status | Price | Price date | Why not valued |\n|---|---|---|---|---|---|")
        for x in nv:
            L.append(f"| [{x['ticker']}](../{x['path']}/research.md) | {x['industry']} | {STATUS_NAMES[x['status']]} | "
                     f"{usd(x['price'])} | {x.get('price_date') or '—'} | {x['not_valued']} |")
        L.append("")
    other = [x for x in items if x["status"] in ("too_hard", "rejected")]
    if other:
        L.append("### Too hard / rejected (with a file)\n")
        L.append(", ".join(f"[{x['ticker']}](../{x['path']}/research.md) ({STATUS_NAMES[x['status']]})" for x in other))
        L.append("")
    if not items:
        L.append("_No companies yet. Add one with `python3 tools/new_company.py <TICKER> <industry> \"<Name>\"`._\n")
    if errors:
        L.append("> **Not valued yet (missing data or format error):**")
        L.extend(f"> - {e}" for e in errors)
        L.append("")
    L.append("✅ = price is at or below the buy price → reread the thesis, check the news, then decide.")
    return "\n".join(L)


def fmt(v):
    if v is None:
        return ""
    if isinstance(v, float):
        return f"{v:.4f}"
    return v


def write_csv(items: list[dict]) -> None:
    WATCHLIST_CSV.parent.mkdir(parents=True, exist_ok=True)
    with WATCHLIST_CSV.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_COLUMNS)
        w.writeheader()
        for x in items:
            row = dict(x)
            row["roe_avg_5y"] = x.get("roe_avg")
            row["payout_ratio"] = x.get("payout")
            w.writerow({k: fmt(row.get(k)) for k in CSV_COLUMNS})


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="print only")
    a = ap.parse_args()
    items, errors = collect()
    md = table(items, errors)
    print(md)
    if a.dry_run:
        return 0
    text = WATCHLIST_MD.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print(f"Markers not found in {WATCHLIST_MD}", file=sys.stderr)
        return 1
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    WATCHLIST_MD.write_text(f"{head}{START}\n{md}\n{END}{tail}", encoding="utf-8")
    write_csv(items)
    print(f"\n→ updated {WATCHLIST_MD.relative_to(ROOT)} and {WATCHLIST_CSV.relative_to(ROOT)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
