#!/usr/bin/env python3
"""VTEX cases, 2026-12-25. USD millions unless noted. Forecast lines are [Guess]; inputs are in research.md.

Owner profit here = operating profit after stock pay, after tax, less a yearly sum for buying small companies,
without interest on cash. Revenue starts at what 2026 would be with the real at 5.65 per dollar (Dec 23, 2026).
"""
PRICE = 3.14
SHARES = 162.9 - 1.1 + 6.7          # Sep 30, 2026, less October buyback, plus stock grants not yet handed over
CASH = 185.1 - 4.7                  # Sep 30, 2026, less October buyback (1.11M shares, about $4.2 each)
PREPAID = 54.5                      # customers' money paid ahead
RENT, SMALL = 10.2, 3.6             # leases; money still owed for companies bought + claims booked
STAKES = 9.6 * 0.5                  # shares in private companies, counted at half
FREE = CASH - PREPAID - RENT - SMALL + STAKES
REV26 = 243.0                       # 2026 at about $254M reported, less about 4.5%: the real is ~8% weaker than its Q4 2025-Q3 2026 average (5.21)
TAX = 0.25                          # mix of Brazil 34% and lower elsewhere; about zero is paid today
DEALS = 3.0                         # $9.6M spent on two companies in 2024-25, about $3M a year

def ramp(a, b, n=10):
    return [a + (b - a) * i / (n - 1) for i in range(n)]

CASES = {
    # growth in dollars 2027..2036, margin 2027 -> 2036, multiple in year 5, multiple in year 10
    "Weak":   ([-.05, -.03, -.01, 0, 0, 0, 0, 0, 0, 0], ramp(.11, .09), 7, 7),
    "Middle": ([.01, .03, .04, .04, .04, .04, .04, .03, .03, .03], ramp(.13, .17), 12, 12),
    "Strong": ([.06, .08, .09, .09, .08, .07, .07, .06, .06, .05], ramp(.145, .22), 15, 14),
}

def run(growth, margin, m5, m10, free=FREE):
    rev, oe = REV26, []
    for gr, mg in zip(growth, margin):
        rev *= 1 + gr
        oe.append(rev * mg * (1 - TAX) - DEALS)
    worth = sum(x / 1.10 ** (i + 1) for i, x in enumerate(oe)) + oe[-1] * m10 / 1.10 ** 10 + free
    def price_for(r):               # profits paid out as earned, sold after five years
        return (sum(x / (1 + r) ** (i + 1) for i, x in enumerate(oe[:5])) + oe[4] * m5 / (1 + r) ** 5 + free) / SHARES
    lo, hi = -0.5, 1.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if price_for(mid) > PRICE else (lo, mid)
    return worth / SHARES, price_for(0.20), lo, oe, rev

if __name__ == "__main__":
    print(f"Shares {SHARES:.1f}M; free cash {FREE:,.1f} = ${FREE / SHARES:.2f} a share; business at today's price {PRICE * SHARES - FREE:,.0f}")
    for name, c in CASES.items():
        w, p20, r, oe, rev = run(*c)
        print(f"{name:7} worth ${w:5.2f}  60% of worth ${0.6 * w:5.2f}  20%-a-year price ${p20:5.2f}  "
              f"return at ${PRICE} {r:6.1%}  profit 2027 {oe[0]:.1f}, 2031 {oe[4]:.1f}, 2036 {oe[-1]:.1f}; revenue 2036 {rev:,.0f}")
    print("All cash counted, Middle:", ["%.2f" % x for x in run(*CASES["Middle"], free=CASH)[:3]])
    oe = run(*CASES["Middle"])[3]
    g1, g2 = (oe[4] / oe[0]) ** .25 - 1, (oe[9] / oe[4]) ** .2 - 1
    print(f"For valuation.yaml: start {oe[0] / (1 + g1):.1f}, growth {g1:.4f} then {g2:.4f}, terminal {(12 * .10 - 1) / 13:.4f}")
    buy = 0.6 * run(*CASES["Middle"])[0]
    for name, c in CASES.items():
        PRICE = buy
        print(f"  at ${buy:.2f}: {name} {run(*c)[2]:.1%}")
