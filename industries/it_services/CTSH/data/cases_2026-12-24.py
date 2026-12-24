"""CTSH cases, 2026-12-24. Owner earnings (OE) BEFORE deals, USD M; `pay` = share of OE left after buying companies."""
SH, CLAIMS, PRICE = 450, 1552 - (1552 - 440), 60.64

def value(oe, g, gt, pay, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + g
        pv += oe * pay / (1 + r) ** t
    return (pv + oe * (1 + gt) * pay / (r - gt) / (1 + r) ** 10 - CLAIMS) / SH

def ev20(oe, g, pay, x, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n

def irr(*a):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev20(*a, h=m) > SH * PRICE + CLAIMS else (lo, m)
    return lo

for name, oe, g, gt, pay, x in [
    ("Weak: AI price cuts, rupee gain handed back, no deals", 2200, -.02, .0, 1.0, 8),
    ("Base: 3% growth, half of it bought", 2600, .03, .025, 1850 / 2600, 11),
    ("Base without deals: 1.5% growth, cash paid out", 2600, .015, .02, 1.0, 11),
    ("Good: 5% growth, deals still ~$750M", 2750, .05, .03, 2000 / 2750, 14)]:
    v, b = value(oe, g, gt, pay), (ev20(oe, g, pay, x) - CLAIMS) / SH
    print(f"{name}: value ${v:.2f}, 20% price ${b:.2f}, return at ${PRICE} {irr(oe, g, pay, x):.1%}")
