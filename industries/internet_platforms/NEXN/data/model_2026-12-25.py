"""NEXN cases, Dec 25, 2026. USD millions, 59.0M shares (56.5M out on Nov 27, 2026 plus staff shares and options).
Price for 20% a year: 85% of owner earnings reach holders each year (the rest goes to small purchases, as it always
has), then the business is sold after five years. Leases are not taken off as debt, because lease payments are already
inside owner earnings. The V stake is counted at half of cost."""
SH, P = 59.0, 10.66
CASH, OWED, V = 152.9, 55.0, 30.0   # OWED: unpaid bills above money due from customers (publishers' and suppliers' money)
NET = CASH - OWED - 20 + V          # 20 more to run the business -> ~108

def value(oe, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 + NET) / SH

def price_for(oe, g, mult, h=0.20, payout=0.85):
    pv = 0
    for t in range(1, 6):
        oe *= 1 + g
        pv += oe * payout / (1 + h) ** t
    return (pv + oe * mult / (1 + h) ** 5 + NET) / SH

def ret(price, oe, g, mult):
    lo, hi = -0.6, 2.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if price_for(oe, g, mult, mid) > price else (lo, mid)
    return lo

CASES = {  # owner earnings, growth 1-5, 6-10, after, sale multiple
    "base": (40, .04, .02, .02, 9),
    "weak": (25, -.05, -.02, 0, 6),
    "good": (52, .12, .05, .025, 13),
    "no growth": (40, 0, 0, 0, 8),
    "growth 8%": (40, .08, .04, .02, 11),
    "owner earnings 47 (add back all bought-tech cost)": (47, .04, .02, .02, 9),
    "owner earnings 30 (a big buyer leaves)": (30, .04, .02, .02, 9),
    "sold at 7x": (40, .04, .02, .02, 7),
    "sold at 12x": (40, .04, .02, .02, 12),
    "company's plan, 34% margin and growth 10%": (50, .10, .05, .02, 12)}
if __name__ == "__main__":
    print("net", NET, "EV/OE", (P*SH-NET)/40, "mult base mcap", P*SH)
    for n, (oe, g1, g2, gt, m) in CASES.items():
        v, a = value(oe, g1, g2, gt), price_for(oe, g1, m)
        print(f"{n:50s} value {v:6.2f}  x0.6 {v*.6:6.2f}  20%/yr {a:6.2f}  return at {P}: {ret(P,oe,g1,m):6.1%}  at 6.8: {ret(6.8,oe,g1,m):6.1%}")
