"""NICE cases, 2026-12-24. Owner earnings (OE) BEFORE buying companies, USD M; `deals` = first-year spending on companies.
Run: python3 cases_2026-12-24.py. `extra` = after-tax cash from selling Actimize (counted at once)."""
SH, NET_CASH, PRICE = 58.6, 351 - 64, 89.83


def ev(oe, g, pay, x, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def worth(oe, g, g2, gt, pay, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe * pay / (1 + r) ** t
    return pv + oe * (1 + gt) * pay / (r - gt) / (1 + r) ** 10


def irr(oe, g, pay, x, cash):
    lo, hi = -.5, 1.
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev(oe, g, pay, x, m) + cash > SH * PRICE else (lo, m)
    return lo


CASES = [
    # name, OE before deals, growth years 1-5, 6-10, final, deals, exit multiple, extra cash
    ("Weak: AI agents shrink paid seats, share lost, no deals", 380, -.03, -.01, .0, 0, 7, 0),
    ("Base: 6% growth, half of it bought ($200M a year)", 460, .06, .04, .03, 200, 11, 0),
    ("Base without deals: 3% own growth, cash paid out", 460, .03, .03, .025, 0, 11, 0),
    ("Actimize sold for $2B ($1.65B after tax), rest grows 4%", 340, .04, .03, .025, 100, 10, 1650),
    ("Good: cloud speeds up again, 8% growth", 520, .08, .05, .03, 200, 14, 0),
]
if __name__ == "__main__":
    for n, oe, g, g2, gt, d, x, extra in CASES:
        pay, c = 1 - d / oe, NET_CASH + extra
        print(f"{n}: worth ${(worth(oe, g, g2, gt, pay) + c) / SH:.2f}; 20% price ${(ev(oe, g, pay, x) + c) / SH:.2f}; "
              f"return at ${PRICE} {irr(oe, g, pay, x, c):.1%}")
