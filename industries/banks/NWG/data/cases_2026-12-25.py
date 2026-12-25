"""NatWest: normal profit, three cases, and what rates and a slump would cost. GBP millions, pence per London share.
Run: python3 industries/banks/NWG/data/cases_2026-12-25.py"""
FX, ADR, SHARES = 1.2818, 2, 7931          # USD per GBP Dec 24 2026; London shares per ADR; shares in issue Sep 30 2026 (m)
BOOK, TANG = 38569, 28444                  # ordinary holders' equity and tangible equity, Sep 30 2026
PRICE = 15.33

def usd(p): return p / 100 * ADR * FX
def profit(income, costs, losses, tax, at1=340): return (income - costs - losses) * (1 - tax) - at1

cases = {                                  # income, costs incl. conduct, loan losses, tax rate
    "Q3 2026 run rate, normal losses": (18350, 9050, 1125, .265),
    "Base: rates near 3%":             (17900, 9050, 1125, .265),
    "Bear: rates near 2%, losses up":  (16600, 8950, 1600, .28),
    "Bull: rates stay near 4%":        (19900, 9100, 1125, .265),
}
for k, v in cases.items():
    p = profit(*v)
    print(f"{k:34s} {p:6.0f}  {p/SHARES*100:5.1f}p  ${usd(p/SHARES*100):.2f}/ADR  ROE {p/BOOK:.1%}  on tangible {p/TANG:.1%}")

def value(book, roe, keep, pb, h, n=5):
    pv, b = 0, book
    for t in range(1, n + 1):
        pv += b * roe * (1 - keep) / (1 + h) ** t
        b *= 1 + roe * keep
    return pv + b * pb / (1 + h) ** n

def iv(eps, g1, gt, roe, r=.10):
    g2, v, e = (g1 + gt) / 2, 0, eps
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g
        v += e * (1 - g / roe) / (1 + r) ** t
    return v + e * (1 + gt) * (1 - gt / roe) / (r - gt) / (1 + r) ** 10

def ret(price, *a):
    lo, hi = -.9, 3
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if value(*a, m) > price else (lo, m)
    return lo

bv = usd(BOOK / SHARES * 100)
print(f"\nCommon book ${bv:.2f} per ADR, tangible ${usd(TANG/SHARES*100):.2f}; price = {PRICE/ADR/FX*100:.0f}p, {PRICE/bv:.2f}x book, {PRICE/usd(TANG/SHARES*100):.2f}x tangible")
# ROE in dollars = pound ROE less the yearly currency loss (base 0.5%, bear 1%, bull 0)
for k, eps, roe, keep, pb, g in (("base", 1.725, .134, .433, 1.20, .045), ("bear", 1.30, .094, .35, .85, .02), ("bull", 2.19, .176, .45, 1.40, .06)):
    v, p20 = iv(eps, g, .025, roe), value(bv, roe, keep, pb, .20)
    print(f"{k}: value ${v:.2f}, less 35% ${v*.65:.2f}, 20%-a-year price ${p20:.2f}, buy ${min(v*.65,p20):.2f}, return at ${PRICE} {ret(PRICE,bv,roe,keep,pb):.1%}")

print("\nHedge at 1.1% instead of 3.1% on 205bn: pretax", 205000 * .02, "after tax pence", round(205000 * .02 * .735 / SHARES * 100, 1), "of 74.7p earned in the last four quarters")
print("Rates 1 point lower for good, year 3 (company, x4):", 4 * 291, "; year 5, whole hedge:", 2050 + 4 * 68, "-> pence", round((2050 + 4 * 68) * .735 / SHARES * 100, 1))
print("Stress 10% x 30%:", round(449000 * .03), "vs base profit before loan losses", 17900 - 9050, "+ reserves 3602")
print("2020 again (0.88%):", round(449000 * .0088))
ni = [-6955, 752, 1622, 3133, -753, 2950, 3340, 4394, 4519, 5479]
eq = [47480, 41462, 41707, 41182, 38993, 38367, 37412, 32598, 33267, 34070]   # start-of-year; first three = tangible equity + ~6.5bn intangibles
roe = [a / b for a, b in zip(ni, eq)]
print("ROE 2016-25:", [f"{x:.1%}" for x in roe], "avg10 %.1f%% avg 2018-25 %.1f%% avg5 %.1f%%" % (sum(roe) * 10, sum(roe[2:]) / 8 * 100, sum(roe[-5:]) / 5 * 100))
