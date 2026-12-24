"""RDDT cases, Dec 24, 2026. USD millions, 206.3M shares. Price for 20% a year two ways:
all spare cash counted on day one, or only $660M soon and the rest held at 3.2% for five years."""
SH, P, CASH, TAX, FAST = 206.3, 115.27, 2833, 350, 660

def value(oe, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 + CASH + TAX) / SH

def price_for(oe, g, mult, h=0.20, slow=True, payout=0.85):
    pv = 0
    for t in range(1, 6):
        oe *= 1 + g
        pv += oe * payout / (1 + h) ** t
    pv += oe * mult / (1 + h) ** 5
    extra = FAST + (CASH - FAST) * 1.032 ** 5 / (1 + h) ** 5 + TAX * 0.85 if slow else CASH + TAX
    return (pv + extra) / SH

def ret(price, oe, g, mult):
    lo, hi = -0.6, 2.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if price_for(oe, g, mult, mid) > price else (lo, mid)
    return lo

CASES = {  # owner earnings, growth 1-5, 6-10, after, sale multiple
    "base": (740, .16, .08, .035, 17), "growth halved": (740, .08, .05, .03, 13),
    "weak": (640, .05, .03, .02, 11), "good": (800, .24, .10, .04, 22),
    "data deals end": (690, .16, .08, .035, 17), "data deals kept in full": (790, .16, .08, .035, 17),
    "growth 20%": (740, .20, .10, .035, 17), "growth 12%": (740, .12, .06, .035, 17),
    "sale at 20x": (740, .16, .08, .035, 20), "sale at 14x": (740, .16, .08, .035, 14)}
for n, (oe, g1, g2, gt, m) in CASES.items():
    v = value(oe, g1, g2, gt)
    a, b = price_for(oe, g1, m, slow=False), price_for(oe, g1, m)
    print(f"{n:24s} value {v:6.1f}  x0.6 {v*.6:6.1f}  20%/yr {a:6.1f} / {b:6.1f}  lowest {min(v*.6,a,b):6.1f}"
          f"  return at {P}: {ret(P,oe,g1,m):6.1%}  bought at 74.90: {ret(74.90,oe,g1,m):6.1%}")
