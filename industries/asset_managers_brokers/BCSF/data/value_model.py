#!/usr/bin/env python3
"""Checks behind BCSF's research.md (per share, calendar years). Run: python3 value_model.py

Same model as tools/valuation.py (type financial) plus the cases, what owners earned since the start and since the
listing, loan losses, and today's loan income rebuilt at full fees. Inputs: company 10-Ks and 10-Qs; Webull prices."""
NAV_SEP, SPECIAL, PRICE = 16.49, .40, 10.13                  # Sept 30, 2026; paid Jan 26, 2027 (record Dec 31); Dec 24 close
NAV0 = NAV_SEP - SPECIAL                                     # what a buyer after the special payout gets
YEARS = [2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, "9M26"]
OPS = [.99, .69, 1.90, .14, 1.86, 1.63, 1.91, 1.85, 1.53, .53]    # total profit after markdowns
NII = [.73, 1.45, 1.64, 1.46, 1.36, 1.59, 2.19, 2.09, 1.88, 1.29]  # loan income after costs and fees
PAID = [.70, 1.52, 1.64, 1.43, 1.36, 1.38, 1.60, 1.80, 1.95, 1.26]
NAV = [20.10, 20.30, 19.46, 19.72, 16.54, 17.04, 17.29, 17.60, 17.65, 17.23, 16.49]
OPS_M = [.6, 19.3, 26.6, 98.1, 8.3, 119.8, 105.5, 123.4, 119.4, 98.8, 34.2]      # $m from Oct 2016
NII_M = [-1.1, 14.2, 55.9, 84.9, 85.8, 87.7, 102.7, 141.6, 134.7, 121.6, 83.7]
SHARES = 64.87


def price_for(ret, roe, pb, nav=NAV0, n=5):                  # nothing kept
    return sum(roe * nav / (1 + ret) ** t for t in range(1, n + 1)) + nav * pb / (1 + ret) ** n


def solve(f, lo=-.9, hi=1.0):
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return lo


def ret_at(price, *a, **k):
    return solve(lambda r: price_for(r, *a, **k) - price)


def irr(flows):
    return solve(lambda r: sum(c / (1 + r) ** t for t, c in flows))


if __name__ == "__main__":
    roe = [o / n for o, n in zip(OPS, NAV)]
    print("return on start asset value", dict(zip(YEARS, (f"{x:.1%}" for x in roe))))
    print(f"avg 2018-25 {sum(roe[1:9])/8:.1%}, 2021-25 {sum(roe[4:9])/5:.1%}, 2026 pace {roe[9]*4/3:.1%}")
    print("since Oct 2016: profit", round(sum(OPS) + .51, 2), "paid", round(sum(PAID) + .015, 2), "asset value", round(NAV_SEP - 20, 2))
    print("$m: loan income", round(sum(NII_M), 1), "profit", round(sum(OPS_M), 1), f"lost {(sum(NII_M)-sum(OPS_M)):.0f} = {(sum(NII_M)-sum(OPS_M))/sum(NII_M):.0%}")
    f = [(0, -20.0)] + [(i + .7, p) for i, p in enumerate(PAID[:9])] + [(9.6, PAID[9])]
    print(f"first holder, asset value: {irr(f + [(9.96, NAV_SEP)]):.1%} a year; at market: {irr(f + [(10.2, .42), (10.2, PRICE)]):.1%}")
    # listing Nov 15, 2018 at $20.25; 0.41 for Q4 2018, then the yearly payouts, mid-year; rights not used or sold
    ipo = [(.2, .41)] + [(i + .63, p) for i, p in enumerate(PAID[2:9])] + [(7.6, 1.26), (8.1, .42)]
    got = sum(c for _, c in ipo)
    print(f"listing buyer: paid {got:.2f}, total {(got+PRICE)/20.25-1:.0%}, a year {irr([(0,-20.25)]+ipo+[(8.1, PRICE)]):.1%}")
    # 2020 rights offering: 51.65M shares at 17.29 + 12.91M at 10.2163
    print(f"rights: price {10.2163/17.29:.0%} of asset value; asset value after {(51.65*17.29+12.91*10.2163)/(51.65+12.91):.2f}")
    # today's yearly loan income before the profit fee ($27.7m in Q3), less the dearer debt that replaced the 2.55% notes
    pre, debt = 27.7 * 4 / SHARES, .16
    print(f"payout cover: Q3 shown .43; at the full 17.5% fee and new debt cost {(pre-debt)*.825/4:.2f} against .42")
    for tag, l in (("0.75%", .0075), ("0.9%, 2022-Sept 2026", .009), ("1.3%, last 12 quarters", .013), ("1.75%, last seven quarters", .0175)):
        loss = l * 2284 / SHARES
        x = (pre - debt - loss) * .825
        print(f"build-up, losses {tag}: ({pre:.2f} - {debt} - {loss:.2f}) x 82.5% = {x:.2f} = {x/NAV_SEP:.1%} of asset value; cash payout covered per quarter {x/4:.2f}")
    print(f"P/asset value {PRICE/NAV_SEP:.2f}; after the special {(PRICE-SPECIAL)/NAV0:.2f}; yield {1.68/PRICE:.1%}, after 24% tax {1.68*.76/PRICE:.1%}; at 1.40 a year {1.40/PRICE:.1%}, {1.40*.76/PRICE:.1%}")
    net = PRICE - SPECIAL                                    # a buyer today also gets the special: count it off the price
    for name, r, pb, nav in [("good", .085, .90, NAV0), ("base", .065, .75, NAV0), ("weak", .045, .60, NAV0 * .9)]:
        v = nav * r / .10
        print(f"{name}: worth {v:.2f}, less 35% {v*.65:.2f}, 20% price {price_for(.2, r, pb, nav):.2f}, return at {PRICE} without the special {ret_at(PRICE, r, pb, nav):.1%}, with it {ret_at(net, r, pb, nav):.1%}")
    gap = net / NAV0
    print(f"base, gap stays {gap:.2f}: {ret_at(net, .065, gap):.1%}; ROE 7%: {NAV0*.7*.65:.2f}; ROE 6%: {NAV0*.6*.65:.2f}; asset value 10% lower: {NAV0*.9*.65*.65:.2f}; with 16.49: {16.49*.65*.65:.2f}")
    a = solve(lambda r: price_for(r, .065 * .76, .75) - net - .15 * max(0, .75 * NAV0 - net) / (1 + r) ** 5)
    print(f"base after federal tax (24% payouts, 15% gain, special taxed too): {solve(lambda r: price_for(r, .065*.76, .75) - (PRICE - SPECIAL*.76) - .15*max(0, .75*NAV0-PRICE)/(1+r)**5):.1%}")
    inv, dbt, eq = 2270.3, 1340.0, 1069.8
    print(f"debt/equity {dbt/eq:.2f}; with its share of the ventures' debt {(dbt+.64*372.2+.5*1382)/eq:.2f}")
    print(f"fall before the 150% limit: {(eq-.5*dbt)/inv:.1%}; now less the special {(eq-26-.5*dbt)/inv:.1%}; 5% off holdings, ventures seen through: {.05*(inv-381.3+.64*696.9+.5*1617.7)/eq:.0%} of equity")
