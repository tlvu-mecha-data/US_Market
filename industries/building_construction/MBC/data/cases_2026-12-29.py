"""MasterBrand (MBC) fair value cases, 2026-12-29. USD millions, per-share USD. Run: python3 cases_2026-12-29.py

Start: both companies together in 2026: sales 4,006 (39 weeks pro forma 3,033.3 + mid Q4 guidance 973), adjusted EBITDA about 250.
Adjusted EBITDA here is after share pay and rent, before plant-closing and merger costs (charged below).
Cash each year before interest = EBITDA - closing/merger cash - equipment (2.7% of sales) - extra stock (10% of extra sales)
                                 - tax at 25% on EBITDA less closing costs less 130 of deductible write-offs.
Claims: net debt 1,091 at Sep 27, 2026 + about 45 cash used in Q4 (company: free cash flow about zero for 2026; 43.6 made by September).
Leases (288) are not added: the rent is already a cost. Shares: 206.6 diluted (pro forma statement: 129.2 + 77.4).
Lender test: lenders' EBITDA = EBITDA + 32 share pay + savings not yet showing (cap 15%); net debt uses at most 125 of cash.
"""
SALES0, EBITDA0, NETDEBT0, SHARES = 4006.0, 250.0, 1136.0, 206.6
TAX, CAPEX, WC, WRITE = 0.25, 0.027, 0.10, 130.0
CLOSING = [70, 35] + [20] * 8                     # integration cash first, then the usual yearly plant closings
RATE = 0.0725                                     # 700 at 7.00%; about 540 at SOFR + 2.75%, falling later
LIMITS = {2027: 5.00, 2028: 3.25}                 # year-end tests: 5.00x Dec 2027; back to 3.25x from the December 2028 quarter


def flows(growth, margin):
    s, out = SALES0, []
    for i in range(10):
        s0 = s
        s *= 1 + growth[min(i, len(growth) - 1)]
        e = s * margin[min(i, len(margin) - 1)]
        tax = max(0.0, TAX * (e - CLOSING[i] - WRITE))
        out.append((s, e, e - CLOSING[i] - CAPEX * s - WC * (s - s0) - tax))
    return out


def value(growth, margin, r=0.10, gt=0.02):
    f = flows(growth, margin)
    pv = sum(c / (1 + r) ** (i + 1) for i, (_, _, c) in enumerate(f))
    s, e, _ = f[-1]
    n, en = s * (1 + gt), e * (1 + gt)
    end = en - 20 - CAPEX * n - WC * (n - s) - TAX * (en - 20 - WRITE)
    return (pv + end / (r - gt) / (1 + r) ** 10 - NETDEBT0) / SHARES


def yearly_return(price, **k):
    lo, hi = 0.03, 0.60
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(r=mid, **k) > price else (lo, mid)
    return lo


def debt_path(growth, margin, savings=(35, 25, 0, 0, 0)):
    nd, rows = NETDEBT0, []
    for i, (s, e, c) in enumerate(flows(growth, margin)[:5]):
        interest = nd * RATE + 3
        nd -= c - interest * (1 - TAX)
        lender = e + 32 + min(savings[i], 0.15 * (e + 32))
        rows.append((2027 + i, s, e, c - interest * (1 - TAX), nd, nd / e, nd / lender, lender / interest))
    return rows


CASES = {  # name: (weight, inputs)
    "long slump: weak to 2029, imports win, savings competed away": (0.30, dict(growth=[-.08, -.03, 0, .03, .03, .02], margin=[.045, .055, .07, .08, .08])),
    "base: slow recovery from 2028, part of the savings kept": (0.45, dict(growth=[-.04, .03, .05, .04, .03, .02], margin=[.06, .08, .095, .105, .105])),
    "good: housing back by 2028, savings kept": (0.25, dict(growth=[-.02, .06, .07, .05, .03, .025], margin=[.07, .095, .115, .125, .125])),
}
if __name__ == "__main__":
    fair = 0.0
    for name, (w, k) in CASES.items():
        v = value(**k)
        fair += w * max(v, 0)
        f = flows(**k)
        print(f"\n{name}: {w:.0%}  ${v:.2f}; return at $4.93 {yearly_return(4.93, **k):.1%}; 2031 EBITDA {f[4][1]:.0f}, cash before interest {f[4][2]:.0f}")
        for y, s, e, c, nd, a, b, cov in debt_path(**k):
            print(f"  {y} sales {s:5.0f} EBITDA {e:4.0f} cash after interest {c:5.0f} net debt {nd:5.0f} = {a:.1f}x own, {b:.1f}x lenders' (limit {LIMITS.get(y, 3.25):.2f}); interest cover {cov:.1f}x")
    print(f"\nweighted fair value ${fair:.2f}; less 40% ${fair * .6:.2f}; less 35% ${fair * .65:.2f}; less 30% ${fair * .7:.2f}")
    print("normal margin -> value, base sales path")
    for m in (.07, .08, .09, .10, .105, .11, .12, .13):
        k = dict(growth=[-.04, .03, .05, .04, .03, .02], margin=[.06, (.06 + m) / 2 + .003, m - .01, m, m])
        print(f"  {m:.1%} ${value(**k):.2f}")
