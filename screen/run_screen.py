"""Screen US-listed companies the Buffett/Munger way.

    python3 -m screen.run_screen                 # default universe: net income >= $250M
    python3 -m screen.run_screen --min-ni 100e6  # wider net
    python3 -m screen.run_screen --tickers KO AAPL

Writes:
  data/screen_results.csv  every screened company, metrics, status (pass | fail | too_hard)
  data/too_hard.csv        fails and too-hard companies with the reasons
  data/industries.csv      industry map with wind rating and pass counts
  screen/REPORT.md         readable summary, tailwind industries first
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date

import numpy as np
import pandas as pd

from . import industries, metrics, sec_client
from .sec_client import ROOT

DATA = ROOT / "data"
EXCHANGES = {"NYSE", "Nasdaq", "CBOE"}


def universe(min_ni: float) -> pd.DataFrame:
    t = sec_client.tickers()
    t = t[t.exchange.isin(EXCHANGES)]
    # Prefer the common share class (shortest ticker without suffix) per company.
    t = t.assign(_len=t.ticker.str.len() + t.ticker.str.contains(r"[-.]").astype(int) * 10)
    t = t.sort_values(["cik", "_len"]).drop_duplicates("cik").drop(columns="_len")
    big = set()
    for period in ("CY2025", "CY2024"):
        f = sec_client.frame("NetIncomeLoss", period)
        big |= set(f.loc[f.val >= min_ni, "cik"])
    return t[t.cik.isin(big)].reset_index(drop=True)


def screen_one(row) -> dict:
    cik = int(row.cik)
    rec = {"ticker": row.ticker, "cik": cik, "exchange": row.exchange}
    try:
        info = sec_client.company_info(cik)
        rec.update(name=info.get("name") or row.name, sic=info.get("sic"),
                   sec_industry=info.get("sicDescription"), annual_form=info.get("annual_form"),
                   late_filings_5y=info.get("late_filings_5y"), amended_10k_5y=info.get("amended_10k_5y"))
        cls = industries.classify(info.get("sic"))
        rec.update(cls)
        df = sec_client.annual_from_facts(sec_client.company_facts(cik))
        m = metrics.compute(df, cls["kind"])
        rec.update(m)
    except Exception as e:  # keep going; record the problem
        rec["data_problem"] = f"{type(e).__name__}: {e}"[:200]
    return rec


def decide(r: pd.Series, issues: dict) -> pd.Series:
    reasons, warns = [], []
    status = "pass"
    if isinstance(r.get("data_problem"), str):
        return pd.Series({"status": "too_hard", "reasons": f"data problem: {r['data_problem']}", "warnings": ""})
    st, fails, w = metrics.judge(r.to_dict(), r.get("kind", "normal"))
    warns += w
    if st == "too_hard":
        status, reasons = "too_hard", fails
    elif st == "fail":
        status, reasons = "fail", fails
    if r.get("annual_form") in ("20-F", "40-F"):
        status = "too_hard"
        reasons.append("foreign filer (20-F/40-F), review by hand")
    if r.get("too_hard_industry"):
        if status == "pass":
            reasons.append("numbers pass, but industry is in the too hard pile")
        status = "too_hard"
        reasons.append(f"too hard industry: {r['industry_note']}")
    if (r.get("late_filings_5y") or 0) > 0:
        warns.append(f"{int(r['late_filings_5y'])} late filing notice(s) in 5 years")
    if (r.get("amended_10k_5y") or 0) > 1:
        warns.append(f"{int(r['amended_10k_5y'])} amended annual reports in 5 years")
    iss = issues.get(r["ticker"])
    if iss is not None:
        if iss["severity"] == "avoid":
            if status == "pass":
                reasons.append("numbers pass, but known issue")
            status = "too_hard" if status != "fail" else status
            reasons.append(f"known issue (avoid): {iss['issue']} [{iss['source']}]")
        else:
            warns.append(f"known issue: {iss['issue']} [{iss['source']}]")
    return pd.Series({"status": status, "reasons": "; ".join(reasons), "warnings": "; ".join(warns)})


def risk_level(r) -> str:
    if r["status"] != "pass":
        return ""
    n_warn = len([w for w in str(r["warnings"]).split("; ") if w])
    if n_warn >= 2 or r["wind"] < 0:
        return "high"
    clean = (r.get("roe_min", 0) >= 0.15 or r.get("negative_equity")) and (r.get("net_debt_to_earnings", 0) <= 1.5)
    if clean and n_warn == 0 and r["wind"] >= 1:
        return "low"
    return "medium"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-ni", type=float, default=250e6, help="min net income in CY2025 or CY2024")
    ap.add_argument("--tickers", nargs="*")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)

    uni = universe(a.min_ni)
    if a.tickers:
        t = sec_client.tickers()
        uni = t[t.ticker.isin([x.upper() for x in a.tickers])].drop_duplicates("cik")
    print(f"screening {len(uni)} companies")
    recs = []
    with ThreadPoolExecutor(a.workers) as ex:
        futs = [ex.submit(screen_one, r) for r in uni.itertuples(index=False)]
        for i, f in enumerate(as_completed(futs), 1):
            recs.append(f.result())
            if i % 50 == 0:
                print(f"  {i}/{len(futs)}")
    df = pd.DataFrame(recs)
    ki = pd.read_csv(ROOT / "screen" / "known_issues.csv")
    issues = {r.ticker: r._asdict() for r in ki.itertuples(index=False)}
    df = pd.concat([df, df.apply(decide, axis=1, issues=issues)], axis=1)
    df["risk"] = df.apply(risk_level, axis=1)
    df["industry_folder"] = [industries.folder_for(t, s) for t, s in zip(df["ticker"], df["industry"])]
    df["tailwind"] = np.where(df["wind"] >= 1, "yes", "no")
    df["screen_date"] = date.today().isoformat()
    df["notes"] = (df["reasons"].fillna("") + "; " + df["warnings"].fillna("")).str.strip("; ")
    df = df.sort_values(["status", "wind", "roe_avg_5y"], ascending=[True, False, False])

    cols = ["ticker", "name", "status", "industry_folder", "industry", "industry_name", "wind", "wind_label", "tailwind", "risk",
            "reasons", "warnings", "notes", "roe_median", "roe_min", "roe_avg_5y", "roe_last", "roic_avg_5y",
            "retained_test", "retained_return", "retained_return_per_share", "payout_ratio",
            "total_payout_ratio", "loss_years", "net_debt_to_earnings", "fcf_conversion_5y",
            "share_change_per_year", "revenue_cagr", "net_income_cagr", "eps_cagr", "goodwill_to_equity",
            "revenue_last", "net_income_last", "eps_last", "bvps", "shares_outstanding", "years",
            "first_year", "last_year", "fiscal_year_end", "roe_by_year", "sec_industry", "sic", "cik",
            "exchange", "annual_form", "kind", "screen_date"]
    df = df[[c for c in cols if c in df.columns]]
    DATA.mkdir(exist_ok=True)
    df.to_csv(DATA / "screen_results.csv", index=False, float_format="%.4g")
    df[df.status != "pass"].to_csv(DATA / "too_hard.csv", index=False, float_format="%.4g")

    ind = industries.industry_table()
    ind["folder"] = ind["industry"].map(industries.FOLDER)
    counts = df.groupby("industry").status.value_counts().unstack(fill_value=0)
    ind = ind.merge(counts, left_on="industry", right_index=True, how="left").fillna(
        {c: 0 for c in counts.columns})
    ind.to_csv(DATA / "industries.csv", index=False)
    write_report(df, ind)
    print(df.status.value_counts().to_string())


def _pct(x):
    if pd.isna(x):
        return ""
    return ">100%" if x > 1 else f"{x:.0%}"


def write_report(df: pd.DataFrame, ind: pd.DataFrame):
    p = df[df.status == "pass"].copy()
    lines = [f"# US screen, first version ({date.today().isoformat()})", "",
             "Data: SEC EDGAR annual reports (10-K XBRL), up to 10 fiscal years per company. "
             "Universe: NYSE/Nasdaq companies with net income of at least $250M in 2024 or 2025.", "",
             "Tests: median ROE on beginning-of-year equity >= 15% and at most one year under 10%; no loss years; "
             "retained earnings earn >= 20 cents a year per $1 kept; net debt <= 4 years of earnings; "
             "share count not growing over 2% a year. Industry wind ratings and the known-issues list are "
             "Claude's judgement (marked guess), not data.", "",
             "Read with care: numbers come straight from company XBRL tags, which are sometimes missing or "
             "mislabelled. A company with tiny or negative equity (big buybacks) shows a huge ROE; it is judged "
             "on return on capital (equity + debt) instead. Banks and insurers skip the debt and cash flow tests. "
             "Industry comes from the SEC's SIC code, so a few companies sit in odd groups (Nike under rubber "
             "and plastics, for example).", "",
             f"Result: {len(p)} pass, {int((df.status == 'fail').sum())} fail the numbers, "
             f"{int((df.status == 'too_hard').sum())} too hard.", ""]
    for wind in (2, 1, 0, -1, -2):
        sub = p[p.wind == wind]
        if sub.empty:
            continue
        lines += [f"## {industries.WIND_LABEL[wind].capitalize()} industries ({len(sub)} companies)", ""]
        for slug, g in sub.groupby("industry_name", sort=True):
            lines += [f"### {slug}", "",
                      "| Ticker | Name | ROE 5y avg | ROE median | Retained $1 earns | Net debt / earnings | Risk | Warnings |",
                      "|---|---|---|---|---|---|---|---|"]
            for _, r in g.sort_values("roe_avg_5y", ascending=False).iterrows():
                ret = _pct(r.retained_return) if pd.notna(r.retained_return) else r.retained_test
                nd = "" if pd.isna(r.net_debt_to_earnings) else f"{r.net_debt_to_earnings:.1f}"
                lines.append(f"| {r.ticker} | {r['name']} | {_pct(r.roe_avg_5y)} | {_pct(r.roe_median)} | {ret} | "
                             f"{nd} | {r.risk} | {r.warnings or ''} |")
            lines.append("")
    # Too hard pile summary
    rest = df[df.status != "pass"]
    lines += ["## Too hard pile and fails", "",
              f"{len(rest)} companies. Full list with reasons: data/too_hard.csv. Most common reasons:", ""]
    reasons = rest.reasons.fillna("").str.split("; ").explode()
    reasons = reasons.str.replace(r"\[.*?\]", "", regex=True).str.replace(r"-?[0-9][0-9.]*", "#", regex=True).str.strip()
    for reason, n in reasons[reasons != ""].value_counts().head(12).items():
        lines.append(f"- {n} companies: {reason}")
    famous = ["AMZN", "BRK-B", "JPM", "UNH", "LLY", "AVGO", "SPGI", "WM", "UNP", "MCD", "ORCL", "CRM", "CPRT",
              "SHW", "BA", "INTC", "TSLA", "ZTS", "BLK", "MSCI", "ICE", "CME", "COKE", "ELV"]
    fam = rest[rest.ticker.isin(famous)]
    if not fam.empty:
        lines += ["", "Well known names that did not pass, so you can judge whether the rules are too strict:", "",
                  "| Ticker | Name | Status | Reason |", "|---|---|---|---|"]
        for _, r in fam.iterrows():
            lines.append(f"| {r.ticker} | {r['name']} | {r.status.replace('_', ' ')} | {r.reasons} |")
    lines.append("")
    (ROOT / "screen" / "REPORT.md").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
