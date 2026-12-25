#!/usr/bin/env python3
"""Checks behind NCDL's research.md (per share, calendar years). Run: python3 value_model.py

Same model as tools/valuation.py (type financial) plus the cases, what owners earned since the start and since the
listing, loan losses, and old years restated at today's fees. Inputs: the company's 10-Ks and 10-Qs; Webull prices."""
NAV0, PRICE = 17.13, 11.26                                   # Sept 30, 2026 asset value; Dec 24, 2026 close
YEARS = [2020, 2021, 2022, 2023, 2024, 2025, "9M26"]
NII = [1.05, 1.58, 1.95, 2.52, 2.26, 1.86, 1.20]             # loan income after costs and fees
OPS = [.43, 2.12, .74, 2.27, 2.15, 1.30, .57]                # total profit after markdowns
PAID = [.96, 1.39, 1.81, 2.41, 2.10, 1.90, 1.16]             # declared; 2020 is four payouts in the FY2020 10-K
NAV = [20.00, 18.74, 19.39, 18.32, 18.13, 18.18, 17.72, 17.13]
# $m
NII_M = [5.2, 20.3, 45.5, 84.0, 122.4, 93.3, 59.0]
OPS_M = [2.1, 27.3, 17.3, 75.9, 116.3, 65.6, 28.3]
SHARES = 49.39


def price_for(ret, roe, keep, pb, nav=NAV0, n=5):
    v, b = 0.0, nav
    for t in range(1, n + 1):
        ops = roe * b
        v += ops * (1 - keep) / (1 + ret) ** t
        b += ops * keep
    return v + b * pb / (1 + ret) ** n


def solve(f, lo=-.9, hi=1.0):                                # f falls as the rate rises
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return lo


def ret_at(price, *a, **k):
    return solve(lambda r: price_for(r, *a, **k) - price)


def irr(flows):                                              # [(years from start, cash)]
    return solve(lambda r: sum(c / (1 + r) ** t for t, c in flows))


def fair(roe, nav=NAV0, r=.10, g=0.0):                       # nothing is kept, so nothing grows
    return nav * (roe - g) / (r - g)


