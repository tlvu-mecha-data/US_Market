"""SPSC (SPS Commerce): the cases behind the fair value of the 2026-12-29 study.

Money in USD millions. Growth, margins and weights are our assumptions; the inputs are explained in research.md, sections 8 and 9.
Profit = operating profit after stock pay, before the yearly write-off of past purchases. Run: python3 cases_2026-12-29.py
"""
REV0 = 800.0      # sales at the pace of Q4 2026 guidance (199.3-201.3), without the unit sold on June 30, 2026
TAX = 0.26
CASH = 123.5      # 183.5 on Sep 30, 2026 less 60 kept in the business; no debt
SHARES = 35.9     # 35.585 out on Sep 30, 2026 plus 0.31 for staff shares
COST = 0.60       # money needed for each added dollar of sales: equipment and small purchases. 2015-26 really cost ~1.29
PRICE = 76.19     # Webull close 2026-12-29


def line(a, b, n=10):
    return lambda y: a + (b - a) * min(y - 1, n - 1) / (n - 1)


CASES = {  # growth, margin, growth after ten years, weight
    "weak": (line(0.02, 0.00), line(0.23, 0.18, 6), 0.015, 0.25),
    "slow": (line(0.05, 0.03), line(0.245, 0.265, 6), 0.03, 0.30),
    "base": (line(0.075, 0.035), line(0.25, 0.29, 6), 0.03, 0.30),
    "good": (line(0.09, 0.045), line(0.255, 0.33, 6), 0.03, 0.15),
}


def value(growth, margin, tg, r=0.10, cost=COST, dg=0.0, dm=0.0):
    rev, pv = REV0, 0.0
    for y in range(1, 11):
        new = rev * (1 + growth(y) + dg)
        pv += (new * (margin(y) + dm) * (1 - TAX) - cost * (new - rev)) / (1 + r) ** (y - 0.5)
        rev = new
    end = rev * (1 + tg) * (margin(10) + dm) * (1 - TAX) - cost * rev * tg
    pv += end / (r - tg) / (1 + r) ** 9.5
    return (pv + CASH) / SHARES


def weighted(**k):
    return sum(w * value(g, m, tg, **k) for g, m, tg, w in CASES.values())


if __name__ == "__main__":
    for name, (g, m, tg, w) in CASES.items():
        print(f"{name:5s} weight {w:.0%}  ${value(g, m, tg):6.2f}")
    f = weighted()
    print(f"weighted ${f:.2f}, buy at 30% off ${f * 0.7:.2f}")
    for r in (0.09, 0.11):
        print(f"at {r:.0%}: ${weighted(r=r):.2f}")
    print(f"growth cost 0.30: ${weighted(cost=0.30):.2f}; 1.29 (what 2015-26 cost): ${weighted(cost=1.29):.2f}")
    print(f"one margin point: ${weighted(dm=0.01) - f:.2f}; one growth point a year for ten years: ${weighted(dg=0.01) - f:.2f}")
    lo, hi = 0.05, 0.20
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if weighted(r=mid) > PRICE else (lo, mid)
    print(f"yearly return at ${PRICE}: {lo:.1%}")
