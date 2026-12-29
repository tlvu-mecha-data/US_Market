#!/usr/bin/env python3
"""LGCY fair value cases, 2026-12-29. USD millions, shares in millions. Reasons: ../research.md section 8.

Each case: after-tax operating profit in a normal year (rent and stock pay already taken off, no interest income),
less the money growth needs (growth / return on added capital), less the profit lost when low-wage programs lose
federal loans (first possible July 2028, so fiscal 2029; full effect in fiscal 2030). Discount rate 10%.
"""
RATE = 0.10
SHARES = 14.0          # 12.85 outstanding on Nov 11, 2026 plus options (2.31 at $4.73, treasury method)
CASH_FREE = 13.0       # 21.65 less ~5.2 tuition received early, 0.7 settlement, ~2.7 Houston and working cash
DEBT = 0.2

CASES = {
    # name: (weight, start profit, growth yrs 1-5, growth 6-10, final growth, return on added capital 1-5, 6-10, final, profit lost, free cash)
    "weak": (0.25, 4.2, 0.02, 0.02, 0.020, 0.10, 0.10, 0.10, 1.3, 11.0),
    "base": (0.50, 7.0, 0.07, 0.04, 0.025, 0.17, 0.14, 0.12, 0.7, CASH_FREE),
    "good": (0.25, 8.6, 0.12, 0.06, 0.030, 0.25, 0.20, 0.15, 0.4, CASH_FREE),
}


def value(profit, g1, g2, gt, r1, r2, rt, lost, cash, rate=RATE):
    pv, p = 0.0, profit
    for t in range(1, 11):
        g, r = (g1, r1) if t <= 5 else (g2, r2)
        p *= 1 + g
        if t in (3, 4):                      # fiscal 2029 and 2030
            p -= lost / 2
        pv += p * (1 - g / r) / (1 + rate) ** t
    end = p * (1 + gt) * (1 - gt / rt) / (rate - gt)
    ev = pv + end / (1 + rate) ** 10
    return ev, (ev + cash - DEBT) / SHARES


def irr(price):
    lo, hi = 0.04, 0.40
    for _ in range(100):
        mid = (lo + hi) / 2
        v = sum(c[0] * value(*c[1:], rate=mid)[1] for c in CASES.values())
        lo, hi = (mid, hi) if v > price else (lo, mid)
    return lo


if __name__ == "__main__":
    total = 0
    for name, c in CASES.items():
        ev, ps = value(*c[1:])
        total += c[0] * ps
        print(f"{name}: firm ${ev:.1f}M, ${ps:.2f} a share")
    print(f"weighted fair value ${total:.2f}; less 40% ${total*0.6:.2f}")
    print(f"return at $9.34: {irr(9.34):.1%}")
    b = CASES["base"]
    for r in (0.09, 0.11, 0.12):
        print(f"base at {r:.0%}: ${value(*b[1:], rate=r)[1]:.2f}; weighted ${sum(c[0]*value(*c[1:], rate=r)[1] for c in CASES.values()):.2f}")
    print("base, growth free (old mistake):", round(value(b[1], b[2], b[3], b[4], 1e9, 1e9, 1e9, 0, 14)[1], 2))
