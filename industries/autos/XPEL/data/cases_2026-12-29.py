"""XPEL fair value cases, 2026-12-29. USD millions, per-share USD. Run: python3 cases_2026-12-29.py

Start: 12 months to Sep 2026, sales 520.5, operating margin 14.0% (after share pay). Each year:
  cash to owners = operating profit x (1 - 21%) + write-off of purchased customer lists (non-cash, 8.5 a year for 8 years)
                 - extra stock and customer credit (24 cents per extra dollar of sales) - 5 cents of extra equipment
                 - small company purchases (10 a year, growing with sales) - 15 left to spend on the plants in year 1
Claims: loan 44.4 + owed for purchases 28.2 + outside partners 12.8 - cash above a 20 working balance 25.7 = 59.7.
Not counted: about 205,000 sq ft of the San Antonio buildings is let to others (perhaps $1 a share).
"""
SALES, M0, SHARES, CLAIMS, TAX = 520.5, 0.14, 27.64, 59.7, 0.21


def value(g1, g2, margin, deals=10.0, r=0.10, gt=0.03, reach=3, wc=0.24, equip=0.05, plant=15.0, lists=8.5):
    pv, s = 0.0, SALES
    for t in range(1, 11):
        s0, s = s, s * (1 + (g1 if t <= 5 else g2))
        m = M0 + (margin - M0) * min(1, t / reach)
        cash = s * m * (1 - TAX) + (lists if t <= 8 else 0) - (wc + equip) * (s - s0) - deals * s / SALES
        cash -= plant if t == 1 else 0
        pv += cash / (1 + r) ** t
    n = s * (1 + gt)
    end = n * margin * (1 - TAX) - (wc + equip) * (n - s) - deals * n / SALES * 0.5
    return (pv + end / (r - gt) / (1 + r) ** 10 - CLAIMS) / SHARES


def yearly_return(price, **k):
    lo, hi = 0.04, 0.30
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(r=mid, **k) > price else (lo, mid)
    return lo


CASES = {  # name: (weight, inputs)
    "weak: rivals and dealers bite, plant adds nothing": (0.25, dict(g1=.04, g2=.03, margin=.12, deals=6.0)),
    "as now: margin stays 14%": (0.25, dict(g1=.06, g2=.04, margin=.14)),
    "base: a third of the margin plan arrives": (0.35, dict(g1=.07, g2=.05, margin=.17)),
    "good: the plan works in full": (0.15, dict(g1=.09, g2=.06, margin=.24)),
}
if __name__ == "__main__":
    fair = 0.0
    for name, (w, k) in CASES.items():
        v = value(**k)
        fair += w * v
        print(f"{name:52s} {w:4.0%}  ${v:6.2f}  return at $34.82: {yearly_return(34.82, **k):.1%}")
    print(f"weighted fair value ${fair:.2f}; less 30% = ${fair * .7:.2f}")
    print("growth 1-5 \\ margin", [.12, .14, .16, .18, .20, .24])
    for g in (.04, .06, .08, .10):
        print(f"{g:.0%}", [round(value(g, min(g, .05), m), 1) for m in (.12, .14, .16, .18, .20, .24)])
