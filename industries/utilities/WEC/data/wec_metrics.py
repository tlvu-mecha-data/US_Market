"""WEC Energy: ten-year metrics for research.md.

Inputs: the utilities SEC file (industries/utilities/data/yearly_2026-12-18.csv) plus common equity
(Webull, checked to the FY2025 10-K) and adjusted EPS from WEC's 8-K earnings releases, typed in below.
Run from the repo root:  python3 industries/utilities/WEC/data/wec_metrics.py
Writes industries/utilities/WEC/data/wec_metrics.csv
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
SRC = ROOT / "industries/utilities/data/yearly_2026-12-18.csv"
OUT = pathlib.Path(__file__).with_name("wec_metrics.csv")

# Common equity at year end, USD m (total shareholders' equity less $30.4m preferred; Webull, 10-K FY2025 = 13,613.6)
COMMON_EQ = {2015: 8654.8, 2016: 8929.8, 2017: 9461.4, 2018: 9788.9, 2019: 10113.4, 2020: 10469.7,
             2021: 10913.2, 2022: 11376.9, 2023: 11724.2, 2024: 12395.0, 2025: 13613.6}
# Adjusted diluted EPS from WEC's 8-K earnings releases (= GAAP where the company made no adjustment)
ADJ_EPS = {2016: 2.97, 2017: 3.14, 2018: 3.34, 2019: 3.58, 2020: 3.79, 2021: 4.11, 2022: 4.45,
           2023: 4.63, 2024: 4.88, 2025: 5.27}
TAX = 0.21

rows = {}
with SRC.open() as f:
    for r in csv.DictReader(f):
        if r.get("t") == "WEC":
            rows[int(r["fiscal_year"])] = {k: (float(x) / 1e6 if x not in ("", None) and k != "t" else x) for k, x in r.items()}


def v(y, k):
    x = rows.get(y, {}).get(k)
    return x if isinstance(x, float) else None


out = []
for y in range(2015, 2026):
    rev, oi, ni = v(y, "revenue"), v(y, "operating_income"), v(y, "net_income")
    sh = v(y, "diluted_shares")  # millions after /1e6
    eq0, eq1 = COMMON_EQ.get(y - 1), COMMON_EQ.get(y)
    adj_ni = ADJ_EPS[y] * sh if y in ADJ_EPS else None
    debt, cash = v(y, "total_debt"), v(y, "cash") or 0.0
    debt0 = v(y - 1, "total_debt")
    ebitda = oi + v(y, "dna")
    interest = v(y, "interest_expense")
    nopat_like = (adj_ni or ni) + interest * (1 - TAX)
    ic0 = (debt0 or 0) + (eq0 or 0)
    out.append({
        "year": y, "revenue": rev, "operating_margin": oi / rev, "net_margin": ni / rev,
        "eps_gaap": v(y, "eps_diluted") * 1e6, "eps_adjusted": ADJ_EPS.get(y), "dps": v(y, "dps") * 1e6,
        "diluted_shares_m": sh,
        "roe_gaap_start_eq": ni / eq0 if eq0 else None,
        "roe_adj_start_eq": adj_ni / eq0 if (eq0 and adj_ni) else None,
        "roic_start": nopat_like / ic0 if eq0 and debt0 else None,
        "bvps": eq1 / (v(y, "shares_outstanding")) if eq1 else None,
        "net_debt_ebitda": (debt - cash) / ebitda,
        "capex_dna": v(y, "capex") / v(y, "dna"),
        "ocf": v(y, "operating_cash_flow"), "capex": v(y, "capex"),
        "free_cash_flow_after_div": v(y, "operating_cash_flow") - v(y, "capex") - v(y, "dividends"),
        "interest_cover": oi / interest,
    })

with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    for r in out:
        w.writerow({k: (round(x, 4) if isinstance(x, float) else x) for k, x in r.items()})

for r in out:
    print(" ".join(f"{k}={round(x,3) if isinstance(x,float) else x}" for k, x in r.items()))

# Retained test per share, 2016 → 2025, adjusted EPS
gain = ADJ_EPS[2025] - ADJ_EPS[2016]
kept = sum(ADJ_EPS[y] - v(y, "dps") * 1e6 for y in range(2017, 2026))
print(f"\nper share retained test 2016-2025 (adjusted): gain {gain:.2f} / kept {kept:.2f} = {gain / kept:.1%}")
gain_g = v(2025, 'eps_diluted') * 1e6 - v(2016, 'eps_diluted') * 1e6
kept_g = sum(v(y, 'eps_diluted') * 1e6 - v(y, 'dps') * 1e6 for y in range(2017, 2026))
print(f"per share retained test 2016-2025 (GAAP): gain {gain_g:.2f} / kept {kept_g:.2f} = {gain_g / kept_g:.1%}")
# Return on new common equity (adjusted NI change / opening common equity change)
a16, a25 = ADJ_EPS[2016] * v(2016, "diluted_shares"), ADJ_EPS[2025] * v(2025, "diluted_shares")
print(f"return on new common equity 2016-2025 (adjusted): {(a25 - a16):.0f} / {(COMMON_EQ[2024] - COMMON_EQ[2015]):.0f} = {(a25 - a16) / (COMMON_EQ[2024] - COMMON_EQ[2015]):.1%}")
g = lambda a, b, n: (b / a) ** (1 / n) - 1
print(f"revenue CAGR 2016-2025 {g(v(2016,'revenue'), v(2025,'revenue'), 9):.1%}; adjusted EPS CAGR {g(2.97, 5.27, 9):.1%}; DPS CAGR {g(1.98, 3.57, 9):.1%}; "
      f"BVPS CAGR {g(out[1]['bvps'], out[-1]['bvps'], 9):.1%}; debt CAGR {g(v(2016,'total_debt'), v(2025,'total_debt'), 9):.1%}")
