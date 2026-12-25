#!/usr/bin/env python3
"""Checks behind KBDC's research.md (per share, calendar years). Run: python3 value_model.py

Same model as tools/valuation.py (type financial) plus the build-up of a normal year, the cases, the fee cap, past returns
and loan losses. Inputs come from the company's 10-Ks (FY2021-2025) and 10-Qs of 2026. $ millions unless per share."""
NAV0, PRICE, SHARES = 15.71, 12.12, 65.80          # Sept 30, 2026 asset value; Dec 24, 2026 close; shares Oct 29, 2026 (m)
YEARS = [2021, 2022, 2023, 2024, 2025]
START = [14.86, 16.22, 16.50, 16.42, 16.70]        # asset value at the start of the year (Feb 5 for 2021)
OPS = [2.22, 1.62, 1.98, 2.09, 1.33]               # total profit after fees, as in the highlights table
NII = [.94, 1.48, 2.16, 2.03, 1.67]
PAID = [.86, 1.34, 2.06, 1.70, 1.80]
RET_NAV = [.142, .103, .125, .126, .098, .050]     # company's own total return on asset value; last one is nine months of 2026
LOSS = {2021: 12.2, 2022: 5.6, 2023: -7.7, 2024: 3.4, 2025: -22.2, 2026: -51.5}  # realized + unrealized, before tax
BOOK = [578.4, 1165, 1363, 1995, 2198, 2223]       # holdings at value, year ends 2021-2025 and Sept 2026
Q = [("Q1", 28.9, 3.11), ("Q2", 27.6, 1.90), ("Q3", 30.2, 1.20)]                 # 2026: loan income after costs, profit fee


def price_for(ret, roe, keep, pb, nav=NAV0, n=5):
    v, b = 0.0, nav
    for t in range(1, n + 1):
        ops = roe * b
        v += ops * (1 - keep) / (1 + ret) ** t
        b += ops * keep
    return v + b * pb / (1 + ret) ** n


def ret_at(price, *a, **k):
    lo, hi = -.5, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if price_for(m, *a, **k) > price else (lo, m)
    return lo


def fair(roe, nav=NAV0, r=.10):                     # nothing is kept, so nothing grows
    return nav * roe / r


def normal(pre, rates=0.0, spreads=0.0, loss=0.0):  # total profit after a 15% fee that counts losses, per share
    return .85 * (pre + rates + spreads - loss) / SHARES


if __name__ == "__main__":
    roe = [o / s for o, s in zip(OPS, START)]
    print("return on start asset value", dict(zip(YEARS, [f"{x:.1%}" for x in roe])), f"2022-25 avg {sum(roe[1:])/4:.1%}")
    print("2021-25 profit", round(sum(OPS), 2), "loan income", round(sum(NII), 2), "paid", round(sum(PAID), 2))
    g = 1.0
    for r in RET_NAV:
        g *= 1 + r
    print(f"return on asset value since Feb 2021: {g-1:.0%} total, {g**(1/5.65)-1:.1%} a year")
    print(f"IPO buyer: 16.63 -> {PRICE} + 4.30 paid = {(PRICE+4.30)/16.63-1:.1%} in total, before reinvesting")
    avg = [(BOOK[i] + BOOK[i + 1]) / 2 for i in range(1, 5)]
    avg[-1] *= .75
    tot = sum(LOSS[y] for y in range(2023, 2027))
    print(f"losses 2023 to Sept 2026: {tot:.1f} on {sum(avg):.0f} holding-years = {-tot/sum(avg):.2%} a year; 2026 alone {51.5/avg[-1]:.1%}; since 2021 {sum(LOSS.values()):.1f}")
    for n, nii, fee in Q:
        pre = nii + fee
        full = .15 * pre
        print(f"{n} 2026: loan income {nii/66.04:.2f} a share; with the full 15% fee ({full:.1f} not {fee}) {(pre-full)/66.04:.2f}")
    print(f"2024 without waivers: {(129.3-17.7)/63.76:.2f} a share, not 2.03")
    pre = (30.2 + 1.20 - 1.7 + .9) * 4              # Q3, one-time income cut from 1.7 to the nine-month average of 0.9 a quarter
    base = normal(pre, spreads=-5.5, loss=26.0)     # half of the gap between new (5.38) and old (5.87) loan margins on $2.2bn; losses 1.17%
    print(f"normal year: before fee {pre:.1f}, tighter margins -5.5, losses -26.0, less 15% fee -> {base:.2f} a share = {base/NAV0:.1%}")
    print(f"  rates one point lower: {normal(pre, rates=-8.6, spreads=-5.5, loss=26.0)/NAV0:.1%}; losses 0.75%: {normal(pre, spreads=-5.5, loss=16.7)/NAV0:.1%}; losses 2%: {normal(pre, spreads=-5.5, loss=44.5)/NAV0:.1%}")
    bad_cost, bad_fv = .054 * 2201.7, 78.4
    print(f"loans not paying: cost {bad_cost:.0f}, carried {bad_fv} = {bad_fv/bad_cost:.0%}; at 40 cents asset value falls {(bad_fv-.4*bad_cost)/SHARES:.2f}; SG Credit 117.7 = {117.7/1036.3:.1%} of equity")
    weak = NAV0 - (bad_fv - .4 * bad_cost) / SHARES - .25 * 117.7 / SHARES
    print(f"weak asset value (loans not paying at 40 cents, SG Credit cut by a quarter): {weak:.2f}")
    for name, r, pb, nav in [("good", .10, .95, NAV0), ("base", .075, .80, NAV0), ("weak", .055, .60, weak)]:
        f = fair(r, nav)
        print(f"{name}: worth {f:.2f}  less 30% {f*.7:.2f}  20% price {price_for(.2, r, 0, pb, nav):.2f}  return at {PRICE} {ret_at(PRICE, r, 0, pb, nav=nav):.1%}")
    print(f"gap stays 0.77: {ret_at(PRICE, .075, 0, .77):.1%}; asset value 10% lower: {fair(.075, NAV0*.9)*.7:.2f}; normal return 8.5%: {fair(.085)*.7:.2f}; margin 35%: {fair(.075)*.65:.2f}")
    d = .075 * NAV0
    for t in (.24, .37):
        lo, hi = -.5, 1.0
        for _ in range(100):
            m = (lo + hi) / 2
            v = sum(d * (1 - t) / (1 + m) ** k for k in range(1, 6)) + (.8 * NAV0 - .15 * (.8 * NAV0 - PRICE)) / (1 + m) ** 5
            lo, hi = (m, hi) if v > PRICE else (lo, m)
        print(f"after {t:.0%} tax on payouts: {lo:.1%} a year")
    debt, eq = 1212, 1036.3
    print(f"holdings can fall {(debt+eq-1.5*debt)/2223:.0%} before 150% cover ({(debt+eq)/debt:.0%} now)")