if __name__ == "__main__":
    roe = [o / n for o, n in zip(OPS, NAV)]
    print("return on start asset value", dict(zip(YEARS, (f"{x:.1%}" for x in roe))), f"avg 2020-25 {sum(roe[:6])/6:.1%}; 2026 pace {roe[6]*4/3:.1%}")
    print("since 2020: profit", round(sum(OPS), 2), "loan income", round(sum(NII), 2), "paid", round(sum(PAID), 2), "asset value", round(NAV[-1] - NAV[0], 2))
    print("$m: loan income", round(sum(NII_M), 1), "profit", round(sum(OPS_M), 1), "lost", round(sum(NII_M) - sum(OPS_M), 1), f"= {(sum(NII_M)-sum(OPS_M))/sum(NII_M):.0%} of loan income")
    last7 = (122.4*0 + 93.3 + 59.0) - (65.6 + 28.3)
    print("last seven quarters lost $m", round(last7, 1), "a year", round(last7 / 1.75, 1), "per share", round(last7 / 1.75 / SHARES, 2))
    # start-year asset value held to Sept 2026, payouts spread mid-year
    f = [(0, -20.0)] + [(i + .5, p) for i, p in enumerate(PAID[:6])] + [(6.4, PAID[6]), (6.75, 0)]
    print(f"first holder at asset value: {irr(f + [(6.75, 17.13)]):.1%} a year; sold at market Dec 24: {irr(f + [(6.95, .38), (6.98, PRICE)]):.1%}")
    # listing Jan 25, 2024 at $18.05; dates in years after it
    ipo = [(.25, .45), (.3, .10), (.5, .45), (.55, .10), (.75, .45), (.8, .10), (1.0, .45), (1.05, .10), (1.25, .45), (1.5, .45), (1.75, .45),
           (2.0, .45), (2.25, .40), (2.5, .38), (2.75, .38)]
    got = sum(c for _, c in ipo)
    print("since listing: paid", round(got, 2), "price", PRICE, f"total {(got + PRICE)/18.05 - 1:.1%}, a year {irr([(0, -18.05)] + ipo + [(2.92, PRICE)]):.1%}")
    # restated at today's fees: 1.00% of assets (was .75%), 15% of loan income (waived or none before Q2 2025)
    inc, intr = [13.3, 36.3, 82.5, 161.8, 224.0, 207.9], [4.5, 9.8, 25.7, 61.2, 79.9, 77.9]
    mg, waived = [1.5, 4.0, 7.5, 10.5, 14.7, 19.3], [1, 1, 1, 1, 1, None]
    adj = []
    for i in range(6):
        if waived[i]:
            pre = NII_M[i] - mg[i] / 3
            new = pre * .85
        else:
            new = NII_M[i] - 1.6 - 2.25                      # Q1 2025 only: old asset fee and waived profit fee
        cut = (NII_M[i] - new) / NII_M[i] * NII[i]
        adj.append((OPS[i] - cut) / NAV[i])
    print("at today's fees", [f"{x:.1%}" for x in adj], f"avg {sum(adj)/6:.1%}; with 2026 pace {(sum(adj) + roe[6]*4/3)/7:.1%}")
    # 2026 by quarter: loan income and profit fee charged ($m); the fee is capped by losses of the last 12 quarters
    for q, ni, fee in (("Q1", 20.04, 1.535), ("Q2", 20.22, .646), ("Q3", 18.77, 2.812)):
        print(f"{q} 2026: shown {ni/SHARES:.2f}, at the full 15% fee {(ni+fee)*.85/SHARES:.2f}")
    pre = (18.77 + 2.812) * 4 / SHARES                       # yearly loan income before the profit fee, per share
    for tag, l, d in (("losses 0.8% of loans", .30, 0), ("losses 1.3%, 2022-Sept 2026", .50, 0), ("same, rates 1 point lower", .50, -.097), ("losses 1.8%, last seven quarters", .68, 0), ("losses 2.5%", .94, 0), ("losses 0.35%, rates 1 point higher", .13, .10)):
        x = (pre + d - l) * .85                              # the fee is also charged after losses over time
        print(f"build-up, {tag}: ({pre:.2f} {d:+.2f} - {l:.2f}) x 85% = {x:.2f} = {x/NAV0:.1%}")
    mgr = sum([1.5, 4.0, 7.5, 10.5, 14.7, 19.3, 14.7]) + 8.95 + 5.0
    print("manager took $m", round(mgr, 1), f"= {mgr/(mgr+sum(OPS_M)):.0%} of profit before its fees; waived ~{17.4+2.25:.1f}")
    print(f"P/asset value now {PRICE/NAV0:.2f}; yield {1.52/PRICE:.1%}, regular {1.44/PRICE:.1%}, after 24% tax {1.52*.76/PRICE:.1%}")
    for name, r, pb, nav in [("good", .085, .90, NAV0), ("base", .065, .75, NAV0), ("weak", .045, .60, NAV0 * .9)]:
        v = fair(r, nav)
        print(f"{name}: worth {v:.2f}  less 35% {v*.65:.2f}  20% price {price_for(.2, r, 0, pb, nav):.2f}  return at {PRICE} {ret_at(PRICE, r, 0, pb, nav=nav):.1%}")
    print(f"base, gap stays .66: {ret_at(PRICE, .065, 0, .657):.1%}; 7%: less 35% {fair(.07)*.65:.2f}; asset value 10% lower: less 35% {fair(.065, NAV0*.9)*.65:.2f}")
    # after 24% federal tax on payouts, 15% on a sale gain
    a = solve(lambda r: price_for(r, .065*.76, 0, .75) - PRICE - .15*max(0, .75*NAV0-PRICE)/(1+r)**5)
    print(f"base return after federal tax (24% payouts, 15% gain): {a:.1%}")
    inv, debt, net = 1862.0, 1042.6, 846.2
    print("fall in holdings before the 150% limit", round((inv - (inv - (net + debt - 1.5*debt))) , 1), f"= {(net - .5*debt)/inv:.1%}; a 5% fall takes {inv*.05/net:.1%} of equity")
