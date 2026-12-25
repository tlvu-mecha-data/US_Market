#!/usr/bin/env python3
"""Checks behind SLRC's research.md (per share, calendar years). Run: python3 value_model.py

Same model as tools/valuation.py (type financial) plus the cases, the ten-year return, payout cover and the
owned finance companies' profit against the value SLRC puts on them. Inputs come from the company's 10-Ks and 10-Q."""
NAV0, PRICE, SHARES = 17.83, 11.22, 54.56          # Sept 30, 2026 asset value; Dec 24, 2026 close; shares at Sept 30 (m)
OPS = [2.52, 1.67, 1.58, 1.33, .36, 1.41, .35, 1.40, 1.75, 1.70]             # 2016-2025 profit incl. paper changes, after fees
NII = [1.68, 1.62, 1.77, 1.71, 1.40, 1.44, 1.48, 1.69, 1.76, 1.59]           # loan income after costs
PAID = [1.60, 1.60, 1.64, 1.64, 1.64, 1.64, 1.64, 1.64, 1.64, 1.64]
NAV = [20.79, 21.74, 21.81, 21.75, 21.44, 20.16, 19.93, 18.33, 18.09, 18.20, 18.26]  # year ends 2015-2025
PX = [16.43, 20.82, 20.21, 19.19, 20.62, 17.51, 18.43, 13.91, 15.03, 16.16, 15.46]
# Owned finance companies, $m: SLRC's share of their yearly profit
CREDIT, EQUIP = [7.5, 6.5, 24.9, 13.8], [-2.9, -6.4, -9.5, 2.6]              # 2022-2025
KBH = [x * .875 for x in (13.3, 9.1, 12.0)] + [25.1 * .9375]                 # share owned: 87.5%, 93.75% at end 2025
BUS, HEALTH = [3.9, -9.5, 10.5, 9.6], [x * .91 for x in (3.5, 5.5, 5.6, 6.9)]  # 2022-2025; both joined April 2022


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


def fair(roe, nav=NAV0, r=.10, g=0.0):             # nothing is kept, so nothing grows
    return nav * (roe - g) / (r - g)


if __name__ == "__main__":
    roe = [o / n for o, n in zip(OPS, NAV)]
    print("return on start asset value", [f"{x:.1%}" for x in roe], f"avg {sum(roe)/10:.1%}")
    print("10y profit", round(sum(OPS), 2), "loan income", round(sum(NII), 2), "paid", round(sum(PAID), 2), "asset value change", round(NAV[-1] - NAV[0], 2))
    print("price/asset value", [round(p / n, 2) for p, n in zip(PX, NAV)], "avg 11", round(sum(p / n for p, n in zip(PX, NAV)) / 11, 2), "last 4", round(sum(p / n for p, n in zip(PX[-4:], NAV[-4:])) / 4, 2), "now", round(PRICE / NAV0, 2))
    losses = (sum(NII) - sum(OPS)) / 10
    nii, refi = .33 * 4, .07       # notes repriced from ~3.6% to ~6.3% cost ~$7m a year; the lower fee takes up a third of it
    print(f"build-up: loan income {nii:.2f} - dearer notes {refi} - usual losses {losses:.2f} = {nii - refi - losses:.2f} = {(nii - refi - losses)/NAV0:.1%}")
    for tag, pre in (("now", 21.6), ("after dearer notes", 21.6 - 1.75), ("floor", 17.0)):
        x, h, c = pre / SHARES, .0175 * NAV0, .0175 * NAV0 / (1 - .175)   # 7% hurdle, 100% catch-up, 17.5% fee
        print(f"quarterly loan income per share, {tag}: before fee {x:.3f} -> after {x if x < h else h if x < c else x*.825:.3f}")
    low = NAV0 - (718.5 - 532.7) / SHARES
    print("asset value with owned lenders at their own book:", round(low, 2))
    for name, r, pb, nav in [("good", .085, .90, NAV0), ("base", .065, .75, NAV0), ("weak", .055, .60, low)]:
        f = fair(r, nav)
        print(f"{name}: worth {f:.2f}  less 35% {f*.65:.2f}  20% price {price_for(.2, r, 0, pb, nav):.2f}  return at {PRICE} {ret_at(PRICE, r, 0, pb, nav=nav):.1%}")
    print(f"base, gap stays 0.63: {ret_at(PRICE, .065, 0, .63):.1%};  base at 7%: worth {fair(.07):.2f}, less 35% {fair(.07)*.65:.2f};  asset value 10% lower: less 35% {fair(.065, NAV0*.9)*.65:.2f}")
    yr = [sum(x) for x in zip(CREDIT, EQUIP, KBH, BUS, HEALTH)]
    print("owned lenders, SLRC share of profit 2022-25", [round(x, 1) for x in yr], "sum", round(sum(yr), 1), "avg", round(sum(yr) / 4, 1), "value / avg profit", round(743.5 / (sum(yr) / 4), 1), "value / last-12-month 54:", round(743.5 / 54, 1))
