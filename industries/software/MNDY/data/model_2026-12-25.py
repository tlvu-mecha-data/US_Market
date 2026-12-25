#!/usr/bin/env python3
"""monday.com (MNDY) cases, 2026-12-25. USD millions unless noted. Forecast lines are [Guess]; inputs are in research.md.

Owner profit here = operating profit after stock pay, with sales commissions counted when paid, after tax,
without interest on cash. Growth in customers' prepaid money is not counted as profit.
"""
SHARES = 43.75                      # diluted average, Q3 2026
PRICE = 67.58
CASH = 869.6 + 229.8                # Sep 30, 2026
PREPAID = 448.8 + 2.2               # customers' money paid ahead
REV26 = 1474.0                      # middle of the 2026 guide
FREE = CASH - PREPAID - 0.02 * REV26
TAX = 0.18

def ramp(a, b, n=10):
    return [a + (b - a) * i / (n - 1) for i in range(n)]

CASES = {
    # growth per year 2027..2036, margin 2027 -> 2036, exit multiple in year 5, multiple in year 10
    "Weak":   ([.08, .06, .05, .04, .03, .03, .03, .03, .03, .03], ramp(.05, .10), 10, 9),
    "Middle": ([.10, .09, .08, .07, .06, .05, .05, .04, .04, .04], ramp(.08, .16), 16, 14),
    "Strong": ([.14, .13, .12, .11, .10, .09, .08, .07, .06, .06], ramp(.10, .20), 20, 17),
}

def run(growth, margin, m5, m10, free=FREE):
    rev, oe = REV26, []
    for gr, mg in zip(growth, margin):
        rev *= 1 + gr
        oe.append(rev * mg * (1 - TAX))
    worth = sum(x / 1.10 ** (i + 1) for i, x in enumerate(oe)) + oe[-1] * m10 / 1.10 ** 10 + free
    def price_for(r):               # profits paid out as earned, sold after five years
        return (sum(x / (1 + r) ** (i + 1) for i, x in enumerate(oe[:5])) + oe[4] * m5 / (1 + r) ** 5 + free) / SHARES
    lo, hi = -0.5, 1.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if price_for(mid) > PRICE else (lo, mid)
    return worth / SHARES, price_for(0.20), lo, oe, rev

if __name__ == "__main__":
    print(f"Free cash {FREE:,.1f} = ${FREE / SHARES:.2f} a share; business at today's price {PRICE * SHARES - FREE:,.0f}")
    for name, c in CASES.items():
        w, p20, r, oe, rev = run(*c)
        print(f"{name:7} worth ${w:6.2f}  60% of worth ${0.6 * w:6.2f}  20%-a-year price ${p20:6.2f}  "
              f"return at ${PRICE} {r:6.1%}  profit 2027 {oe[0]:.0f}, 2031 {oe[4]:.0f}, 2036 {oe[-1]:.0f}; revenue 2036 {rev:,.0f}")
    print("All cash counted (1,099.4 less 2% of revenue), Middle:",
          ["%.2f" % x for x in run(*CASES["Middle"], free=CASH - 0.02 * REV26)[:3]])
