"""CI&T (CINT) fair value cases, 2026-12-29. USD millions, per-share USD. Run: python3 cases_2026-12-29.py

Start: 12 months to Sep 2026, sales 560 restated to today's 5.68 reais per dollar (about half of sales are in reais) = 540.
Each year:
  cash to owners = operating profit (after share pay) x (1 - 32%)
                 + write-off of purchased client lists (non-cash, 8 a year for 5 years)
                 - own software and equipment above their yearly write-off (1.3 cents per dollar of sales for 5 years, then 0.5)
                 - unpaid bills and other working money (17 cents per extra dollar of sales; released when sales shrink)
Margins named in the cases are AFTER Brazil's payroll tax has gone back to its full 20% in 2028.
Claims: loans 120.3 + still owed for purchased companies 5.4 - cash above a 20 working balance 28.3 = 97.4.
No money is taken out for new purchases, and no growth from them is counted.
"""
SALES, M0, SHARES, CLAIMS, TAX = 540.0, 0.105, 128.8, 97.4, 0.32


def value(g1, g2, margin, r=0.11, gt=0.025, reach=3, wc=0.17, extra=0.013, lists=8.0):
    pv, s = 0.0, SALES
    for t in range(1, 11):
        s0, s = s, s * (1 + (g1 if t <= 5 else g2))
        m = M0 + (margin - M0) * min(1, t / reach)
        cash = s * m * (1 - TAX) + (lists - extra * s if t <= 5 else -0.005 * s) - wc * (s - s0)
        pv += cash / (1 + r) ** t
    n = s * (1 + gt)
    end = n * margin * (1 - TAX) - 0.005 * n - wc * (n - s)
    return max(0.0, (pv + end / (r - gt) / (1 + r) ** 10 - CLAIMS) / SHARES)


def yearly_return(price, **k):
    lo, hi = 0.03, 0.60
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(**{**k, "r": mid}) > price else (lo, mid)
    return lo


PRICE = 2.90
CASES = {  # name: (weight, inputs)
    "broken: clients do the work themselves with AI": (0.10, dict(g1=-.06, g2=-.03, margin=.03, gt=0.0)),
    "weak: no growth, prices fall with the hours": (0.25, dict(g1=.00, g2=.00, margin=.07, gt=0.01)),
    "as now: growth slows, margin stays near 10%": (0.30, dict(g1=.05, g2=.03, margin=.10)),
    "base: pricing by result holds the margin": (0.25, dict(g1=.08, g2=.05, margin=.12)),
    "good: AI work lifts growth and margin": (0.10, dict(g1=.12, g2=.06, margin=.14)),
}
if __name__ == "__main__":
    for rate in (0.11, 0.10):
        fair = 0.0
        print(f"--- discount rate {rate:.0%}")
        for name, (w, k) in CASES.items():
            v = value(r=rate, **k)
            fair += w * v
            print(f"{name:50s} {w:4.0%}  ${v:5.2f}  return at ${PRICE}: {yearly_return(PRICE, **k):.1%}")
        print(f"weighted fair value ${fair:.2f}; less 40% = ${fair * .6:.2f}; less 35% = ${fair * .65:.2f}")
    ms = [.03, .05, .07, .09, .10, .12, .14]
    print("growth 1-5 \\ margin", ms)
    for g in (-.05, 0, .03, .05, .08, .12):
        print(f"{g:.0%}", [round(value(g, min(g, .04), m), 2) for m in ms])
