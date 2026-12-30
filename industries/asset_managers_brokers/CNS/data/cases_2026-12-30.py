#!/usr/bin/env python3
"""CNS (Cohen & Steers) fair value cases, 2026-12-30. USD millions unless noted. Run: python3 cases_2026-12-30.py

Owner earnings are after tax and stock pay, before interest on its own cash (that cash is added separately, at a discount).
Growth is not free: `keep` is the share of owner earnings held back each year to seed funds and co-invest."""
SHARES = 52.1   # diluted, Q3 2026
PRICE = 63.47   # Webull close, 2026-12-29
TAX = 0.255


def owner_earnings(client_money_bn, fee_bp, other_rev, margin, launch, vesting):
    """Client money x fee + other revenue = sales; x company-adjusted margin; less costs the company leaves out."""
    sales = client_money_bn * fee_bp / 10 + other_rev
    op = sales * margin - launch - vesting
    return sales, op, op * (1 - TAX)


def value(oe, g, years=(5, 5), term=0.03, r=0.10, keep=0.07, assets=275.0):
    pv, x = 0.0, oe
    t = 0
    for n, gr in zip(years, g):
        for _ in range(n):
            t += 1
            x *= 1 + gr
            pv += x * (1 - keep) / (1 + r) ** t
    pv += x * (1 + term) * (1 - keep) / (r - term) / (1 + r) ** t
    return (pv + assets) / SHARES


CASES = [
    # name, client money $B, fee bp, other revenue, margin, launch, vesting, growth (1-5, 6-10), keep, spare assets, weight
    ("Weak: long property slump, clients leave", 80, 57.0, 28, 0.32, 10, 3, (0.015, 0.025), 0.05, 220, 0.25),
    ("Base: today's pace, fair markets",          98, 57.9, 34, 0.365, 12, 3, (0.045, 0.040), 0.07, 275, 0.50),
    ("Good: clients keep adding, margin recovers", 100, 58.0, 35, 0.385, 12, 3, (0.070, 0.050), 0.09, 330, 0.25),
]

if __name__ == "__main__":
    total = 0.0
    for name, cm, fee, oth, m, la, ve, g, keep, assets, w in CASES:
        s, op, oe = owner_earnings(cm, fee, oth, m, la, ve)
        v = value(oe, g, keep=keep, assets=assets)
        total += w * v
        print(f"{name:46s} sales {s:5.0f} op {op:5.0f} OE {oe:5.0f} (${oe/SHARES:.2f}/sh) value ${v:5.2f} weight {w:.0%}")
    print(f"Weighted fair value ${total:.2f}; less 30% = ${total*0.7:.2f}; price is {PRICE/total-1:+.0%} against fair value")
    for r in (0.08, 0.09, 0.10, 0.11):
        t = sum(c[-1] * value(owner_earnings(*c[1:7])[2], c[7], r=r, keep=c[8], assets=c[9]) for c in CASES)
        print(f"  discount rate {r:.0%}: ${t:.2f}")
    lo, hi = 0.04, 0.15
    for _ in range(60):
        mid = (lo + hi) / 2
        t = sum(c[-1] * value(owner_earnings(*c[1:7])[2], c[7], r=mid, keep=c[8], assets=c[9]) for c in CASES)
        lo, hi = (mid, hi) if t > PRICE else (lo, mid)
    print(f"  return at ${PRICE}: {mid:.1%} a year")
    oe = owner_earnings(*CASES[1][1:7])[2]
    b = value(oe, (0.045, 0.04))
    print(f"Base sensitivities: margin -1 pt {value(owner_earnings(98,57.9,34,.355,12,3)[2],(.045,.04))-b:+.2f};"
          f" growth +1 pt (10 years) {value(oe,(.055,.05))-b:+.2f}; growth free {value(oe,(.045,.04),keep=0)-b:+.2f};"
          f" spare assets at full $550M {value(oe,(.045,.04),assets=550)-b:+.2f}; at zero {value(oe,(.045,.04),assets=0)-b:+.2f}")
    print(f"EV/owner earnings at price: {(PRICE*SHARES-275)/oe:.1f}x")
    g = 0.0
    while value(oe, (g, 0.04)) < PRICE and g < 0.3:
        g += 0.001
    print(f"Base case needs {g:.1%} a year for five years to be worth the price")
