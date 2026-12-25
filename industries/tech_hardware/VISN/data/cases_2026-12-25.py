"""VISN (Aurora Networks) cases, 2026-12-25. USD M. Shares 208M = ~202M outstanding + ~6M unvested.
Spare cash = year-end guide 287.5 + 2027 tax refund 100 less 10% - dividends owed on staff shares 80 after tax
- CEO severance and closing/restructuring 25 - cash the business needs 75 = ~200."""
SH, PRICE = 208, 4.59
SPARE = 287.5 + 90 - 80 - 25 - 75

def path(oe, g1, g2):
    out = []
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        out.append(oe)
    return out

def value(oe, g1, g2, gt, spare, r=.10):
    p = path(oe, g1, g2)
    pv = sum(x / (1 + r) ** (i + 1) for i, x in enumerate(p))
    return (pv + p[-1] * (1 + gt) / (r - gt) / (1 + r) ** 10 + spare) / SH

def ev(oe, g1, x, h=.20, n=5):
    p = path(oe, g1, 0)[:n]
    return sum(c / (1 + h) ** (i + 1) for i, c in enumerate(p)) + p[-1] * x / (1 + h) ** n

def irr(oe, g1, x, spare):
    lo, hi = -.5, 2
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev(oe, g1, x, m) > SH * PRICE - spare else (lo, m)
    return lo

if __name__ == "__main__":
    print("spare cash", SPARE, "EV", SH * PRICE - SPARE)
    for name, oe, g1, g2, gt, x, sp in [
        ("Weak: a year like 2024 comes back after Charter finishes", 60, -.05, -.05, -.02, 4, SPARE - 40),
        ("Base: 2026 level, flat, then shrinks slowly", 100, 0, -.03, 0, 6, SPARE),
        ("Good: memory cost and head-office cost go, new regions pay", 150, .02, .02, .02, 9, SPARE + 30)]:
        v, b = value(oe, g1, g2, gt, sp), (ev(oe, g1, x) + sp) / SH
        print(f"{name}: value ${v:.2f}, less 40% ${v*.6:.2f}, 20% price ${b:.2f}, return at ${PRICE} {irr(oe, g1, x, sp):.1%}")
