"""SEC EDGAR client: tickers, company facts (XBRL), submissions (SIC), frames.

The one SEC client for this repo. Main entry point for other tools:

    from screen.sec_client import get_annual_financials
    df = get_annual_financials("AAPL")   # one row per fiscal year, USD

SEC fair-use rules: identify yourself in the User-Agent and stay under
10 requests per second. Set SEC_USER_AGENT to "Name email" to override.
Raw responses are cached in data/sec/ (gitignored) as compact JSON.
"""
from __future__ import annotations

import gzip
import json
import os
import threading
import time
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "data" / "sec"
USER_AGENT = os.environ.get("SEC_USER_AGENT", "US-Market-Research research-bot@example.com")
MAX_RPS = 6.0
CACHE_DAYS = 20  # re-download company facts after this many days

_lock = threading.Lock()
_last = [0.0]
_session = requests.Session()
_session.headers.update({"User-Agent": USER_AGENT, "Accept-Encoding": "gzip, deflate"})


def _get(url: str) -> dict:
    for attempt in range(5):
        with _lock:
            wait = _last[0] + 1.0 / MAX_RPS - time.time()
            if wait > 0:
                time.sleep(wait)
            _last[0] = time.time()
        r = _session.get(url, timeout=60)
        if r.status_code == 200:
            return r.json()
        if r.status_code == 404:
            raise KeyError(url)
        time.sleep(2 ** attempt)
    r.raise_for_status()
    raise RuntimeError(url)


def _cached(name: str, url: str, transform=None, max_age_days: float = CACHE_DAYS) -> dict:
    path = CACHE / f"{name}.json.gz"
    if path.exists() and (time.time() - path.stat().st_mtime) < max_age_days * 86400:
        with gzip.open(path, "rt") as f:
            return json.load(f)
    data = _get(url)
    if transform:
        data = transform(data)
    CACHE.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as f:
        json.dump(data, f)
    return data


# ---------------------------------------------------------------- tickers

def tickers() -> pd.DataFrame:
    """All SEC-registered tickers: cik, name, ticker, exchange."""
    d = _cached("company_tickers_exchange", "https://www.sec.gov/files/company_tickers_exchange.json",
                max_age_days=7)
    return pd.DataFrame(d["data"], columns=d["fields"])


def cik_for(ticker: str) -> int:
    t = tickers()
    row = t[t.ticker == ticker.upper().replace(".", "-")]
    if row.empty:
        raise KeyError(f"unknown ticker {ticker}")
    return int(row.cik.iloc[0])


# ---------------------------------------------------------------- submissions

def company_info(cik: int) -> dict:
    """SIC code, industry description, fiscal year end, state, former names."""
    def slim(d):
        out = {k: d.get(k) for k in ("cik", "name", "sic", "sicDescription", "fiscalYearEnd",
                                     "stateOfIncorporation", "tickers", "exchanges", "category",
                                     "formerNames", "entityType")}
        recent = d.get("filings", {}).get("recent", {})
        forms, dates = recent.get("form", []), recent.get("filingDate", [])
        cutoff = f"{date.today().year - 5}-01-01"
        five = [f for f, dt in zip(forms, dates) if dt >= cutoff]
        # Warning signs: late annual/quarterly filings, amended annual reports, auditor change (8-K item 4.01
        # is not visible here), and whether the company files 10-K (US) or 20-F/40-F (foreign).
        out["late_filings_5y"] = sum(f.startswith("NT 10") for f in five)
        out["amended_10k_5y"] = sum(f == "10-K/A" for f in five)
        out["annual_form"] = next((f for f in forms if f in ("10-K", "20-F", "40-F")), None)
        return out
    return _cached(f"sub_{cik:010d}", f"https://data.sec.gov/submissions/CIK{cik:010d}.json", slim,
                   max_age_days=90)


# ---------------------------------------------------------------- frames

def frame(concept: str, period: str, unit: str = "USD", taxonomy: str = "us-gaap") -> pd.DataFrame:
    """One value per company for one concept and period, e.g. frame('NetIncomeLoss', 'CY2025')."""
    d = _cached(f"frame_{concept}_{period}",
                f"https://data.sec.gov/api/xbrl/frames/{taxonomy}/{concept}/{unit}/{period}.json")
    return pd.DataFrame(d["data"])


# ---------------------------------------------------------------- company facts

