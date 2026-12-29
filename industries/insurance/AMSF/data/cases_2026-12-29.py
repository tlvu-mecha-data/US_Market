#!/usr/bin/env python3
"""AMSF fair value, 2026-12-29. USD millions; per share USD.
Value = the cash the insurer can pay out while keeping enough equity behind its premiums, at a 10% discount rate.
Bonds and cash are NOT added on top: that money backs the claims, and its income is already in the profit.
Reasons for each input: research.md section 8. Run: python3 cases_2026-12-29.py"""
SH, BOOK, PRICE = 18.53, 237.3, 17.66
TAX = .19             # 21% less the tax-free part of the bond income; 2023-25 was 19-20%
NPE0 = 299            # net premiums earned, 12 months to Sep 2026

# ---- history -------------------------------------------------------------
CAL = dict(zip(range(2006, 2026), [92.4,85.5,80.8,86.2,92.4,100.5,97.5,90.0,87.9,79.8,77.0,84.7,82.9,76.6,76.3,85.7,83.6,85.9,88.7,91.3]))
DEV = {2016:53.0,2017:58.3,2018:57.7,2019:61.0,2020:63.7,2021:74.2,2022:68.3,2023:68.6}   # loss ratio of each accident year as it stands Sep 2026
EXP = {2016:23.0,2017:24.2,2018:24.4,2019:23.6,2020:24.7,2021:27.4,2022:27.5,2023:30.4,2024:30.6,2025:31.3}   # expenses + policyholder dividends
EST = {2024:75.5, 2025:76.5}   # ours, from the paid-claims pattern (triangle.py)

# name, weight, net change in old reserves before tax spread over 3 years, loss ratio by year 2027-31 then normal,
# expense + policyholder dividend ratio 2027-31 then normal, premium growth 2027-31 then after, invest. income now -> normal, premiums per $ of equity
CASES = [
 ("weak", .30, -45, [77,77,75,73,71, 69.0], [32.5,32.5,32,31.5,31, 30.0], [.00,.00,.01,.02,.02, .02], 26, 27, 1.20),
 ("base", .45,   0, [75.5,74.5,71,68,65, 65.0], [32,31.5,31,30.5,30, 30.0], [.02,.02,.04,.05,.05, .025], 26.5, 30, 1.25),
 ("good", .25, +30, [73,70,65,61,60, 61.5], [31.5,31,30,29,28.5, 29.0], [.03,.05,.08,.08,.06, .03], 27, 33, 1.30),
]
def value(c, r=.10, margin_shift=0.0):
    n, w, res, lr, ex, g, i0, i1, lev = c
    npe, eq, v, rows = NPE0*(1), BOOK, 0.0, []
    for t in range(1, 11):
        k = min(t-1, 5)
        npe *= 1 + g[k]
        inv = i0 + (i1-i0)*min(t, 5)/5 if t <= 5 else inv*(1+g[k])
        cr = lr[k] + ex[k] + margin_shift
        ni = (npe*(1-cr/100) + inv + (res/3 if t <= 3 else 0))*(1-TAX)
        need = npe/lev
        pay = eq + ni - need
        rows.append((2026+t, npe, cr, ni, ni/eq, pay))
        eq = need; v += pay/(1+r)**t
    gt = g[5]
    ni = (npe*(1+gt)*(1-(lr[5]+ex[5]+margin_shift)/100) + inv*(1+gt))*(1-TAX)
    tv = (ni - gt*eq)/(r-gt)
    return (v + tv/(1+r)**10)/SH, rows, ni, eq
def weighted(r=.10, s=0.0): return sum(c[1]*value(c, r, s)[0] for c in CASES)

if __name__ == "__main__":
    print("average calendar combined ratio 2006-25 %.1f, 2016-25 %.1f, 2006-14 %.1f" % (sum(CAL.values())/20, sum(CAL[y] for y in range(2016,2026))/10, sum(CAL[y] for y in range(2006,2015))/9))
    true = {y: (DEV.get(y) or EST[y]) + EXP[y] for y in EXP}
    print("each accident year on its own, as now known or estimated:", {y: round(x,1) for y,x in true.items()}, "average %.1f" % (sum(true.values())/10))
    for c in CASES:
        v, rows, ni, eq = value(c)
        print(f"\n{c[0]} (weight {c[1]:.0%}): ${v:.2f} a share; settled combined {c[3][5]+c[4][5]:.1f}%")
        for y, p, cr, n, roe, pay in rows[:6]: print(f"  {y} premiums {p:5.0f} combined {cr:5.1f} profit {n:5.1f} (${n/SH:5.2f}, {roe:5.1%} on start equity) can pay ${pay/SH:5.2f}")
    f = weighted()
    print(f"\nweighted ${f:.2f}; less 30% ${f*.7:.2f}; less 35% ${f*.65:.2f}; price ${PRICE}")
    print("discount 9%% / 11%%: %.2f / %.2f" % (weighted(.09), weighted(.11)))
    print("every combined ratio 1 point worse / better: %.2f / %.2f" % (weighted(s=1), weighted(s=-1)))
    for nm, i in (("weak",0),("base",1),("good",2)):
        v = value(CASES[i])[0]; print(f"  {nm} = {v/(BOOK/SH):.2f}x book")
    print("\nLast 12 months to Sep 2026 and what is left without old-claim gains")
    for lab, lr in (("as booked, 72%", 72), ("our estimate, 76%", 76)):
        pre = 299*(1-(lr+32.7)/100)+26.5
        print(f"  {lab}: combined {lr+32.7:.1f}, before tax {pre:.1f}, after {pre*(1-TAX):.1f}, ${pre*(1-TAX)/SH:.2f} a share, {pre*(1-TAX)/BOOK:.1%} on equity")
    print("bond yields 1 point lower for good: about $%.1fM a year less after tax, $%.2f a share" % (753*.01*.9*(1-TAX), 753*.01*.9*(1-TAX)/SH))
