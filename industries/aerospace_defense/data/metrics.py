"""Aerospace & defense peer metrics from Webull annual data (SEC EDGAR was unreachable from the Duet workspace 2026-12-18).
Run from repo root:
  python3 industries/aerospace_defense/data/metrics.py industries/aerospace_defense/data/webull_A_2026-12-18.csv \
    industries/aerospace_defense/data/webull_B_2026-12-18.csv industries/aerospace_defense/data/prices_webull_2026-12-18.csv \
    industries/aerospace_defense/data/peer_metrics_2026-12-18.csv
ROE = diluted EPS / book value per share at start of year. Retained test = (EPS_last - EPS_first) / sum(EPS - DPS); rr10 column uses a 9-year window.
"""
import sys, numpy as np, pandas as pd
a, b, p, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
df = pd.concat([pd.read_csv(a), pd.read_csv(b)])
# TXT duplicate FY2023: keep the later end date
df = df.sort_values(["ticker","fiscal_year","end_date"]).drop_duplicates(["ticker","fiscal_year"], keep="last")
pr = pd.read_csv(p).set_index("ticker")
rows=[]
for t, d in df.groupby("ticker"):
    d = d.set_index("fiscal_year").sort_index()
    d["roe_s"] = d.diluted_eps / d.bvps.shift(1).where(d.bvps.shift(1) > 0)
    d["om"] = d.op_income / d.revenue
    d["dps0"] = d.dps.fillna(0)
    inc = d[d.revenue.notna()]
    last = inc.iloc[-1]
    def rr(n):
        w = inc.tail(n+1)
        if len(w) < n+1 or w.diluted_eps.isna().any(): return np.nan
        kept = (w.diluted_eps - w.dps0).iloc[1:].sum()
        return (w.diluted_eps.iloc[-1]-w.diluted_eps.iloc[0])/kept if kept>0 else np.nan
    def g(n):
        w = inc.tail(n+1)
        if len(w)<n+1: return np.nan
        a0,a1=w.revenue.iloc[0],w.revenue.iloc[-1]
        return (a1/a0)**(1/n)-1
    def ge(n):
        w = inc.tail(n+1)
        if len(w)<n+1: return np.nan
        a0,a1=w.diluted_eps.iloc[0],w.diluted_eps.iloc[-1]
        return (a1/a0)**(1/n)-1 if a0>0 and a1>0 else np.nan
    i5, i10 = inc.tail(5), inc.tail(10)
    roe = inc.roe_s
    sh = inc.diluted_shares
    px = pr.price.get(t, np.nan)
    rows.append(dict(t=t, fy=int(inc.index[-1]), yrs=len(inc), rev=round(last.revenue/1e6), ni=round(last.net_income/1e6),
      om_last=last.om, om5=i5.op_income.sum()/i5.revenue.sum(), om10=i10.op_income.sum()/i10.revenue.sum(), om_min10=i10.om.min(),
      roe_last=roe.iloc[-1], roe5=roe.tail(5).mean(), roe10=roe.tail(10).mean(), roe_min10=roe.tail(10).min(),
      rr5=rr(5), rr10=rr(9), rev_g5=g(5), rev_g10=g(9) if len(inc)>=10 else np.nan, eps_g5=ge(5),
      ocf_ni5=(inc.ocf_ps*inc.diluted_shares).tail(5).sum()/inc.net_income.tail(5).sum(),
      sh5=sh.iloc[-1]/sh.iloc[-6]-1 if len(sh)>=6 else np.nan, bvps=d.bvps.iloc[-1], eps=last.diluted_eps, dps=last.dps,
      price=px, mcap_b=pr.market_value.get(t,np.nan)/1e9, pe_fy=px/last.diluted_eps if last.diluted_eps>0 else np.nan,
      pe_ttm=px/pr.eps_ttm.get(t,np.nan) if pr.eps_ttm.get(t,0)>0 else np.nan,
      off_high=px/pr["52w_high"].get(t,np.nan)-1))
o = pd.DataFrame(rows).set_index("t")
pd.set_option("display.width",400); pd.set_option("display.max_columns",60)
print(o.round(3).to_string())
o.round(4).to_csv(out)