# Each output field -> concepts tried in priority order (first one present for a year wins).
DURATION = {
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax",
                "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueNet",
                "SalesRevenueGoodsNet", "RevenuesNetOfInterestExpense", "TotalRevenuesAndOtherIncome"],
    "operating_income": ["OperatingIncomeLoss"],
    "net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic", "ProfitLoss"],
    "eps_diluted": ["EarningsPerShareDiluted", "EarningsPerShareBasicAndDiluted", "EarningsPerShareBasic"],
    "dps": ["CommonStockDividendsPerShareDeclared", "CommonStockDividendsPerShareCashPaid"],
    "diluted_shares": ["WeightedAverageNumberOfDilutedSharesOutstanding",
                       "WeightedAverageNumberOfShareOutstandingBasicAndDiluted",
                       "WeightedAverageNumberOfSharesOutstandingBasic"],
    "operating_cash_flow": ["NetCashProvidedByUsedInOperatingActivities",
                            "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"],
    "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets",
              "PaymentsForCapitalImprovements"],
    "dna": ["DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet",
            "DepreciationAndAmortization", "Depreciation"],
    "dividends": ["PaymentsOfDividendsCommonStock", "PaymentsOfDividends", "DividendsCommonStockCash",
                  "DividendsCommonStock", "Dividends"],
    "buybacks": ["PaymentsForRepurchaseOfCommonStock", "PaymentsForRepurchaseOfEquity"],
    "stock_issued": ["ProceedsFromIssuanceOfCommonStock", "ProceedsFromStockOptionsExercised"],
    "interest_expense": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt"],
}
INSTANT = {
    "equity": ["StockholdersEquity",
               "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
    "total_assets": ["Assets"],
    "goodwill": ["Goodwill"],
    "cash": ["CashAndCashEquivalentsAtCarryingValue",
             "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "Cash"],
    "short_term_investments": ["ShortTermInvestments", "MarketableSecuritiesCurrent",
                               "AvailableForSaleSecuritiesDebtSecuritiesCurrent"],
    "cash_and_st_investments": ["CashCashEquivalentsAndShortTermInvestments"],
    # Debt: companies tag it many ways; total_debt takes the largest of the alternative totals.
    "debt_combined": ["DebtLongtermAndShorttermCombinedAmount"],
    "long_term_debt": ["LongTermDebt", "LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities",
                       "DebtInstrumentCarryingAmount"],
    "long_term_debt_noncurrent": ["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations",
                                  "LongTermNotesPayable", "LongTermNotesAndLoans", "OtherLongTermDebtNoncurrent"],
    "long_term_debt_current": ["LongTermDebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent",
                               "NotesPayableCurrent"],
    "debt_current": ["DebtCurrent"],
    "short_term_debt": ["ShortTermBorrowings", "CommercialPaper"],
    "shares_outstanding": ["CommonStockSharesOutstanding"],
}


def _slim_facts(d: dict) -> dict:
    """Keep only annual (10-K) facts for the concepts we use; drops ~95% of the payload."""
    wanted = {c for lst in list(DURATION.values()) + list(INSTANT.values()) for c in lst}
    out = {"cik": d.get("cik"), "name": d.get("entityName"), "facts": {}}
    for tax in ("us-gaap", "dei"):
        for concept, body in d.get("facts", {}).get(tax, {}).items():
            if tax == "us-gaap" and concept not in wanted:
                continue
            if tax == "dei" and concept != "EntityCommonStockSharesOutstanding":
                continue
            rows = []
            for unit, facts in body.get("units", {}).items():
                for f in facts:
                    if f.get("form") not in ("10-K", "10-K/A", "10-KT", "20-F", "40-F") and concept != "EntityCommonStockSharesOutstanding":
                        continue
                    rows.append([f.get("start"), f["end"], f["val"], f.get("filed"), unit, f.get("fp")])
            if rows:
                out["facts"][concept] = rows
    return out


def company_facts(cik: int) -> dict:
    return _cached(f"facts_{cik:010d}", f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json",
                   _slim_facts)


def _days(a: str, b: str) -> int:
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def _series(facts: dict, concept: str, kind: str) -> dict[str, float]:
    """end_date -> value, latest filing wins (restatements override)."""
    out: dict[str, tuple[str, float]] = {}
    for start, end, val, filed, unit, fp in facts.get(concept, []):
        if kind == "duration":
            if not start or not 350 <= _days(start, end) <= 380:
                continue
        elif start:
            continue
        prev = out.get(end)
        if prev is None or (filed or "") > prev[0]:
            out[end] = (filed or "", float(val))
    return {k: v[1] for k, v in out.items()}


def annual_from_facts(facts_doc: dict, years: int = 12) -> pd.DataFrame:
    facts = facts_doc["facts"]
    # Fiscal year ends = end dates of annual net income (fallback revenue).
    ends: set[str] = set()
    for c in DURATION["net_income"] + DURATION["revenue"]:
        ends |= set(_series(facts, c, "duration"))
    if not ends:
        return pd.DataFrame()
    # Collapse ends that are a few days apart (52/53-week years) per fiscal year.
    ends_sorted = sorted(ends)
    fy_ends: list[str] = []
    for e in ends_sorted:
        if fy_ends and _days(fy_ends[-1], e) < 300:
            fy_ends[-1] = e  # keep latest within the window
        else:
            fy_ends.append(e)
    fy_ends = fy_ends[-years:]

    def pick(series: dict[str, float], end: str):
        if end in series:
            return series[end]
        for k, v in series.items():
            if abs(_days(k, end)) <= 10:
                return v
        return None

    rows = []
    for end in fy_ends:
        # Label = calendar year holding most of the fiscal year (Jan-May year ends -> prior year).
        row = {"fiscal_year_end": end, "fiscal_year": int(end[:4]) if int(end[5:7]) >= 6 else int(end[:4]) - 1}
        for field, concepts in list(DURATION.items()) + list(INSTANT.items()):
            kind = "duration" if field in DURATION else "instant"
            val, src = None, None
            for c in concepts:
                v = pick(_series(facts, c, kind), end)
                if v is not None:
                    val, src = v, c
                    break
            row[field] = val
        rows.append(row)
    df = pd.DataFrame(rows).set_index("fiscal_year_end")
    # Total debt
    z = lambda c: df[c].fillna(0)
    df["total_debt"] = pd.concat([
        z("debt_combined"),
        z("long_term_debt") + z("short_term_debt"),
        z("long_term_debt_noncurrent") + np.maximum(z("long_term_debt_current"), z("debt_current")) + z("short_term_debt"),
    ], axis=1).max(axis=1)
    df["cash"] = np.maximum(z("cash_and_st_investments"), z("cash") + z("short_term_investments")).where(
        df["cash"].notna() | df["cash_and_st_investments"].notna())
    # Share counts sometimes tagged in millions or thousands by mistake: rescale outliers.
    for c in ("diluted_shares", "shares_outstanding"):
        med = df[c].median()
        if pd.notna(med):
            for scale in (1e3, 1e6):
                bad = df[c] * scale / med
                fix = (bad > 0.3) & (bad < 3) & (df[c] < med / 300)
                df.loc[fix, c] = df.loc[fix, c] * scale
    df["free_cash_flow"] = df["operating_cash_flow"] - df["capex"].fillna(0)
    # Latest cover-page share count as a fallback for BVPS
    dei = facts.get("EntityCommonStockSharesOutstanding", [])
    if dei:
        latest = max(dei, key=lambda r: r[1])
        df.attrs["shares_outstanding_latest"] = float(latest[2])
        df.attrs["shares_outstanding_date"] = latest[1]
    df.attrs["name"] = facts_doc.get("name")
    df.attrs["cik"] = facts_doc.get("cik")
    return df


def get_annual_financials(ticker: str, years: int = 12) -> pd.DataFrame:
    """Yearly financials (USD) for a ticker, newest last.

    Columns: revenue, operating_income, net_income, eps_diluted, dps, diluted_shares,
    operating_cash_flow, capex, dna, free_cash_flow, dividends, buybacks, stock_issued,
    interest_expense, equity (end of year), total_assets, goodwill, cash, total_debt,
    shares_outstanding. Missing values are NaN. df.attrs holds name, cik and the latest
    cover-page share count.
    """
    return annual_from_facts(company_facts(cik_for(ticker)), years)


if __name__ == "__main__":
    import sys
    pd.set_option("display.width", 200)
    pd.set_option("display.max_columns", 30)
    for t in sys.argv[1:] or ["AAPL"]:
        df = get_annual_financials(t)
        print(t, df.attrs.get("name"))
        print((df.drop(columns=["fiscal_year"]) / 1e6).round(1).T)
