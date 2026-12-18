"""Builds the peer tables in ../_industry.md from peer_metrics_*.csv, smoothed_*.csv and webull_*.csv.
'Return on new equity' and per-share tests use 3-year averages at both ends (see smoothing in peer_metrics notes).
Cells marked n/m are distorted by spin-offs, write-offs or one-off gains in the base or end years (see footnotes)."""
import pandas as pd, numpy as np
D = "2026-12-18"
p = pd.read_csv(f"peer_metrics_{D}.csv", index_col=0)
s = pd.read_csv(f"smoothed_{D}.csv", index_col=0)
w = pd.read_csv("webull_2026-12-17.csv", index_col=0)
d = p.join(s).join(w)
d["pe_fy"] = np.where(d.eps_last > 0, d.price / d.eps_last, np.nan)
NM = {"eps_g_sm": "ETR CNP NWN VST HZN NFG MDU PCYO EXC FE",
      "inc_roe_sm": "EXC FE EIX MDU NFG ETR DTE PEG CEG VST NRG TLN HE",
      "rr_ps_sm": "DUK NI ETR CNP NWN VST NRG MDU NFG EIX PPL D FE EXC SWX RGCO"}
NM = {k: set(v.split()) for k, v in NM.items()}
d.loc[d.payout5 <= 0.01, "payout5"] = np.nan
pct = lambda x: "—" if pd.isna(x) else f"{x*100:.0f}%"
pct1 = lambda x: "—" if pd.isna(x) else f"{x*100:.1f}%"
num = lambda x, f="{:.1f}": "—" if pd.isna(x) or np.isinf(x) else f.format(x)
names = {"big_regulated": "Big regulated utilities (market value over ~$12B)", "power_producers": "Power producers (unregulated, sell power at market prices)",
         "mid_small_electric": "Mid and small electric utilities", "gas": "Gas utilities", "water": "Water utilities", "other": "Renewables and yieldcos"}
out = []
for g, gd in d.groupby("group", sort=False):
    gd = gd.sort_values("mktcap_b", ascending=False)
    out.append(f"\n### {names[g]}\n")
    out.append("| Ticker | Market value | Last FY | Net income | ROE 5y | ROE 10y | Worst ROE 10y | Return on new equity 10y | Retained, per share 10y | EPS growth/yr 10y | Book value/share growth 10y | Shares/yr 10y | Payout 5y | Capex ÷ depreciation 5y | Net debt ÷ EBITDA | P/E last FY | Div. yield | P/B |")
    out.append("|" + "---|" * 18)
    for t, r in gd.iterrows():
        f = lambda col, fn: "n/m" if t in NM.get(col, ()) else fn(r[col])
        out.append(f"| {t} | ${num(r.mktcap_b)}B | FY{int(r.fy)} | {int(r.ni):,} | {pct(r.roe5)} | {pct(r.roe10)} | {pct(r.roemin10)} | "
                   f"{f('inc_roe_sm', pct)} | {f('rr_ps_sm', pct)} | {f('eps_g_sm', pct1)} | {pct1(r.bvps_g10)} | {pct1(r.sh_g10)} | "
                   f"{pct(r.payout5)} | {num(r.capex_dna5)}{'×' if pd.notna(r.capex_dna5) and not np.isinf(r.capex_dna5) else ''} | "
                   f"{num(r.nd_ebitda)}{'×' if pd.notna(r.nd_ebitda) else ''} | {num(r.pe_fy, '{:.0f}')}{'×' if pd.notna(r.pe_fy) else ''} | {pct1(r['yield'])} | {num(r.pb)} |")
open(f"tables_{D}.md", "w").write("\n".join(out) + "\n")
reg = d[d.group.isin(["big_regulated", "mid_small_electric", "gas", "water"])]
ok = reg[~reg.index.isin(NM["inc_roe_sm"])]
print("median ROE10 regulated", reg.roe10.median(), "median return on new equity", ok.inc_roe_sm.median(),
      "share >=20%", (ok.inc_roe_sm >= 0.2).sum(), "of", ok.inc_roe_sm.notna().sum(), list(ok[ok.inc_roe_sm >= 0.2].index))
print("median payout", reg.payout5.median(), "median yield", reg["yield"].median(), "median eps g", reg.eps_g_sm.median(), "median pe", reg.pe_fy.median(), "median capex/dna", reg.capex_dna5.replace(np.inf,np.nan).median(), "median sh g", reg.sh_g10.median(), "nd/ebitda", reg.nd_ebitda.median())
