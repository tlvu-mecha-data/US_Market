"""Sort every NYSE/Nasdaq company into one of the repo's industry folders.

    python3 -m screen.classify_all

Steps: SEC industry code (SIC) -> sub-industry (screen/industries.py RULES) -> folder (FOLDER),
then hand overrides in screen/industry_overrides.csv (where most profit really comes from).
Funds, SPACs and shells are listed separately, not assigned.

Writes:
  data/company_industries.csv            one row per company
  industries/<folder>/_companies.md      that industry's companies, biggest first
  industries/_unassigned.md              companies that fit no folder, plus funds/SPACs/shells count
  screen/INDUSTRY_MAP.md                 summary, tailwind industries first
"""
from __future__ import annotations

import re
from datetime import date

import pandas as pd

from . import industries, sec_client
from .sec_client import ROOT

EXCHANGES = ["NYSE", "Nasdaq", "CBOE"]
WIND_ORDER = {"tailwind": 0, "neutral": 1, "headwind": 2}

# SIC codes that are not operating businesses (funds, SPACs, shells, trusts of securities).
NON_OPERATING_SIC = {0, 6221, 6770, 6722, 6726, 6799, 6798, 9995}
# 6798 is REITs: those are operating real estate, handled below, not here.
NON_OPERATING_SIC.discard(6798)


def folder_table() -> pd.DataFrame:
    """Folder names and wind calls from industries/README.md (owned by the workflow tools)."""
    text = (ROOT / "industries" / "README.md").read_text()
    rows = re.findall(r"^\| `([a-z_]+)` \| ([^|]+) \| (\w+) \| (\w+) \| ([^|]+) \|", text, re.M)
    return pd.DataFrame(rows, columns=["folder", "folder_name", "wind", "valuation", "why"]).apply(
        lambda c: c.str.strip())


def sizes() -> pd.DataFrame:
    """Latest revenue, net income, equity and public float per CIK from SEC frames."""
    def latest(concepts, periods, taxonomy="us-gaap"):
        out = {}
        for p in periods:  # newest first; keep first value seen per cik
            for c in concepts:
                try:
                    f = sec_client.frame(c, p, taxonomy=taxonomy)
                except KeyError:
                    continue
                for cik, v in zip(f.cik, f.val):
                    out.setdefault(int(cik), v)
        return pd.Series(out)
    rev = latest(["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax",
                  "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueNet"], ["CY2025", "CY2024"])
    ni = latest(["NetIncomeLoss", "ProfitLoss"], ["CY2025", "CY2024"])
    eq = latest(["StockholdersEquity"], ["CY2025Q4I", "CY2025Q3I", "CY2025Q2I", "CY2024Q4I"])
    fl = latest(["EntityPublicFloat"], ["CY2026Q2I", "CY2026Q1I", "CY2025Q4I", "CY2025Q3I", "CY2025Q2I",
                                        "CY2025Q1I", "CY2024Q4I", "CY2024Q3I", "CY2024Q2I"], taxonomy="dei")
    return pd.DataFrame({"revenue": rev, "net_income": ni, "equity": eq, "public_float": fl})


def _money(x) -> str:
    if pd.isna(x):
        return ""
    a = abs(x)
    s = f"{a / 1e9:,.1f}B" if a >= 1e9 else f"{a / 1e6:,.0f}M"
    return ("-" if x < 0 else "") + "$" + s


def classify() -> pd.DataFrame:
    t = sec_client.tickers()
    t = t[t.exchange.isin(EXCHANGES)].copy()
    # One row per company; keep every share class ticker in a column.
    # SEC lists a company's main ticker first.
    t["_rank"] = range(len(t))
    t = t.sort_values(["cik", "_rank"])
    classes = t.groupby("cik").ticker.apply(lambda s: " ".join(s))
    t = t.drop_duplicates("cik").drop(columns="_rank").set_index("cik")
    t["all_tickers"] = classes
    recs = []
    for cik, r in t.iterrows():
        info = sec_client.company_info(int(cik))
        recs.append({"cik": cik, "ticker": r.ticker, "all_tickers": r.all_tickers, "name": info.get("name") or r["name"],
                     "exchange": r.exchange, "sic": info.get("sic"), "sec_industry": info.get("sicDescription"),
                     "entity_type": info.get("entityType"), "annual_form": info.get("annual_form"),
                     "state": info.get("stateOfIncorporation")})
    df = pd.DataFrame(recs)
    cls = df.sic.apply(industries.classify).apply(pd.Series)
    df["sub_industry"] = cls["industry_name"]
    df["sub_slug"] = cls["industry"]
    df["folder"] = [industries.FOLDER.get(s, "unassigned") for s in df.sub_slug]
    df["how"] = "SEC industry code"

    sic_num = pd.to_numeric(df.sic, errors="coerce")
    nonop = sic_num.isin(NON_OPERATING_SIC) | sic_num.isna()
    df.loc[nonop, "folder"] = "not_a_business"
    df.loc[nonop, "sub_industry"] = "Fund, SPAC, shell or no SEC industry code"
    df.loc[df.sub_slug == "other", "folder"] = df.loc[df.sub_slug == "other", "folder"].where(nonop, "unassigned")

    ov = pd.read_csv(ROOT / "screen" / "industry_overrides.csv", comment="#")
    ov = ov.set_index("ticker")
    # Match an override on any of the company's share class tickers.
    key = df.all_tickers.str.split().apply(lambda ts: next((t for t in ts if t in ov.index), None))
    m = key.notna()
    df.loc[m, "folder"] = key[m].map(ov.folder)
    df.loc[m, "sub_industry"] = key[m].map(ov.sub_industry)
    df.loc[m, "how"] = "hand: " + key[m].map(ov.reason)

    df = df.join(sizes(), on="cik")
    df["foreign_filer"] = df.annual_form.isin(["20-F", "40-F"])
    # Public float tags are often off by 1,000x; drop values that can't be right.
    bad = (df.public_float > 5e12) | ((df.public_float > 100 * df.revenue) & (df.public_float > 5e10))
    bad |= (df.public_float > 5e10) & (df.public_float > 1000 * df.net_income.abs())
    df.loc[bad, "public_float"] = float("nan")
    # Same for revenue tagged 1,000x too big.
    bad_rev = (df.revenue > 1e11) & (df.net_income.abs() < df.revenue / 1000)
    df.loc[bad_rev, "revenue"] = float("nan")
    df["size_key"] = df.revenue.fillna(df.public_float / 3).fillna(0)
    return df.sort_values(["folder", "size_key"], ascending=[True, False])


