#!/usr/bin/env python3
"""Checks behind GAIN's research.md (per share, fiscal years end March 31). Run: python3 value_model.py

Same model as tools/valuation.py (type financial), plus the cases, the effect of a one-time payout from the SFEG sale,
and the ten-year return and payout-cover sums. Inputs are the per-share tables of the company's annual reports."""
NAV0, PRICE = 16.43, 13.86
YEARS = list(range(2017, 2027))
OPS = [1.48, 1.88, 2.49, -.22, 1.28, 3.08, 1.07, 2.47, 1.78, 4.77]          # profit incl. paper gains, after fees
ADJ_NII = [.74, .82, .77, .90, .69, 1.00, 1.10, 1.00, .97, .88]             # interest income after costs, before the fee on gains
REGULAR = [.75, .77, .81, .82, .84, .87, .93, .96, .96, .96]                # monthly payouts
TOTAL = [.75, .89, .93, 1.03, .93, 1.17, 1.41, 2.20, 1.66, 1.50]            # with extra payouts
NAV = [9.22, 9.95, 10.85, 12.40, 11.17, 11.52, 13.43, 13.09, 13.43, 13.55, 16.78]


def price_for(ret, roe, keep, pb, special=0.0, nav=NAV0, n=5):
    """Highest price that returns `ret` a year. A special payout in year 1 takes the same amount off NAV."""
    v, b = 0.0, nav
    for t in range(1, n + 1):
        ops = roe * b
        cash = ops * (1 - keep)
        b += ops * keep
        if t == 1:
            cash += special
            b -= special
        v += cash / (1 + ret) ** t
    return v + b * pb / (1 + ret) ** n


def ret_at(price, *a, **k):
    lo, hi = -.5, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if price_for(m, *a, **k) > price else (lo, m)
    return lo


def fair(roe, r=.10, g=.02):
    return NAV0 * (roe - g) / (r - g)


if __name__ == "__main__":
    for name, roe, keep, pb in [("good", .14, .25, 1.0), ("base", .11, .25, .9), ("weak", .07, .10, .75)]:
        print(f"{name}: intrinsic {fair(roe):.2f}  20% price {price_for(.2, roe, keep, pb):.2f}  return at {PRICE} {ret_at(PRICE, roe, keep, pb):.1%}")
    for s in (1.0, 2.0, 3.0):
        print(f"base with ${s:.0f} special: 20% price {price_for(.2, .11, .25, .9, s):.2f}  return {ret_at(PRICE, .11, .25, .9, special=s):.1%}")
    for keep, pb in ((.10, 1.0), (.10, .9), (.25, 1.0)):
        print(f"base keep {keep} pb {pb}: {price_for(.2, .11, keep, pb):.2f}")
    for d in (.05, .10):
        print(f"NAV {d:.0%} lower: {price_for(.2, .11, .25, .9, nav=NAV0*(1-d)):.2f}")
    print("ten-year sums: profit", round(sum(OPS), 2), "adj NII", round(sum(ADJ_NII), 2), "regular", round(sum(REGULAR), 2), "total", round(sum(TOTAL), 2))
    roe = [o / n for o, n in zip(OPS, NAV)]
    print("ROE", [f"{x:.1%}" for x in roe], f"avg {sum(roe)/10:.1%}", f"avg FY17-25 {sum(roe[:9])/9:.1%}")
