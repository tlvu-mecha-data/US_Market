"""Peer metrics for industries/financial_data_exchanges (run from repo root):
    python3 industries/financial_data_exchanges/data/peer_metrics.py
SEC EDGAR companyfacts via screen/sec_client (10-K facts) plus companyconcept for SBC, intangibles,
amortisation, acquisitions and dividends. ROE = NI_t / equity_(t-1). Per-share retained test =
(EPS_last - EPS_first) / sum(EPS - DPS) over the window; DPS = max(declared DPS, dividends paid / diluted shares)
so special dividends count. cash_eps adds back 77% of acquired-intangible amortisation.
"""
from pathlib import Path
OUT = Path(__file__).resolve().parent
import sys, json, pandas as pd
sys.path.insert(0, "/home/user/US_Market")
from screen.sec_client import _get, cik_for
T = "SPGI MCO MSCI VRSK EFX TRU BR FDS MORN ICE CME NDAQ CBOE TW MKTX FICO MIAX".split()
C = {"sbc":["ShareBasedCompensation","AllocatedShareBasedCompensationExpense"],
     "intang":["IntangibleAssetsNetExcludingGoodwill","FiniteLivedIntangibleAssetsNet"],
     "amort":["AmortizationOfIntangibleAssets"],
     "acq":["PaymentsToAcquireBusinessesNetOfCashAcquired"],
     "divdecl":["DividendsCommonStockCash","DividendsCommonStock","PaymentsOfDividendsCommonStock","PaymentsOfDividends"]}
res={}
for t in T:
    cik=cik_for(t); res[t]={}
    for k,cs in C.items():
        for c in cs:
            try: d=_get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{c}.json")
            except Exception as e: continue
            vals={}
            for u,fs in d["units"].items():
                for f in fs:
                    if f.get("form")!="10-K": continue
                    if f.get("start"):
                        days=(pd.Timestamp(f["end"])-pd.Timestamp(f["start"])).days
                        if not 350<=days<=380: continue
                    key=f["end"]
                    if key not in vals or f["filed"]>vals[key][0]: vals[key]=(f["filed"],f["val"])
            if vals: res[t][k]={e:v[1] for e,v in vals.items()}; break
    print(t, {k:len(v) for k,v in res[t].items()})
ex=res

import numpy as np
from screen.sec_client import get_annual_financials
from screen.metrics import adjust_splits
from screen.metrics import adjust_splits
T = "SPGI MCO MSCI VRSK EFX TRU BR FDS MORN ICE CME NDAQ CBOE TW MKTX FICO MIAX".split()
def near(d,end):
    for k,v in (d or {}).items():
        if abs((pd.Timestamp(k)-pd.Timestamp(end)).days)<=10: return float(v)
    return np.nan
rows=[]; long=[]
for t in T:
    df = adjust_splits(get_annual_financials(t, 12)).reset_index().astype({"revenue":float})
    for k in ex[t]: df[k]=[near(ex[t][k],e) for e in df.fiscal_year_end]
    for k in ("sbc","intang","amort","acq","divdecl"):
        if k not in df: df[k]=np.nan
    df=df.drop_duplicates("fiscal_year",keep="last").set_index("fiscal_year").drop(columns="fiscal_year_end").apply(pd.to_numeric, errors="coerce").replace(0.0, np.nan).astype(float)
    div = df.dividends.fillna(df.divdecl)
    df["dps2"]=np.fmax(df.dps.fillna(0), (div/df.diluted_shares).fillna(0))
    df["cash_eps"]=(df.net_income+0.77*df.amort.fillna(0))/df.diluted_shares
    df["roe"]=df.net_income/df.equity.shift(1)
    tang = df.equity - df.goodwill.fillna(0) - df.intang.fillna(0)
    ic = df.equity + df.total_debt.fillna(0) - df.cash.fillna(0)
    df["roic"]=df.operating_income*0.78/ic.shift(1)
    df["ic_tang"]=ic-df.goodwill.fillna(0)-df.intang.fillna(0)
    df["rotc"]=df.operating_income*0.78/df.ic_tang.shift(1)
    df["t"]=t; long.append(df)
    def rr(col, n):
        w=df.tail(n+1)
        if len(w)<n+1: return np.nan
        kept=(w[col]-w.dps2).iloc[1:].sum()
        return (w[col].iloc[-1]-w[col].iloc[0])/kept if kept>0 else np.nan
    w=df.tail(6); last=df.iloc[-1]
    keptc=(w.net_income-div.reindex(w.index).fillna(0)-(w.buybacks.fillna(0)-w.stock_issued.fillna(0))).iloc[1:].sum()
    rows.append(dict(t=t, fy=df.index[-1], rev=round(last.revenue/1e6), ni=round(last.net_income/1e6),
      om5=w.operating_income.iloc[1:].sum()/w.revenue.iloc[1:].sum(),
      roe5=df.roe.tail(5).mean(), roemin5=df.roe.tail(5).min(), roic5=df.roic.tail(5).mean(),
      rotc5=df.rotc.tail(5).median(),
      kept_share=keptc/w.net_income.iloc[1:].sum(),
      rr_c=(w.net_income.iloc[-1]-w.net_income.iloc[0])/keptc if keptc>0.1*w.net_income.iloc[1:].sum() else np.nan,
      rr_ps5=rr("eps_diluted",5), rr_ps10=rr("eps_diluted",10), rr_cash5=rr("cash_eps",5), rr_cash10=rr("cash_eps",10),
      eps0=w.eps_diluted.iloc[0], eps1=last.eps_diluted, eps10=df.eps_diluted.iloc[-11] if len(df)>=11 else np.nan,
      rev_g5=(w.revenue.iloc[-1]/w.revenue.iloc[0])**.2-1, eps_g5=(last.eps_diluted/w.eps_diluted.iloc[0])**.2-1 if w.eps_diluted.iloc[0]>0 and last.eps_diluted>0 else np.nan,
      cfo_ni=w.operating_cash_flow.iloc[1:].sum()/w.net_income.iloc[1:].sum(), capex_rev=w.capex.iloc[1:].sum()/w.revenue.iloc[1:].sum(),
      sbc_rev=last.sbc/last.revenue, sh5=w.diluted_shares.iloc[-1]/w.diluted_shares.iloc[0]-1,
      nd_ebitda=(last.total_debt-last.cash)/(last.operating_income+last.dna), acq5=w.acq.iloc[1:].sum()/1e6,
      gw=round(last.goodwill/1e6), eq=round(last.equity/1e6), dps=last.dps2, sh=last.diluted_shares/1e6))
out=pd.DataFrame(rows).set_index("t")
pd.set_option("display.width",300); pd.set_option("display.max_columns",40)
print(out.round(3).to_string())
out.round(4).to_csv(OUT/"peer_metrics_2026-12-17.csv")
pd.concat(long).round(4).to_csv(OUT/"yearly_2026-12-17.csv")
