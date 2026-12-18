"""Broker extras (run from repo root): operating income, intangible amortisation, acquisitions, SBC, D&A, capex,
interest, debt, cash, from SEC companyfacts 10-K + latest 10-Q balance sheet. Writes broker_extras_2026-12-18.csv."""
from pathlib import Path
import sys
import pandas as pd
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
from screen.sec_client import _get, cik_for, get_annual_financials
C = {"opinc": ["OperatingIncomeLoss"], "amort": ["AmortizationOfIntangibleAssets"],
     "acq": ["PaymentsToAcquireBusinessesNetOfCashAcquired"], "sbc": ["ShareBasedCompensation"],
     "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
                "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"]}
rows = []
for t in sys.argv[1:]:
    cik = cik_for(t); fin = get_annual_financials(t, 11).reset_index().set_index("fiscal_year")
    for k, cs in C.items():
        for c in cs:
            try: d = _get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{c}.json")
            except Exception: continue
            v = {}
            for u, fs in d["units"].items():
                for f in fs:
                    if f.get("form") != "10-K" or not f.get("start"): continue
                    if not 350 <= (pd.Timestamp(f["end"]) - pd.Timestamp(f["start"])).days <= 380: continue
                    if f["end"] not in v or f["filed"] > v[f["end"]][0]: v[f["end"]] = (f["filed"], f["val"])
            if v:
                fin[k] = [dict((int(e[:4]), x[1]) for e, x in v.items()).get(y) for y in fin.index]; break
    fin["ticker"] = t; rows.append(fin)
df = pd.concat(rows).reset_index()
cols = ["ticker", "fiscal_year", "revenue", "opinc", "pretax", "net_income", "amort", "acq", "sbc", "dna", "capex", "interest_expense",
        "dividends", "buybacks", "stock_issued", "equity", "total_debt", "cash", "diluted_shares", "eps_diluted"]
df = df[[c for c in cols if c in df.columns]]
df.to_csv(Path(__file__).parent / "broker_extras_2026-12-18.csv", index=False)
pd.set_option("display.width", 250)
num = df.select_dtypes("number").columns.difference(["fiscal_year", "eps_diluted"])
df[num] = df[num].astype(float) / 1e6
print(df.round(0).to_string(index=False))
