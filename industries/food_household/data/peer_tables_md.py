"""Print the peer tables (markdown) for the consumer staples study from peer_metrics_2026-12-18.csv. Run from repo root:
    python3 industries/food_household/data/peer_tables_md.py
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = {r["ticker"]: r for r in csv.DictReader(open(os.path.join(HERE, "peer_metrics_2026-12-18.csv")))}
NEG = {"PM", "MO", "CL", "CLX", "HLF", "BRBR", "COKE", "KMB"}  # equity negative or near zero: ROE not meaningful
GROUPS = [
    ("3a. Beverages", "KO PEP KDP MNST COKE FIZZ COCO CELH STZ TAP SAM"),
    ("3b. Tobacco", "PM MO TPB"),
    ("3c. Household and personal products", "PG CL KMB CLX CHD EL ELF IPAR ENR SPB EPC HLF NUS UG"),
    ("3d. Packaged food, big", "MDLZ HSY GIS KHC MKC HRL CPB SJM CAG TSN ADM INGR LW POST FLO"),
    ("3e. Packaged food, small and mid", "JBSS TR JJSF BRBR FRPT VITL LWAY SMPL"),
    ("3f. Food, drug and discount retail", "COST WMT BJ PSMT CASY DG DLTR KR ACI SFM IMKTA WMK VLGEA NGVC"),
]


def pct(x):
    return "" if x == "" else f"{float(x) * 100:.0f}%"


def num(x, d=2):
    return "" if x == "" else f"{float(x):.{d}f}"


H = ("| Ticker | Last FY (yrs) | ROE 5y / all | Worst ROE | Retained 5y / all | Net margin 5y / all | Worst margin | Loss yrs "
     "| Worst EPS fall | Debt/assets | Mkt cap $B | P/E TTM | P/E on 5y avg EPS | vs 52-wk high |")
for title, tickers in GROUPS:
    print(f"### {title}\n\n{H}\n|" + "---|" * 14)
    for t in tickers.split():
        r = R[t]
        roe = "n/m (neg. equity)" if t in NEG else f"{pct(r['roe_start_5y'])} / {pct(r['roe_start_all'])}"
        wroe = "n/m" if t in NEG else pct(r["worst_roe"])
        ret = "n/m" if t in NEG else f"{num(r['retained_proxy_5y']) or 'n/m'} / {num(r['retained_proxy_all']) or 'n/m'}"
        fall = "0%" if r["worst_eps_fall"] in ("", "0.0") else ("to a loss" if float(r["worst_eps_fall"]) <= -1 else pct(r["worst_eps_fall"]))
        pe = r["pe_ttm"]
        pe = "loss" if pe and float(pe) < 0 else num(pe, 1)
        pen = r["pe_on_5y_avg_eps"]
        print(f"| {t} | {r['last_fy']} ({r['years']}) | {roe} | {wroe} | {ret} | {pct(r['net_margin_5y'])} / {pct(r['net_margin_all'])} "
              f"| {pct(r['worst_net_margin'])} | {r['loss_years']} | {fall} | {num(r['debt_to_assets'])} | {num(r['mktcap_bn'], 1)} "
              f"| {pe} | {num(pen, 1) if pen else 'n/m'} | {pct(r['vs_52w_high'])} |")
    print()
