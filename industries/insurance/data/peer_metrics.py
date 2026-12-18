"""Peer metrics for industries/insurance (run from repo root):
    python3 industries/insurance/data/peer_metrics.py
SEC EDGAR companyfacts via screen/sec_client (10-K facts) + companyconcept for premiums earned, claims and pretax income.
ROE = NI_t / equity_(t-1). Book value per share = equity / diluted shares. Per-share retained test over the window =
(EPS_last - EPS_first) / sum(EPS - DPS). Loss ratio = claims incurred / net premiums earned (P&C only, rough:
tags differ by company). Broker margin = (pretax income + interest) / revenue.
"""
from pathlib import Path
import sys
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from screen.sec_client import _get, cik_for, get_annual_financials
from screen.metrics import adjust_splits

GROUPS = {
 "pc": "PGR ALL CB TRV HIG AIG ACGL EG MKL WRB RNR CINF AFG THG AXS MCY SIGI WTM RLI KNSL SKWD PLMR HCI UVE AMSF SAFT HG",
 "life": "MET PRU RGA AFL GL PRI UNM PFG CNO",
 "broker": "MRSH AON AJG WTW BRO ERIE RYAN CRVL GSHD",
 "spec": "FNF ORI FAF AIZ ESNT MTG RDN NMIH AGO",
}
C = {"prem": ["PremiumsEarnedNet", "PremiumsEarnedNetPropertyAndCasualty"],
     "loss": ["PolicyholderBenefitsAndClaimsIncurredNet", "LiabilityForUnpaidClaimsAndClaimsAdjustmentExpenseIncurredClaims1",
              "IncurredClaimsPropertyCasualtyAndLiability"],
     "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
                "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"]}

def concept(cik, cs):
    for c in cs:
        try: d = _get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{c}.json")
        except Exception: continue
        vals = {}
        for u, fs in d["units"].items():
            for f in fs:
                if f.get("form") != "10-K" or not f.get("start"): continue
                days = (pd.Timestamp(f["end"]) - pd.Timestamp(f["start"])).days
                if not 350 <= days <= 380: continue
                if f["end"] not in vals or f["filed"] > vals[f["end"]][0]: vals[f["end"]] = (f["filed"], f["val"])
        if vals: return {int(e[:4]): float(v[1]) for e, v in vals.items()}
    return {}

rows, long = [], []
for g, ts in GROUPS.items():
    for t in ts.split():
        try:
            cik = cik_for(t)
            df = adjust_splits(get_annual_financials(t, 12)).reset_index()
        except Exception as e:
            print(t, "ERR", e); continue
        df = df.sort_values("fiscal_year").tail(11).set_index("fiscal_year")
        for k in ["revenue", "net_income", "equity", "eps_diluted", "dps", "diluted_shares", "dividends", "interest_expense", "total_debt"]:
            df[k] = pd.to_numeric(df[k], errors="coerce")
        ex = {k: concept(cik, cs) for k, cs in C.items()}
        df["roe"] = df.net_income / df.equity.shift(1)
        df["bvps"] = df.equity / df.diluted_shares
        dpsx = np.fmax(df.dps.fillna(0), (df.dividends / df.diluted_shares).fillna(0))
        df["prem"] = [ex["prem"].get(y, np.nan) for y in df.index]
        df["loss"] = [ex["loss"].get(y, np.nan) for y in df.index]
        df["pretax"] = [ex["pretax"].get(y, np.nan) for y in df.index]
        df["loss_ratio"] = df.loss / df.prem
        df["margin"] = (df.pretax + df.interest_expense.fillna(0)) / df.revenue
        for y, r in df.iterrows():
            long.append({"ticker": t, "group": g, "year": y, **{k: r[k] for k in
                ["revenue", "net_income", "equity", "eps_diluted", "dps", "diluted_shares", "dividends", "roe", "bvps",
                 "prem", "loss", "loss_ratio", "pretax", "margin", "total_debt"]}})
        last = df.iloc[-1]; n = len(df) - 1
        e = df.eps_diluted; kept = (e - dpsx).iloc[1:].sum()
        rec = {"ticker": t, "group": g, "last_year": df.index[-1], "revenue": last.revenue / 1e6, "net_income": last.net_income / 1e6,
               "equity": last.equity / 1e6, "rev_cagr": (df.revenue.iloc[-1] / df.revenue.iloc[0]) ** (1 / n) - 1 if df.revenue.iloc[0] > 0 else np.nan,
               "roe_last": last.roe, "roe_avg": df.roe.iloc[1:].mean(), "roe_worst": df.roe.iloc[1:].min(),
               "bvps": last.bvps, "bvps_cagr": (df.bvps.iloc[-1] / df.bvps.iloc[0]) ** (1 / n) - 1 if df.bvps.iloc[0] > 0 else np.nan,
               "eps": e.iloc[-1], "retained_ps": (e.iloc[-1] - e.iloc[0]) / kept if kept > 0 else np.nan,
               "loss_ratio_avg": df.loss_ratio.iloc[1:].mean(), "loss_ratio_worst": df.loss_ratio.iloc[1:].max(),
               "margin_avg": df.margin.iloc[1:].mean(), "debt": last.total_debt / 1e6, "shares": last.diluted_shares / 1e6, "years": n}
        rows.append(rec); print(t, {k: round(v, 3) if isinstance(v, float) else v for k, v in rec.items() if k in ("roe_avg", "roe_worst", "retained_ps", "bvps_cagr")})
pd.DataFrame(rows).to_csv(OUT / "peer_metrics_2026-12-18.csv", index=False)
pd.DataFrame(long).to_csv(OUT / "yearly_2026-12-18.csv", index=False)
