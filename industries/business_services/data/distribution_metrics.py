"""Distribution study (Duet, 2026-12-18). Run from repo root:
    python3 industries/business_services/data/distribution_metrics.py
Inputs: inputs_webull_dist.py (Webull annual indicators; SEC EDGAR was blocked from this session) and
prices_2026-12-18.csv (Webull; Dec 17 close used). Writes distribution_metrics_2026-12-18.csv next to this file.

ROE (start equity) = EPS_t / book value per share_(t-1). Retained proxy = EPS gained per $1 of book added per share over the
period (NOT the repo's standard test, which needs dividends; deep dives run the standard test).
Rough buy price [Inference, study level only]: per-share normal EPS used as owner earnings, the same formulas as
tools/valuation.py (10% discount rate, 3% terminal growth, years 6-10 growth halfway; 20%-a-year price over the repo's
standard 5-year hold with payout = 1 - g / return on new capital). Checked against the Watsco deep dive: WSO comes out at
~$139 here vs $139.42 there. Net debt is NOT subtracted (EPS is already after interest), so leveraged names look
a bit better here than they will in a deep dive.
"""
import csv, os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from valuation import intrinsic_ev, ev_for_return  # noqa: E402

D = runpy.run_path(os.path.join(HERE, "inputs_webull_dist.py"))["D"]
P = {r["ticker"]: r for r in csv.DictReader(open(os.path.join(HERE, "prices_2026-12-18.csv")))}

# ticker: (normal EPS, growth yrs 1-5, return on new capital, exit P/E, margin of safety, note)  [Guess / Inference]
A = {
    "FAST": (1.18, 0.08, 0.30, 17, 0.25, "TTM 1.23 lifted by 2026 price and tariff pass-through; net margin 15-16% every year"),
    "GWW":  (40.0, 0.07, 0.30, 17, 0.25, "TTM 45.70 in an 'exceptional year'; 2025 35.54 after UK exit loss"),
    "MSM":  (4.60, 0.04, 0.15, 15, 0.30, "TTM 3.98 at depressed margin; 5y avg 4.86; peak 6.11"),
    "AIT":  (10.80, 0.07, 0.20, 15, 0.30, "TTM 11.29, FY27 guide 11.65-12.15; net margin at record 8.4-8.6%"),
    "CNM":  (2.20, 0.07, 0.18, 15, 0.30, "TTM 2.41; 2025 guide cuts; volumes soft"),
    "FERG": (9.80, 0.06, 0.25, 16, 0.25, "TTM 10.63; 5y avg 8.8"),
    "SITE": (4.00, 0.07, 0.12, 15, 0.30, "TTM 3.80, margins below 2021-22 peak; roll-up"),
    "POOL": (10.80, 0.06, 0.30, 17, 0.30, "TTM 10.88 after post-COVID fall; new CEO 2026"),
    "WCC":  (13.50, 0.05, 0.12, 13, 0.35, "TTM 15.89 data-centre boom; thin 3% net margin, leverage"),
    "GIC":  (2.00, 0.04, 0.20, 14, 0.35, "TTM 2.40; Leeds family controls"),
    "DXPE": (5.00, 0.05, 0.12, 13, 0.40, "TTM 6.01; energy-linked, levered roll-up"),
    "HWKN": (4.00, 0.07, 0.18, 16, 0.30, "TTM 4.12; water-treatment chemicals growing"),
    "WSO":  (11.30, 0.06, 0.60, 17, 0.25, "done in building_construction: buy $139.42"),
    "GPC":  (8.00, 0.03, 0.12, 13, 0.35, "2025 had $825m pension charge; split planned early 2027"),
    "RS":   (16.00, 0.03, 0.10, 12, 0.35, "metals service centre: steel price cycle"),
    "TRNS": (1.30, 0.06, 0.08, 15, 0.40, "FY26 EPS fell to 0.57; mostly calibration services"),
}


def avg(x):
    x = [v for v in x if v is not None]
    return sum(x) / len(x) if x else None


rows = []
for t, d in D.items():
    e, b, nm = d["eps"], d["bv"], d["nm"]
    roe = [e[i] / b[i + 1] for i in range(len(e) - 1) if b[i + 1] and b[i + 1] > 0]
    roe5 = roe[:5]
    k = min(5, len(e) - 1)
    ret5 = (e[0] - e[k]) / (b[0] - b[k]) if b[0] != b[k] else None
    kall = len(e) - 1
    retall = (e[0] - e[kall]) / (b[0] - b[kall]) if b[0] != b[kall] else None
    eps5 = avg(e[:5])
    px = float(P[t]["close_2026_12_17"])
    hi = float(P[t]["fifty_two_wk_high"])
    neps, g1, roic, exit_pe, mos, note = A[t]
    payout = max(0.3, 1 - g1 / roic)
    iv = intrinsic_ev(neps, g1, (g1 + 0.03) / 2, 0.03, 0.10)
    p20 = ev_for_return(neps, g1, payout, 5, exit_pe, 0.20)
    buy = min(iv * (1 - mos), p20)
    rows.append(dict(ticker=t, last_fy=d["fy"], years=len(e), roe_start_5y=avg(roe5), worst_roe=min(roe) if roe else None,
                     retained_proxy_5y=ret5, retained_proxy_all=retall, net_margin_5y=avg(nm[:5]),
                     worst_net_margin=min(nm), loss_years=sum(1 for x in nm if x < 0), liab_to_assets=d["dta"],
                     ocf_to_eps_5y=avg(d["ocf"][:5]) / eps5 if eps5 else None, price=px, vs_52w_high=px / hi - 1,
                     pe_ttm=px / float(P[t]["eps_ttm"]) if float(P[t]["eps_ttm"]) > 0 else None, normal_eps=neps,
                     pe_normal=px / neps, g=g1, intrinsic=iv, price_20pct=p20, mos=mos, rough_buy=buy,
                     fall_needed=1 - buy / px, note=note))

out = os.path.join(HERE, "distribution_metrics_2026-12-18.csv")
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    for r in rows:
        w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
for r in sorted(rows, key=lambda r: r["fall_needed"]):
    f = lambda v, p=0: "-" if v is None else (f"{v*100:.{p}f}%" if abs(v) < 5 else f"{v:.1f}")
    print(f"{r['ticker']:5} ROE5 {f(r['roe_start_5y'])} ret5 {r['retained_proxy_5y'] if r['retained_proxy_5y'] is None else round(r['retained_proxy_5y'],2)} "
          f"retAll {None if r['retained_proxy_all'] is None else round(r['retained_proxy_all'],2)} NM5 {f(r['net_margin_5y'],1)} "
          f"worstNM {f(r['worst_net_margin'],1)} px {r['price']:.2f} PEn {r['pe_normal']:.1f} IV {r['intrinsic']:.1f} "
          f"P20 {r['price_20pct']:.1f} buy {r['rough_buy']:.1f} fall {r['fall_needed']*100:.0f}% vsHi {r['vs_52w_high']*100:.0f}%")
