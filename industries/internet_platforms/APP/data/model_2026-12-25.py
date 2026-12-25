"""APP cases, Dec 25, 2026. USD millions, 334.2M shares (331.3M out on Oct 31, 2026 plus all options,
staff shares and the unvested $300B-$1T price awards). Price for 20% a year: 85% of owner earnings reach
holders each year, then the business is sold after five years. Debt is taken off in full on day one."""
SH, P = 334.2, 505.65
CASH, OPCASH, DEBT, STAKES = 3174, 500, 3550, 260   # stakes: Tripledot $298M and private funds $222M, at half
NET = CASH - OPCASH - DEBT + STAKES                 # -616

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
    "base": (5200, .15, .07, .03, 16),
    "weak": (4000, .02, .02, .02, 10),
    "good": (5350, .25, .10, .035, 21),
    "growth halved to 7.5%": (5200, .075, .05, .03, 13),
    "growth 10%": (5200, .10, .06, .03, 16),
    "growth 20%": (5200, .20, .08, .03, 16),
    "company's 30%, sold at 20x": (5350, .30, .10, .035, 20),
    "margin 78% -> 65%": (4330, .15, .07, .03, 16),
    "tax 24%": (4955, .15, .07, .03, 16),
    "sale at 13x": (5200, .15, .07, .03, 13),
    "sale at 20x": (5200, .15, .07, .03, 20)}
if __name__ == "__main__":
    for n, (oe, g1, g2, gt, m) in CASES.items():
        v, a = value(oe, g1, g2, gt), price_for(oe, g1, m)
        print(f"{n:28s} value {v:6.1f}  x0.6 {v*.6:6.1f}  20%/yr {a:6.1f}  lowest {min(v*.6,a):6.1f}  return at {P}: {ret(P,oe,g1,m):6.1%}")
    print("EV/OE", (P*SH - NET)/5200, "10y growth needed for 10%:")
    for h, m in ((.10, 16), (.20, 16), (.20, 20)):
        lo, hi = 0, 1
        for _ in range(60):
            mid = (lo+hi)/2
            lo, hi = (mid, hi) if price_for(5200, mid, m, h) < P else (lo, mid)
        print(f"growth needed for {h:.0%}/yr sold at {m}x: {lo:.1%}")
