"""MBUU fair value cases, 2026-12-29. USD millions, per-share USD. Run: python3 cases_2026-12-29.py

Start: sales 1,050 (12 months to Jun 2026 as if Saxdor had been owned all year, company pro forma 1,051).
Margin = the company's adjusted EBITDA as a share of sales (12 months to Sep 2026: 7.9%; Jul-Dec 2026 guidance: about 5.7%).
Each year, cash to owners = EBITDA - share pay 6 - costs the company leaves out of adjusted EBITDA 3 (legal, deals; our guess)
      - equipment and moulds 3.2% of sales - 23% tax on (EBITDA - share pay - left-out costs - depreciation and amortization)
      - 12 cents of working capital per extra dollar of sales. No more companies bought.
Depreciation 3.4% of sales + write-off of purchased customer lists 10 a year.
Claims: bank debt 172.9 + Saxdor earnout 29.3 + insurers' money that may have to go back 6.0 + outside partners 4.0
        - cash above a 20 working balance 20.3 = 191.9.
Not taken off: the 38.7 owed to pre-listing owners (tax receivable agreement). It is 85% of tax savings still to come, and this
script charges full tax, so taking it off as well would count it twice.
"""
SALES, SHARES, CLAIMS, TAX = 1050.0, 19.94, 191.9, 0.23


def value(g, margin, start=0.079, reach=4, r=0.10, gt=0.025, detail=False):
    """g: list of yearly growth rates for years 1-10."""
    pv, s, rows = 0.0, SALES, []

    def cash(s, s0, m, t):
        e = s * m
        ebit = e - 9 - 0.034 * s - (10 if t <= 10 else 0)
        return e - 9 - 0.032 * s - TAX * ebit - 0.12 * (s - s0), ebit
    for t in range(1, 11):
        s0, s = s, s * (1 + g[t - 1])
        m = start + (margin - start) * min(1, t / reach)
        c, ebit = cash(s, s0, m, t)
        pv += c / (1 + r) ** t
        rows.append((round(s), round(s * m), round(ebit), round(c)))
    n = s * (1 + gt)
    c, ebit = cash(n, s, margin, 11)
    pv += c / (r - gt) / (1 + r) ** 10
    if detail:
        print("   year 5:", rows[4], " year 10:", rows[9], "(sales, EBITDA, operating profit, cash to owners)")
    return (pv - CLAIMS) / SHARES


def yearly_return(price, **k):
    lo, hi = 0.03, 0.40
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(r=mid, **k) > price else (lo, mid)
    return lo


flat = [.025] * 10
CASES = {  # name: (weight, inputs)
    "slump: sales fall 18% more, margin settles at 6.5%": (0.20, dict(g=[-.10, -.09, .03, .03, .03] + [.025] * 5, margin=.065)),
    "as now: 8% margin for good": (0.30, dict(g=flat, margin=.08)),
    "partly back: MasterCraft-like 11%": (0.35, dict(g=[.03, .05, .05, .05, .04] + [.025] * 5, margin=.11)),
    "company's own normal year: 15%, sales 1.45B": (0.15, dict(g=[.05, .08, .08, .07, .05] + [.025] * 5, margin=.15)),
}
PRICE = 19.66
if __name__ == "__main__":
    fair = 0.0
    for name, (w, k) in CASES.items():
        v = value(**k)
        fair += w * v
        print(f"{name:52s} {w:4.0%}  ${v:6.2f}  return at ${PRICE}: {yearly_return(PRICE, **k):.1%}")
        value(**k, detail=True)
    print(f"weighted fair value ${fair:.2f}; less 40% = ${fair * .6:.2f}; less 30% = ${fair * .7:.2f}")
    print("lasting margin -> value, sales growing 2.5% a year")
    for m in (.05, .06, .07, .08, .09, .10, .11, .12, .13, .15, .175):
        print(f"{m:.1%}  ${value(flat, m):.1f}")
    print("each point of margin:", round(value(flat, .10) - value(flat, .09), 1))
