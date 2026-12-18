"""Peer metrics for the consumer staples study (food_household, beverages, staples retail). Run from repo root:
    python3 industries/food_household/data/peer_metrics_webull.py > industries/food_household/data/peer_metrics_2026-12-18.csv
SEC EDGAR (data.sec.gov) was blocked from the Duet session on 2026-12-18, so the inputs come from the Webull connector:
get_financial_indicators, ANNUAL, 10 periods (inputs_webull_a/b/c.py, pulled 2026-12-18) and get_stock_snapshot prices
(prices_2026-12-18.csv, intraday 2026-12-18). Treat as [Reference] until each deep dive checks the 10-K.

ROE (start equity) = diluted EPS_t / book value per share_(t-1); skipped when start book value <= 0.
Retained proxy = (EPS_last - EPS_first) / (BVPS_last - BVPS_first): EPS gained per $1 of book added per share. NOT the repo
standard test (needs dividends per share); buybacks distort it. Deep dives run the standard test.

Data fixes (see comments in the input files):
- WMT: 3:1 split (2024) not adjusted in FY2017-18 -> keep newest 8 years. KDP: 2016-17 are pre-merger -> keep 8.
- COKE: 10:1 split (2025) not adjusted in 2024 and 2016-18 -> 2024 EPS blanked, keep 7.
- MNST: per-share basis changes before 2022 -> keep 4. ELF: FY2019 missing, pre-IPO 2016 -> keep 7 (FY2020-26).
- BRBR: pre-2022 spin-off figures -> keep 4. BJ: negative equity before IPO -> keep 5. VITL: keep 6.
- Negative equity (PM, MO, CL, CLX, HLF, BRBR, COKE, KMB nearly): ROE and retained proxy are not meaningful; judge on
  margins, cash flow and return on capital in the deep dive.
"""
import csv, os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = {**runpy.run_path(os.path.join(HERE, "inputs_webull_a.py"))["A"],
     **runpy.run_path(os.path.join(HERE, "inputs_webull_b.py"))["B"],
     **runpy.run_path(os.path.join(HERE, "inputs_webull_c.py"))["C"]}
D["COKE"]["eps"][1] = None
KEEP = {"WMT": 8, "KDP": 8, "COKE": 7, "MNST": 4, "ELF": 7, "BRBR": 4, "BJ": 5, "VITL": 6}
TTM_PE_ONLY = set()
P = {r["ticker"]: r for r in csv.DictReader(open(os.path.join(HERE, "prices_2026-12-18.csv")))}


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def avg(x):
    x = [v for v in x if v is not None and v == v]
    return sum(x) / len(x) if x else float("nan")


rows = []
for t, d in D.items():
    n = KEEP.get(t, len(d["eps"]))
    e, b, nm, ocf = d["eps"][:n], d["bv"][:n], d["nm"][:n], d["ocf"][:n]

    def roe_s(k):
        r = []
        for i in range(min(k, len(e) - 1)):
            if e[i] is None or b[i + 1] is None or b[i + 1] <= 0:
                continue
            r.append(e[i] / b[i + 1])
        return r

    def retained(k):
        k = min(k, len(e) - 1)
        if k < 3 or b[k] is None or b[0] is None or e[k] is None:
            return float("nan")
        db, de = b[0] - b[k], e[0] - e[k]
        return de / db if db > 0 else float("nan")

    r5, r10 = roe_s(5), roe_s(len(e))
    nmv = [x for x in nm if x is not None]
    eps_ok = [x for x in e if x is not None]
    peak = max(eps_ok) if eps_ok else float("nan")
    # largest fall from a prior peak (newest first list -> walk oldest to newest)
    fall, run_peak = 0.0, None
    for x in reversed(eps_ok):
        if run_peak is not None and run_peak > 0:
            fall = min(fall, x / run_peak - 1)
        run_peak = x if run_peak is None else max(run_peak, x)
    ocfni = avg([o / x for o, x in zip(ocf[:5], e[:5]) if o is not None and x is not None and x > 0])
    p = P.get(t, {})
    px, mv, hi = f(p.get("price")), f(p.get("market_value")), f(p.get("fifty_two_wk_high"))
    pe_ttm = f(p.get("pe_ratio"))
    eps5 = avg(e[:5])
    pe_norm = px / eps5 if t not in TTM_PE_ONLY and eps5 == eps5 and eps5 > 0 else float("nan")
    cagr5 = (e[0] / e[5]) ** (1 / 5) - 1 if len(e) > 5 and e[5] and e[5] > 0 and e[0] > 0 else float("nan")
    rows.append([t, d["fy"], len(e), avg(r5), avg(r10), min(r10) if r10 else float("nan"), retained(5), retained(len(e) - 1),
                 avg(nm[:5]), avg(nm), min(nmv) if nmv else float("nan"), sum(1 for x in nmv if x < 0), fall,
                 d["dta"], ocfni, mv / 1e9, pe_ttm, pe_norm, px / hi - 1 if hi == hi and hi > 0 else float("nan"), cagr5, px])

w = csv.writer(sys.stdout)
w.writerow(["ticker", "last_fy", "years", "roe_start_5y", "roe_start_all", "worst_roe", "retained_proxy_5y",
            "retained_proxy_all", "net_margin_5y", "net_margin_all", "worst_net_margin", "loss_years", "worst_eps_fall",
            "debt_to_assets", "ocf_to_ni_5y", "mktcap_bn", "pe_ttm", "pe_on_5y_avg_eps", "vs_52w_high", "eps_cagr_5y", "price"])
for r in rows:
    w.writerow(r[:3] + [("" if (isinstance(x, float) and x != x) else round(x, 3)) for x in r[3:]])
