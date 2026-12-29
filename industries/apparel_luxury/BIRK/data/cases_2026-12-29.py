#!/usr/bin/env python3
"""BIRK fair value, 2026-12-29. EUR millions; turned into dollars at the end.
Cash to all lenders and owners each year = after-tax operating profit - money tied up by growth.
Leases are treated as rent. Run: python3 cases_2026-12-29.py"""
SALES0 = 2420      # FY2026 sales 2,350 restated at about $1.07-1.09 per euro (+3%, the company's own currency guide for FY2027)
RENT = 0.029       # FY2027 lease payments 70.5 / sales
DEP = 0.024        # wear and tear on own plants, shops, software (D&A 134 less leased assets and the purchased customer list)
TAX = 0.31         # company guide 30-32%
GROW = 0.50        # stock, unpaid bills and plants needed per euro of extra sales (FY2026: 0.36 + 0.18)
DISC = 0.10
LOANS, CASH, CASH_NEEDED = 1619, 312, 100
TRA, TRA_OFFSET = 365, 200   # owed to L Catterton's vehicle; part comes back as tax not yet saved [Inference]
SHARES, FX = 165.4, 1.0677

def value(g1, g2, margin, term, disc=DISC, sales0=SALES0, start=0.307, tra=TRA - TRA_OFFSET, detail=False):
    s, pv = sales0, 0
    for y in range(1, 11):
        new = s * (1 + (g1 if y <= 5 else g2))
        m = start + (margin - start) * min(y, 4) / 4        # margin moves over four years
        profit = new * (m - RENT - DEP) * (1 - TAX)
        pv += (profit - GROW * (new - s)) / (1 + disc) ** y
        s = new
    nxt = s * (1 + term)
    fcf = nxt * (margin - RENT - DEP) * (1 - TAX) - GROW * (nxt - s)
    tv = fcf / (disc - term)
    ev = pv + tv / (1 + disc) ** 10
    eq = ev - LOANS + (CASH - CASH_NEEDED) - tra
    return (ev, eq, eq / SHARES, eq / SHARES * FX) if detail else eq / SHARES * FX

CASES = {  # growth yrs 1-5, 6-10, EBITDA margin reached, growth after, weight
    "weak: the clog fades, discounts spread": (0.010, 0.020, 0.260, 0.020, 0.25),
    "slow: the new 5% pace is the normal one": (0.050, 0.040, 0.300, 0.030, 0.35),
    "base: US recovers in 2028, Asia and Europe carry on": (0.070, 0.050, 0.310, 0.030, 0.28),
    "good: back to about 10%": (0.100, 0.060, 0.325, 0.030, 0.12),
}
def irr(price, args):
    lo, hi = 0.03, 0.30
    for _ in range(60):
        mid = (lo + hi) / 2
        if mid <= args[3] + 0.002 or value(*args, disc=mid) > price: lo = mid
        else: hi = mid
    return lo
if __name__ == "__main__":
    tot = 0
    for k, (*a, w) in CASES.items():
        ev, eq, e, d = value(*a, detail=True)
        tot += w * d
        print(f"{k:55s} EV {ev:6.0f} equity {eq:6.0f} EUR{e:6.2f} ${d:6.2f} w{w} return at 27.61: {irr(27.61, a):.1%}")
    print("weighted $%.2f; less 30%% $%.2f; less 35%% $%.2f" % (tot, tot * .7, tot * .65))
    b = CASES["base: US recovers in 2028, Asia and Europe carry on"][:4]
    print("start-year after-tax operating profit", round(SALES0 * (0.307 - RENT - DEP) * (1 - TAX)))
    print("base, 9% / 11%", [round(value(*b, disc=x), 1) for x in (.09, .11)])
    print("base, margin +-1 point", [round(value(b[0], b[1], b[2] + x, b[3]), 1) for x in (-.01, .01)])
    print("base, TRA full / none", [round(value(*b, tra=x), 1) for x in (365, 0)])
    # dollar 10% weaker: company test on FY2026: -94 sales, -63 EBITDA; euro worth $1.186
    def fxcase(args, sgn):
        global FX
        old = FX; 
        s0 = SALES0 - sgn * 97; dm = (SALES0 * 0.307 - sgn * 66) / s0 - 0.307
        FX = old * (1.111 if sgn > 0 else 0.909)
        r = value(args[0], args[1], args[2] + dm, args[3], sales0=s0, start=0.307 + dm); FX = old
        return r
    for k, (*a, w) in CASES.items(): print(k[:5], "weaker dollar $%.2f stronger $%.2f" % (fxcase(a, 1), fxcase(a, -1)))
    print("weighted weaker %.2f stronger %.2f" % tuple(sum(w * fxcase(a, s) for (*a, w) in CASES.values()) for s in (1, -1)))
