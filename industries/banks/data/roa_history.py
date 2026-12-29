"""Long-term ROA for every bank with a study (run from repo root):  python3 industries/banks/data/roa_history.py
Murphy's rule (2026-12-28): judge a bank on ROA, compared with other banks and kept over many years, not on ROE.
ROA = net income (before preferred dividends) / average of opening and closing total assets, same currency.
Source: SEC EDGAR companyfacts (10-K, 20-F, 40-F; us-gaap or IFRS); roa_extra.csv (Webull) and FDIC call reports for banks without SEC data. YTD = latest 2026 year-to-date profit from a 10-Q,
annualised, over average assets. SEC structured data starts around FY2009, so 2008 is not covered.
Writes roa_yearly.csv (one row per bank and year). roa_summary.py turns it into the comparison.
"""
from pathlib import Path
from datetime import date
from concurrent.futures import ThreadPoolExecutor
import csv, sys
ROOT = Path(__file__).resolve().parents[3]; OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from screen.sec_client import _get, cik_for

NI = ["NetIncomeLoss", "ProfitLoss", "ProfitLossAttributableToOwnersOfParent",
      "NetIncomeLossAvailableToCommonStockholdersBasic"]  # last one is after preferred dividends: fallback only
# Older SEC registrants whose history belongs to today's ticker. BANC: PacWest was the accounting buyer in 2023.
OLDER = {"PNFP": (1115055, 2024), "CIB": (1071371, 2024), "CLBK": (1723596, 2025), "BANC": (1102112, 2022)}
BAD_YEARS = {("HOMB", 2009), ("HOMB", 2010), ("FDBC", 2011)}  # typing errors in the filed asset figures
FDIC_FILES = ["OZK", "PFBC"]  # report to the FDIC, not the SEC: call report files saved by their deep dives
ANN = ("10-K", "10-K/A", "10-KT", "20-F", "20-F/A", "40-F", "40-F/A")
days = lambda a, b: (date.fromisoformat(b) - date.fromisoformat(a)).days


def pick(facts, names, forms, flow):
    """(start, end, currency) -> (value, tag): newest filing wins; earlier names in the list win over later ones."""
    out = {}
    for tax in ("us-gaap", "ifrs-full"):
        for n in names:
            best = {}
            for unit, fs in facts.get(tax, {}).get(n, {}).get("units", {}).items():
                for f in fs:
                    if not f.get("form") in forms or bool(f.get("start")) != flow: continue
                    k = (f.get("start"), f["end"], unit)
                    if k not in best or f["filed"] > best[k][0]: best[k] = (f["filed"], f["val"])
            for k, v in best.items(): out.setdefault(k, (v[1], n))
    return out


def series(facts):
    """[(year, end, currency, net income, opening assets, closing assets, tag)] plus the 2026 year to date."""
    ni = pick(facts, NI, ANN, True); a = pick(facts, ["Assets"], ANN + ("10-Q", "10-Q/A"), False)
    assets = {(e, u): v[0] for (_, e, u), v in a.items() if v[0]}

    def near(end, u):  # assets at a date, allowing a few days' slip
        c = [(abs(days(e, end)), v) for (e, uu), v in assets.items() if uu == u and abs(days(e, end)) <= 7]
        return min(c)[1] if c else None
    seen = {}
    for (s, e, u), (v, tag) in ni.items():
        if 350 <= days(s, e) <= 380 and (c := near(e, u)):
            o = near(s, u)
            y = int(e[:4]) - (e[5:] < "01-15")
            seen[(y, u)] = (y, e, u, v, o or c, c, tag + ("" if o else " (closing assets only)"))
    cur = max({u for _, u in seen}, key=lambda x: sum(k[1] == x for k in seen), default=None)
    out = [r for k, r in sorted(seen.items()) if k[1] == cur]
    q = [(e, days(s, e), s, v[0]) for (s, e, u), v in pick(facts, NI, ("10-Q", "10-Q/A"), True).items()
         if u == cur and e > "2026-03-01" and days(s, e) > 80 and near(e, u) and near(s, u)]
    if q:
        e, d, s, v = max(q); out.append(("YTD", e, cur, v * 365 / d, near(s, cur), near(e, cur), f"annualised from {d} days"))
    return out


def rows_of(path):
    return csv.DictReader(l for l in open(path) if not l.startswith("#"))


def fdic(t):  # bank-level figures in USD thousands
    d = {int(r["year"]): (float(r["net_income"]) * 1e3, float(r["assets"]) * 1e3) for r in rows_of(OUT.parent / t / "data/fdic_call_report_annual.csv") if r["year"].isdigit()}
    return [(y, f"{y}-12-31", "USD", n, d.get(y - 1, (0, a))[1], a, "FDIC call report" + ("" if y - 1 in d else " (closing assets only)"))
            for y, (n, a) in sorted(d.items())]


def get(t):
    if t in FDIC_FILES: return fdic(t)
    ex = [r for r in rows_of(OUT / "roa_extra.csv") if r["ticker"] == t]
    if ex: return [(int(r["year"]), r["end"], r["currency"], *(float(r[k]) for k in ("net_income", "assets_open", "assets_close")), r["tag"]) for r in ex]
    fetch = lambda c: _get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json")["facts"]
    try: new = series(fetch(cik_for(t)))
    except Exception as e: new = []
    if t in OLDER:
        c, last = OLDER[t]
        new = [r for r in series(fetch(c)) if r[0] != "YTD" and r[0] <= last] + [r for r in new if r[0] == "YTD" or r[0] > last]
    return new


def main():
    ts = sorted(p.name for p in (ROOT / "industries/banks").iterdir() if p.is_dir() and p.name != "data")
    rows, bad = [], []
    with ThreadPoolExecutor(8) as ex:  # sec_client keeps the total under SEC's request limit
        for t, rs in zip(ts, ex.map(get, ts)):
            if not rs: bad.append(t)
            rs = [r for r in rs if (t, r[0]) not in BAD_YEARS]
            rows += [[t, *r[:6], r[3] / ((r[4] + r[5]) / 2), r[6]] for r in rs]
    with open(OUT / "roa_yearly.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow("ticker year end currency net_income assets_open assets_close roa tag".split())
        w.writerows([r[:7] + [round(r[7], 6)] + r[8:] for r in rows])
    print(len({r[0] for r in rows}), "banks;", "missing:", bad)


if __name__ == "__main__":
    main()
