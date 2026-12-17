#!/usr/bin/env python3
"""Create a research folder for a new company from templates/company/.

Usage:
    python3 tools/new_company.py KO beverages "The Coca-Cola Company"
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ticker", help="ticker, e.g. KO")
    ap.add_argument("industry", help="industry folder name in industries/, e.g. beverages")
    ap.add_argument("name", help="company name")
    a = ap.parse_args()

    ticker = a.ticker.strip().upper().replace(".", "-")
    ind_dir = ROOT / "industries" / a.industry
    if not ind_dir.is_dir():
        names = sorted(p.name for p in (ROOT / "industries").iterdir() if p.is_dir())
        print(f"No industry '{a.industry}'. Existing industries:\n  " + "\n  ".join(names), file=sys.stderr)
        return 1
    dest = ind_dir / ticker
    if dest.exists():
        print(f"Already exists: {dest.relative_to(ROOT)}", file=sys.stderr)
        return 1

    tailwind = "neutral"
    for line in (ind_dir / "_industry.md").read_text(encoding="utf-8").splitlines():
        if line.lower().startswith("wind:"):
            tailwind = line.split(":", 1)[1].strip().split()[0].lower()
            break

    swap = {"{TICKER}": ticker, "{NAME}": a.name, "{INDUSTRY}": a.industry,
            "{DATE}": dt.date.today().isoformat(), "tailwind: neutral ": f"tailwind: {tailwind} "}
    (dest / "data").mkdir(parents=True)
    (dest / "data" / ".gitkeep").touch()
    for src in sorted((ROOT / "templates" / "company").iterdir()):
        text = src.read_text(encoding="utf-8")
        for k, v in swap.items():
            text = text.replace(k, v)
        (dest / src.name).write_text(text, encoding="utf-8")
    print(f"Created {dest.relative_to(ROOT)}/ — replace the placeholder numbers in valuation.yaml with real ones.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
