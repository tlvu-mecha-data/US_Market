"""Peer metrics for industries/pharma_biotech (run from repo root):
    python3 industries/pharma_biotech/data/peer_metrics.py
Same method as industries/financial_data_exchanges/data/peer_metrics.py: SEC EDGAR companyfacts via screen/sec_client
(10-K facts) plus companyconcept for SBC, intangibles, amortisation, acquisitions and dividends.
ROE = NI_t / equity_(t-1). Per-share retained test = (EPS_last - EPS_first) / sum(EPS - DPS) over the window;
DPS = max(declared DPS, dividends paid / diluted shares). Cyclical extras: worst operating margin and worst ROE in
the last 10 years (bad-year column), and 10-year averages.
"""
from pathlib import Path
import sys
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from screen.sec_client import _get, cik_for, get_annual_financials
from screen.metrics import adjust_splits

T = ("JNJ LLY MRK PFE ABBV BMY AMGN GILD REGN VRTX BIIB ZTS IDXX TEVA VTRS OGN ALNY BMRN UTHR NBIX EXEL RPRX JAZZ "
     "HALO CORT ELAN ACAD SUPN LNTH ADMA ANIP HRMY TGTX KRYS PAHC COLL LGND PBH AMPH").split()
C = {"sbc": ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"],
     "intang": ["IntangibleAssetsNetExcludingGoodwill", "FiniteLivedIntangibleAssetsNet"],
     "amort": ["AmortizationOfIntangibleAssets"],
     "acq": ["PaymentsToAcquireBusinessesNetOfCashAcquired"],
     "divdecl": ["DividendsCommonStockCash", "DividendsCommonStock", "PaymentsOfDividendsCommonStock", "PaymentsOfDividends"],
     "gp": ["GrossProfit"],
     "cogs": ["CostOfGoodsAndServicesSold", "CostOfRevenue", "CostOfGoodsSold"],
     "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
                "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"],
     "intexp": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt", "InterestIncomeExpenseNonoperatingNet"],
     "rpo": ["RevenueRemainingPerformanceObligation"],
     "rd": ["ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"],
     "iprd": ["ResearchAndDevelopmentInProcess", "AcquiredInProcessResearchAndDevelopmentExpense"]}

def extras(t):
    cik = cik_for(t); res = {}
    for k, cs in C.items():
        for c in cs:
            try: d = _get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{c}.json")
            except Exception: continue
            vals = {}
            for u, fs in d["units"].items():
                for f in fs:
                    if f.get("form") != "10-K": continue
                    if f.get("start"):
                        days = (pd.Timestamp(f["end"]) - pd.Timestamp(f["start"])).days
                        if not 350 <= days <= 380: continue
                    key = f["end"]
                    if key not in vals or f["filed"] > vals[key][0]: vals[key] = (f["filed"], f["val"])
            if vals: res[k] = {e: v[1] for e, v in vals.items()}; break
    return res

def near(d, end):
    for k, v in (d or {}).items():
        if abs((pd.Timestamp(k) - pd.Timestamp(end)).days) <= 10: return float(v)
    return np.nan

