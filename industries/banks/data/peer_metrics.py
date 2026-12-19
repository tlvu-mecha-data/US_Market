"""Peer metrics for industries/banks (run from repo root):  python3 industries/banks/data/peer_metrics.py
SEC EDGAR companyfacts (10-K) via screen/sec_client + companyconcept for loans, deposits, provisions, preferred equity.
ROE = NI common / common equity at start of year (preferred removed where tagged). ROA = NI / average assets.
Per-share retained test (10y) = (EPS_last - EPS_first) / sum(EPS - DPS). Provision ratio = provision / average loans
(worst year in window = stress proxy; 2020 COVID and 2023 regional stress inside the window).
"""
from pathlib import Path
import sys
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[3]; OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from screen.sec_client import _get, cik_for, get_annual_financials
from screen.metrics import adjust_splits
GROUPS = {
 "money_center": "JPM BAC WFC C",
 "custody": "BNY STT NTRS",
 "super_regional": "USB PNC TFC MTB FITB HBAN RF KEY CFG FCNCA",
 "regional": "CBSH CFR WAL EWBC PNFP WTFC ZION BOKF FHN WBS SSB UMBF ONB PB BPOP FBP",
 "small_mid": "FFIN GBCI CVBF WABC BANF CASH SFBS HOMB SBCF FCF CBU TCBI",
}
C = {"loans": ["LoansAndLeasesReceivableNetReportedAmount", "LoansAndLeasesReceivableNetOfDeferredIncome", "FinancingReceivableExcludingAccruedInterestBeforeAllowanceForCreditLoss"],
     "deposits": ["Deposits"],
     "prov": ["ProvisionForLoanLeaseAndOtherLosses", "ProvisionForLoanAndLeaseLosses", "ProvisionForCreditLosses", "CreditLossExpense"],
     "pref": ["PreferredStockValue", "PreferredStockValueOutstanding"]}

def concept(cik, cs, flow=True):
    for c in cs:
        try: d = _get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{c}.json")
        except Exception: continue
        v = {}
        for u, fs in d["units"].items():
            for f in fs:
                if f.get("form") != "10-K": continue
                if flow:
                    if not f.get("start") or not 350 <= (pd.Timestamp(f["end"]) - pd.Timestamp(f["start"])).days <= 380: continue
                elif f.get("start"): continue
                if f["end"] not in v or f["filed"] > v[f["end"]][0]: v[f["end"]] = (f["filed"], f["val"])
        if v: return {int(e[:4]): float(x[1]) for e, x in v.items()}
    return {}

rows, long = [], []
for g, ts in GROUPS.items():
    for t in ts.split():
        try:
            cik = cik_for(t); df = adjust_splits(get_annual_financials(t, 12)).reset_index()
        except Exception as e:
            print(t, "ERR", e); continue
        df = df.sort_values("fiscal_year").tail(11).set_index("fiscal_year")
        for k in ["net_income", "equity", "total_assets", "eps_diluted", "dps", "diluted_shares", "dividends"]:
            df[k] = pd.to_numeric(df[k], errors="coerce")
        ex = {"loans": concept(cik, C["loans"], False), "deposits": concept(cik, C["deposits"], False),
              "prov": concept(cik, C["prov"]), "pref": concept(cik, C["pref"], False)}
        for k in ex: df[k] = [ex[k].get(y, np.nan) for y in df.index]
        df["ceq"] = df.equity - df.pref.fillna(0)
        df["roe"] = df.net_income / df.ceq.shift(1)
        df["roa"] = df.net_income / ((df.total_assets + df.total_assets.shift(1)) / 2)
        df["bvps"] = df.ceq / df.diluted_shares
        df["prov_ratio"] = df.prov / ((df.loans + df.loans.shift(1)) / 2)
        dpsx = np.fmax(df.dps.fillna(0), (df.dividends / df.diluted_shares).fillna(0))
        for y, r in df.iterrows():
            long.append({"ticker": t, "group": g, "year": y, **{k: r[k] for k in ["net_income", "equity", "pref", "ceq", "total_assets", "loans", "deposits",
                         "prov", "eps_diluted", "dps", "diluted_shares", "dividends", "roe", "roa", "bvps", "prov_ratio"]}})
        e = df.eps_diluted; kept = (e - dpsx).iloc[1:].sum(); n = len(df) - 1; last = df.iloc[-1]
        cg = lambda s: (s.iloc[-1] / s.iloc[0]) ** (1 / n) - 1 if s.iloc[0] > 0 and s.iloc[-1] > 0 else np.nan
        rec = {"ticker": t, "group": g, "last_year": df.index[-1], "assets": last.total_assets / 1e6, "net_income": last.net_income / 1e6,
               "roe_last": last.roe, "roe_avg": df.roe.iloc[1:].mean(), "roe_worst": df.roe.iloc[1:].min(), "roa_avg": df.roa.iloc[1:].mean(),
               "bvps": last.bvps, "bvps_cagr": cg(df.bvps), "loan_cagr": cg(df.loans), "eps": e.iloc[-1], "eps_cagr": cg(e),
               "retained_ps": (e.iloc[-1] - e.iloc[0]) / kept if kept > 0 else np.nan, "prov_avg": df.prov_ratio.iloc[1:].mean(),
               "prov_worst": df.prov_ratio.iloc[1:].max(), "loans_dep": last.loans / last.deposits if last.deposits else np.nan,
               "eq_assets": last.ceq / last.total_assets, "shares": last.diluted_shares / 1e6}
        rows.append(rec); print(t, round(rec["roe_avg"], 3), round(rec["roa_avg"], 4), rec["retained_ps"])
pd.DataFrame(rows).to_csv(OUT / "peer_metrics_2026-12-19.csv", index=False)
pd.DataFrame(long).to_csv(OUT / "yearly_2026-12-19.csv", index=False)
