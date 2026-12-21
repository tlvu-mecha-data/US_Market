"""Latest-quarter facts for media_entertainment deep dives (run from repo root):
    python3 industries/media_entertainment/data/latest_quarter.py CAT DE ...
TTM = last 10-K year + this year's YTD - last year's same YTD (10-Q). Balance sheet = latest 10-Q/10-K instant.
"""
import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
import pandas as pd
from screen.sec_client import _get, cik_for

FLOW = {"rev": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet"],
        "op": ["OperatingIncomeLoss"], "ni": ["NetIncomeLoss", "ProfitLoss"],
        "eps": ["EarningsPerShareDiluted"], "da": ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization", "Depreciation"],
        "amort": ["AmortizationOfIntangibleAssets"], "capex": ["PaymentsToAcquirePropertyPlantAndEquipment"],
        "sbc": ["ShareBasedCompensation"], "rd": ["ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"], "iprd": ["ResearchAndDevelopmentInProcess", "AcquiredInProcessResearchAndDevelopmentExpense"],
        "int": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt"]}
INST = {"cash": ["CashAndCashEquivalentsAtCarryingValue"], "sti": ["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent"], "lti": ["MarketableSecuritiesNoncurrent", "AvailableForSaleSecuritiesDebtSecuritiesNoncurrent", "LongTermInvestments"],
        "ltd": ["LongTermDebtNoncurrent", "LongTermDebt"], "ltdc": ["LongTermDebtCurrent"],
        "std": ["ShortTermBorrowings", "CommercialPaper"], "debt_all": ["DebtCurrent"],
        "eq": ["StockholdersEquity"], "mi": ["MinorityInterest"],
        "shares": ["WeightedAverageNumberOfDilutedSharesOutstanding"]}

def facts(cik):
    return _get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json")["facts"]

def series(f, names):
    for n in names:
        for ns in ("us-gaap",):
            if n in f.get(ns, {}):
                u = f[ns][n]["units"]; k = list(u)[0]
                return pd.DataFrame(u[k])
    return None

for t in sys.argv[1:]:
    f = facts(cik_for(t)); out = {"t": t}
    for k, ns in FLOW.items():
        d = series(f, ns)
        if d is None: continue
        d = d[d.form.isin(["10-K", "10-Q"])].copy()
        d["days"] = (pd.to_datetime(d.end) - pd.to_datetime(d.start)).dt.days
        d = d.sort_values("filed").drop_duplicates(["start", "end"], keep="last")
        fy = d[(d.days > 350) & (d.days < 380)].sort_values("end")
        if fy.empty: continue
        last_fy = fy.iloc[-1]
        ytd = d[(pd.to_datetime(d.start) > pd.to_datetime(last_fy.end)) & (d.days > 80)].sort_values("end")
        if ytd.empty:
            out[k] = last_fy.val; out[k + "_end"] = last_fy.end; continue
        y = ytd.iloc[-1]
        prev_end = (pd.to_datetime(y.end) - pd.DateOffset(years=1))
        p = d[(abs((pd.to_datetime(d.end) - prev_end).dt.days) < 8) & (abs(d.days - y.days) < 8)]
        if p.empty: out[k] = last_fy.val; out[k + "_end"] = last_fy.end; continue
        out[k] = last_fy.val + y.val - p.iloc[-1].val; out[k + "_end"] = "TTM " + y.end
    for k, ns in INST.items():
        d = series(f, ns)
        if d is None: continue
        d = d[d.form.isin(["10-K", "10-Q"])]
        if k == "shares":
            d = d[d.start.notna()]
            d = d[(pd.to_datetime(d.end) - pd.to_datetime(d.start)).dt.days < 100]
        d = d.sort_values(["end", "filed"])
        out[k] = d.iloc[-1].val; out[k + "_end"] = d.iloc[-1].end
    out = {k: (float(v) if hasattr(v, "dtype") else v) for k, v in out.items()}
    for k, v in out.items():
        if isinstance(v, float) and k not in ("eps",) and abs(v) > 1e4: out[k] = round(v / 1e6, 1)
    print(json.dumps(out))