def write(df: pd.DataFrame):
    folders = folder_table()
    today = date.today().isoformat()
    cols = ["ticker", "all_tickers", "name", "folder", "sub_industry", "how", "sic", "sec_industry", "exchange",
            "revenue", "net_income", "equity", "public_float", "foreign_filer", "entity_type", "cik"]
    (ROOT / "data").mkdir(exist_ok=True)
    df[cols].to_csv(ROOT / "data" / "company_industries.csv", index=False, float_format="%.0f")

    for f in folders.itertuples():
        g = df[df.folder == f.folder]
        lines = [f"# {f.folder_name}: companies", "",
                 f"Generated {today} by `python3 -m screen.classify_all`. {len(g)} companies on NYSE/Nasdaq. "
                 f"Wind (first pass): {f.wind}.", "",
                 "Sorted biggest first by revenue (latest full year in SEC data; companies with no revenue tag are "
                 "placed by public float, the market value held by outsiders at the last annual report). "
                 "'How' says whether the industry came from the SEC code or a hand fix. "
                 "Profit < 0 means a loss.", ""]
        for sub, gg in sorted(g.groupby("sub_industry"), key=lambda x: -x[1].size_key.sum()):
            lines += [f"## {sub} ({len(gg)})", "",
                      "| Ticker | Name | Public float | Revenue | Net income | Note |", "|---|---|---|---|---|---|"]
            for r in gg.itertuples():
                note = []
                if r.how != "SEC industry code":
                    note.append(r.how)
                if r.foreign_filer:
                    note.append("foreign filer")
                lines.append(f"| {r.ticker} | {r.name} | {_money(r.public_float)} | {_money(r.revenue)} | "
                             f"{_money(r.net_income)} | {'; '.join(note)} |")
            lines.append("")
        p = ROOT / "industries" / f.folder
        p.mkdir(parents=True, exist_ok=True)
        (p / "_companies.md").write_text("\n".join(lines))

    un = df[df.folder == "unassigned"]
    na = df[df.folder == "not_a_business"]
    lines = ["# Companies that fit no industry folder yet", "",
             f"Generated {today}. {len(un)} operating companies need a folder or a hand fix. "
             f"{len(na)} more are funds, SPACs, shells or have no SEC industry code; they are listed in "
             "data/company_industries.csv with folder `not_a_business` and are skipped.", "",
             "| Ticker | Name | SEC industry | Public float | Revenue |", "|---|---|---|---|---|"]
    for r in un.itertuples():
        lines.append(f"| {r.ticker} | {r.name} | {r.sec_industry} | {_money(r.public_float)} | {_money(r.revenue)} |")
    (ROOT / "industries" / "_unassigned.md").write_text("\n".join(lines) + "\n")

    # Summary, tailwind first
    s = df[~df.folder.isin(["unassigned", "not_a_business"])].groupby("folder").agg(
        companies=("ticker", "size"), profitable=("net_income", lambda x: int((x > 0).sum())),
        over_1b_float=("public_float", lambda x: int((x >= 1e9).sum())),
        biggest=("ticker", lambda x: ", ".join(list(x)[:6])))
    s = folders.merge(s, left_on="folder", right_index=True, how="left").fillna({"companies": 0})
    s["_o"] = s.wind.map(WIND_ORDER)
    s = s.sort_values(["_o", "companies"], ascending=[True, False])
    lines = [f"# US industry map ({today})", "",
             f"{len(df)} NYSE/Nasdaq companies sorted into {len(folders)} industries. "
             f"{len(un)} operating companies are unassigned ([list](../industries/_unassigned.md)) and "
             f"{len(na)} are funds, SPACs or shells.", "",
             "Method: start from the SEC industry code each company files under, then fix by hand where most "
             "profit really comes from (screen/industry_overrides.csv). Wind calls are first-pass guesses from "
             "industries/README.md.", "",
             "| Industry | Wind | Companies | Profitable | Float over $1B | Biggest |", "|---|---|---|---|---|---|"]
    for r in s.itertuples():
        lines.append(f"| [{r.folder_name}](../industries/{r.folder}/_companies.md) | {r.wind} | {int(r.companies)} | "
                     f"{int(r.profitable) if pd.notna(r.profitable) else 0} | "
                     f"{int(r.over_1b_float) if pd.notna(r.over_1b_float) else 0} | {r.biggest if isinstance(r.biggest, str) else ''} |")
    (ROOT / "screen" / "INDUSTRY_MAP.md").write_text("\n".join(lines) + "\n")
    return s


if __name__ == "__main__":
    d = classify()
    write(d)
    print(d.folder.value_counts().to_string())