rows, long = [], []
for t in T:
    try:
        ex = extras(t)
        df = adjust_splits(get_annual_financials(t, 12)).reset_index().astype({"revenue": float})
    except Exception as e:
        print(t, "FAILED", e); continue
    for k in ex: df[k] = [near(ex[k], e) for e in df.fiscal_year_end]
    for k in C:
        if k not in df: df[k] = np.nan
    df = (df.drop_duplicates("fiscal_year", keep="last").set_index("fiscal_year").drop(columns="fiscal_year_end")
            .apply(pd.to_numeric, errors="coerce").replace(0.0, np.nan).astype(float))
    # Operating income fallback (ETN, EMR, WWD don't tag it): pre-tax income + interest expense
    ie = df.interest_expense.fillna(df.intexp).abs().fillna(0)
    df["op_src"] = np.where(df.operating_income.notna(), 1.0, 0.0)
    df["operating_income"] = df.operating_income.fillna(df.pretax + ie)
    df["gp2"] = df.gp.fillna(df.revenue - df.cogs)
    div = df.dividends.fillna(df.divdecl)
    df["dps2"] = np.fmax(df.dps.fillna(0), (div / df.diluted_shares).fillna(0))
    df["om"] = df.operating_income / df.revenue
    df["roe"] = df.net_income / df.equity.shift(1)
    ic = df.equity + df.total_debt.fillna(0) - df.cash.fillna(0)
    df["roic"] = df.operating_income * 0.78 / ic.shift(1)
    df["ic_tang"] = ic - df.goodwill.fillna(0) - df.intang.fillna(0)
    df["rotc"] = df.operating_income * 0.78 / df.ic_tang.shift(1)
    df["t"] = t; long.append(df)
    def rr(col, n):
        w = df.tail(n + 1)
        if len(w) < n + 1 or w[col].isna().any(): return np.nan
        kept = (w[col] - w.dps2).iloc[1:].sum()
        return (w[col].iloc[-1] - w[col].iloc[0]) / kept if kept > 0 else np.nan
    w = df.tail(6); last = df.iloc[-1]; d10 = df.tail(10)
    keptc = (w.net_income - div.reindex(w.index).fillna(0) - (w.buybacks.fillna(0) - w.stock_issued.fillna(0))).iloc[1:].sum()
    g = lambda a, b, n: (b / a) ** (1 / n) - 1 if a > 0 and b > 0 else np.nan
    try:
     rows.append(dict(t=t, fy=df.index[-1], yrs=len(df), rev=round(last.revenue / 1e6), ni=round(last.net_income / 1e6),
        gm=last.gp2 / last.revenue, gm5=w.gp2.iloc[1:].sum() / w.revenue.iloc[1:].sum(), op_tagged=last.op_src,
        rd_rev=w.rd.iloc[1:].sum() / w.revenue.iloc[1:].sum(), iprd5=w.iprd.iloc[1:].sum() / 1e6, amort_rev=w.amort.iloc[1:].sum() / w.revenue.iloc[1:].sum(),
        om_adj5=(w.operating_income + w.amort.fillna(0) + w.iprd.fillna(0)).iloc[1:].sum() / w.revenue.iloc[1:].sum(),
        om_last=last.om, om5=w.operating_income.iloc[1:].sum() / w.revenue.iloc[1:].sum(),
        om10=d10.operating_income.sum() / d10.revenue.sum(), om_min10=d10.om.min(),
        roe_last=last.roe, roe5=df.roe.tail(5).mean(), roe10=df.roe.tail(10).mean(), roe_min10=df.roe.tail(10).min(),
        roic5=df.roic.tail(5).mean(), rotc5=df.rotc.tail(5).median(),
        rr_c=(w.net_income.iloc[-1] - w.net_income.iloc[0]) / keptc if keptc > 0.1 * w.net_income.iloc[1:].sum() else np.nan,
        rr_ps5=rr("eps_diluted", 5), rr_ps10=rr("eps_diluted", 10),
        eps0=w.eps_diluted.iloc[0], eps1=last.eps_diluted, eps10=df.eps_diluted.iloc[-11] if len(df) >= 11 else np.nan,
        rev_g5=g(w.revenue.iloc[0], w.revenue.iloc[-1], 5), rev_g10=g(df.revenue.iloc[-11], last.revenue, 10) if len(df) >= 11 else np.nan,
        eps_g5=g(w.eps_diluted.iloc[0], last.eps_diluted, 5),
        cfo_ni=w.operating_cash_flow.iloc[1:].sum() / w.net_income.iloc[1:].sum(),
        fcf_ni=(w.operating_cash_flow - w.capex.fillna(0)).iloc[1:].sum() / w.net_income.iloc[1:].sum(),
        capex_rev=w.capex.iloc[1:].sum() / w.revenue.iloc[1:].sum(),
        sbc_rev=last.sbc / last.revenue, sh5=w.diluted_shares.iloc[-1] / w.diluted_shares.iloc[0] - 1,
        nd_ebitda=(last.total_debt - last.cash) / (last.operating_income + last.dna),
        acq5=w.acq.iloc[1:].sum() / 1e6, gw=last.goodwill / 1e6, eq=last.equity / 1e6,
        dps=last.dps2, sh=last.diluted_shares / 1e6))
    except Exception as e:
     print(t, "metrics FAILED", e); continue
    print(t, "ok", df.index[0], "-", df.index[-1])
out = pd.DataFrame(rows).set_index("t")
pd.set_option("display.width", 400); pd.set_option("display.max_columns", 60)
print(out.round(3).to_string())
out.round(4).to_csv(OUT / "peer_metrics_2026-12-21.csv")
pd.concat(long).round(4).to_csv(OUT / "yearly_2026-12-21.csv")
