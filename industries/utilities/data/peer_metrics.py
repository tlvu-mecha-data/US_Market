"""Peer metrics for industries/utilities (run from repo root):
    python3 industries/utilities/data/peer_metrics.py
SEC EDGAR companyfacts via screen/sec_client (10-K facts).
ROE = NI_t / equity_(t-1). Per-share retained test = (EPS_last - EPS_first) / sum(EPS - DPS) over the window.
Utilities keep earnings AND issue new shares, so two extra tests:
  incremental ROE = (NI_last - NI_first) / (equity_last - equity_first)   (every new $1 of equity, kept or raised)
  BVPS growth = book value per share growth (what a shareholder's stake compounds at)
Funding gap = sum(CFO - capex - dividends) / sum(NI): negative means the company borrows or sells shares to grow.
"""
from pathlib import Path
import sys, numpy as np, pandas as pd
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parents[2]))
from screen.sec_client import get_annual_financials, _get, cik_for
from screen.metrics import adjust_splits

GROUPS = {
 "big_regulated": "NEE SO DUK AEP D EXC SRE XEL ETR PEG ED WEC DTE AEE PPL CNP CMS ES FE EIX PCG NI EVRG LNT PNW ATO",
 "power_producers": "CEG VST NRG TLN",
 "mid_small_electric": "OGE IDA POR TXNM AVA OTTR MGEE HE BKH NWE ALE HZN",
 "gas": "SR OGS NJR SWX NWN CPK UTL NFG UGI MDU RGCO",
 "water": "AWK WTRG AWR CWT HTO MSEX YORW ARTNA CWCO GWRS PCYO",
 "other": "ORA CWEN",
}
DATE = "2026-12-18"

def cagr(a, b, n):
    return (b / a) ** (1 / n) - 1 if a and b and a > 0 and b > 0 and n > 0 else np.nan

EXTRA = {
 "ppe": ["PublicUtilitiesPropertyPlantAndEquipmentNet", "PropertyPlantAndEquipmentNet",
         "PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization"],
 "capex2": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets",
            "PaymentsForConstructionInProcess", "PaymentsToAcquireOtherPropertyPlantAndEquipment",
            "PaymentsForCapitalImprovements"],
}
def concept_series(cik, concepts, duration):
    """Pick the concept whose 10-K data reaches the latest year end; latest filing wins."""
    best = {}
    for c in concepts:
        try: d = _get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{c}.json")
        except Exception: continue
        vals = {}
        for fs in d["units"].values():
            for f in fs:
                if f.get("form") != "10-K": continue
                if duration != bool(f.get("start")): continue
                if duration and not 350 <= (pd.Timestamp(f["end"]) - pd.Timestamp(f["start"])).days <= 380: continue
                if f["end"] not in vals or f["filed"] > vals[f["end"]][0]: vals[f["end"]] = (f["filed"], f["val"])
        vals = {k: v[1] for k, v in vals.items()}
        if vals and (not best or max(vals) > max(best)): best = vals
    return best
def near(d, end):
    for k, v in d.items():
        if abs((pd.Timestamp(k) - pd.Timestamp(end)).days) <= 10: return float(v)
    return np.nan

rows, long = [], []
for g, ts in GROUPS.items():
    for t in ts.split():
        try:
            df = adjust_splits(get_annual_financials(t, 12)).reset_index()
        except Exception as e:
            print("skip", t, e); continue
        cik = cik_for(t)
        for k, cs in EXTRA.items():
            ser = concept_series(cik, cs, k != "ppe")
            df[k] = [near(ser, e) for e in df.fiscal_year_end]
        df = df.drop_duplicates("fiscal_year", keep="last").set_index("fiscal_year").drop(columns="fiscal_year_end")
        df = df.apply(pd.to_numeric, errors="coerce").replace(0.0, np.nan).astype(float)
        if len(df) < 4 or df.net_income.isna().all():
            print("skip", t, "short"); continue
        df["capex"] = df.capex.where(df.capex.notna(), df.capex2)
        df["dps2"] = np.fmax(df.dps.fillna(0), (df.dividends / df.diluted_shares).fillna(0))
        df["roe"] = df.net_income / df.equity.shift(1)
        df["bvps"] = df.equity / df.diluted_shares
        df["t"] = t; long.append(df)
        last = df.iloc[-1]
        def rr(n):
            w = df.eps_diluted.dropna().tail(n + 1)
            if len(w) < n + 1: return np.nan
            d = df.dps2.reindex(w.index)
            kept = (w - d).iloc[1:].sum()
            return (w.iloc[-1] - w.iloc[0]) / kept if kept > 0 else np.nan
        def inc_roe(n):
            w = df.tail(n + 1)
            if len(w) < n + 1: return np.nan
            de = w.equity.iloc[-1] - w.equity.iloc[0]
            return (w.net_income.iloc[-1] - w.net_income.iloc[0]) / de if de > 0 else np.nan
        w5 = df.tail(6).iloc[1:]
        n = len(df) - 1
        rows.append(dict(group=g, t=t, fy=df.index[-1], years=len(df),
            rev=round(last.revenue / 1e6) if pd.notna(last.revenue) else np.nan, ni=round(last.net_income / 1e6),
            roe5=df.roe.tail(5).mean(), roe10=df.roe.tail(10).mean(), roemin10=df.roe.tail(10).min(),
            rr_ps5=rr(5), rr_ps10=rr(10), inc_roe10=inc_roe(min(10, n)),
            eps_g10=cagr(df.eps_diluted.iloc[0], last.eps_diluted, n), eps_g5=cagr(df.eps_diluted.iloc[-6] if len(df) >= 6 else np.nan, last.eps_diluted, 5),
            bvps_g10=cagr(df.bvps.iloc[0], last.bvps, n), dps_g10=cagr(df.dps2.iloc[0], last.dps2, n),
            sh_g10=cagr(df.diluted_shares.iloc[0], last.diluted_shares, n),
            payout5=w5.dividends.sum() / w5.net_income.sum(),
            capex_dna5=w5.capex.sum() / w5.dna.sum() if w5.capex.notna().all() and w5.dna.notna().all() else np.nan,
            gap5=(w5.operating_cash_flow - w5.capex - w5.dividends.fillna(0)).sum() / w5.net_income.sum() if w5.capex.notna().all() else np.nan,
            capex_rev5=w5.capex.sum() / w5.revenue.sum() if w5.capex.notna().all() else np.nan,
            ppe_g5=cagr(df.ppe.iloc[-6] if len(df) >= 6 else np.nan, last.ppe, 5),
            ppe_g10=cagr(df.ppe.iloc[0], last.ppe, n),
            debt_g5=cagr(df.total_debt.iloc[-6] if len(df) >= 6 else np.nan, last.total_debt, 5),
            nd_ebitda=(last.total_debt - (last.cash if pd.notna(last.cash) else 0)) / (last.operating_income + last.dna),
            eq_ta=last.equity / last.total_assets,
            eps_first=df.eps_diluted.iloc[0], eps_last=last.eps_diluted, fy_first=df.index[0],
            eps_neg_yrs=int((df.eps_diluted < 0).sum()), dps=last.dps2, bvps=last.bvps, sh=last.diluted_shares / 1e6))
        print(t, "ok", len(df))
out = pd.DataFrame(rows).set_index("t")
pd.set_option("display.width", 320); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
print(out.round(3).to_string())
out.round(4).to_csv(OUT / f"peer_metrics_{DATE}.csv")
pd.concat(long).round(4).to_csv(OUT / f"yearly_{DATE}.csv")
