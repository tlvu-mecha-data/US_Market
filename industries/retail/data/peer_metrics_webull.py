"""Peer metrics for industries/retail (run from repo root):
    python3 industries/retail/data/peer_metrics_webull.py > industries/retail/data/peer_metrics_2026-12-18.csv
SEC EDGAR (data.sec.gov) was blocked from the Duet session on 2026-12-18, so inputs come from the Webull connector:
get_financial_indicators, ANNUAL, 10 periods (inputs_webull_a.py, inputs_webull_b.py, pulled 2026-12-18) and
get_stock_snapshot prices (prices_2026-12-18.csv, intraday 2026-12-18). Treat as [Reference] until each deep dive checks the 10-K.

Many great retailers buy back so much stock that book equity is negative (HD, LOW, ORLY, AZO, BBWI, WINA), so ROE is
meaningless for them. The table therefore also shows ROA (Webull) as the steady comparison, plus:
ROE (start equity) = diluted EPS_t / book value per share_(t-1), only where start book value > 0.
Retained proxy = (EPS_last - EPS_first) / (BVPS_last - BVPS_first): EPS gained per $1 of book added per share. NOT the repo
standard test (needs dividends and buybacks); n/m where book value fell or is negative. Deep dives run the standard test.
Fiscal years are labelled by Webull (retailers' year ending late Jan/early Feb 2026 = FY2026).

Data fixes: per-share values before unadjusted splits are divided: ORLY FY2016-2018 /15, TSCO FY2016-2017 /5,
WSM FY2017-2018 /2. AAP per-share values are zero in Webull (only margins used).
"""
import csv, os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = {**runpy.run_path(os.path.join(HERE, "inputs_webull_a.py"))["A"],
     **runpy.run_path(os.path.join(HERE, "inputs_webull_b.py"))["B"]}
DIV = {"ORLY": {2016: 15, 2017: 15, 2018: 15}, "TSCO": {2016: 5, 2017: 5}, "WSM": {2017: 2, 2018: 2}}
P = {r["ticker"]: r for r in csv.DictReader(open(os.path.join(HERE, "prices_2026-12-18.csv")))}
nan = float("nan")


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return nan


def avg(x):
    x = [v for v in x if v is not None and v == v]
    return sum(x) / len(x) if x else nan


rows = []
for t, d in D.items():
    yrs = d["years"]
    dv = DIV.get(t, {})
    fix = lambda L: [None if v is None else v / dv.get(y, 1) for v, y in zip(L, yrs)]
    e, b, nm, ocf, roa = fix(d["eps"]), fix(d["bv"]), d["nm"], fix(d["ocf"]), d["roa"]
    roe = [e[i] / b[i + 1] for i in range(len(e) - 1)
           if e[i] is not None and b[i + 1] is not None and b[i + 1] > 0]
    roe5 = [e[i] / b[i + 1] for i in range(min(5, len(e) - 1))
            if e[i] is not None and b[i + 1] is not None and b[i + 1] > 0]

    def retained(k):
        k = min(k, len(e) - 1)
        if k < 3 or None in (b[k], b[0], e[k], e[0]) or b[k] <= 0:
            return nan
        db, de = b[0] - b[k], e[0] - e[k]
        return de / db if db > 0 else nan

    nmv = [x for x in nm if x is not None]
    roav = [x for x in roa if x is not None]
    ocfni = avg([o / x for o, x in zip(ocf[:5], e[:5]) if o is not None and x is not None and x > 0])
    p = P.get(t, {})
    px, mv, hi = f(p.get("price")), f(p.get("market_value")), f(p.get("fifty_two_wk_high"))
    eps5 = avg(e[:5])
    pe_norm = px / eps5 if eps5 == eps5 and eps5 > 0 else nan
    cagr = lambda n: ((e[0] / e[n]) ** (1 / n) - 1) if len(e) > n and e[n] and e[0] and e[n] > 0 and e[0] > 0 else nan
    rows.append([t, d["fy"], len(yrs), avg(roav[:5]), avg(roav), min(roav) if roav else nan,
                 avg(roe5) if len(roe5) >= 3 else nan, len(roe5), retained(5), retained(len(e) - 1),
                 avg(nm[:5]), avg(nm), min(nmv) if nmv else nan, sum(1 for x in nmv if x < 0),
                 d["dta"], ocfni, mv / 1e9, f(p.get("pe_ratio")), pe_norm,
                 px / hi - 1 if hi == hi and hi > 0 else nan, cagr(5), cagr(len(e) - 1), px])

w = csv.writer(sys.stdout)
w.writerow(["ticker", "last_fy", "years", "roa_5y", "roa_all", "worst_roa", "roe_start_5y", "roe_years_used",
            "retained_proxy_5y", "retained_proxy_all", "net_margin_5y", "net_margin_all", "worst_net_margin",
            "loss_years", "debt_to_assets", "ocf_to_ni_5y", "mktcap_bn", "pe_ttm", "pe_on_5y_avg_eps",
            "vs_52w_high", "eps_cagr_5y", "eps_cagr_all", "price"])
for r in rows:
    w.writerow(r[:3] + [("" if (isinstance(x, float) and x != x) else round(x, 3)) for x in r[3:]])
