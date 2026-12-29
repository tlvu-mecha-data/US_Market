#!/usr/bin/env python3
"""Checks behind BBDC's research.md (per share, calendar years). Run: python3 value_model.py

Same model as tools/valuation.py (type financial) plus the cases, what owners earned as Triangle and under Barings,
loan losses with and without Barings' support payments, fees, and today's income rebuilt at full fees and today's
cost of debt. Inputs: company 10-Ks and 10-Qs; Webull prices."""
NAV0, PRICE, SHARES = 10.92, 8.24, 104.707                   # Sept 30, 2026; Dec 28, 2026 close; million shares
YEARS = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, "9M26"]
OPS = [1.44, .94, -.62, -2.29, 1.17, .23, 1.19, .08, 1.19, 1.04, .97, .60]   # total profit after losses and markdowns
NII = [2.16, 1.62, 1.55, .00, .61, .64, .90, 1.12, 1.19, 1.24, 1.12, .78]    # income after costs and fees
PAID = [2.36, 1.89, 1.65, .43, .54, .65, .82, .95, 1.02, 1.04, 1.19, .78]
NAV = [16.11, 15.23, 15.13, 13.43, 10.98, 11.66, 10.99, 11.36, 11.05, 11.28, 11.29, 11.09, 10.92]
# $m, 2019 to Sept 2026
OPS_M = [58.2, 8.2, 77.7, 4.7, 128.0, 110.3, 101.9, 63.0]
NII_M = [30.6, 31.0, 59.0, 115.7, 128.1, 131.2, 117.8, 82.1]
FEES_M = [12.1, 14.3, 34.2, 36.1, 64.6, 56.2, 64.7, 40.1]
BOOK = [1077, 1430, 1735, 2449, 2489, 2449, 2415, 2510]      # investments at value, year ends (rounded)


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
    print(f"avg 2019-25 {sum(roe[4:11])/7:.1%}; 2016-25 {sum(roe[1:11])/10:.1%}; 2026 pace {roe[11]*4/3:.1%}")
    for tag, a, b in (("Triangle 2015-17", 0, 3), ("2016 to Sept 2026", 1, 12), ("Barings 2019 to Sept 2026", 4, 12)):
        print(tag, "income", round(sum(NII[a:b]), 2), "profit", round(sum(OPS[a:b]), 2), "paid", round(sum(PAID[a:b]), 2), "asset value", NAV[a], "->", NAV[b])
    # Barings' loss-protection deals: opening value 13.6 + 44.4 went to capital, the rest through profit; 90.0 cash + 1.3 left
    gain_all, gain_22, gain_25 = 91.3 - 58.0, 91.3 - 15.4 - 44.4, 91.3 - 63.45
    for tag, a, yrs, g in (("2019-Sept 26", 0, 7.75, gain_all), ("2022-Sept 26", 3, 4.75, gain_22), ("2025-Sept 26", 6, 1.75, gain_25)):
        loss = sum(NII_M[a:]) - sum(OPS_M[a:]) + g
        avg = sum(BOOK[a:]) / len(BOOK[a:])
        print(f"{tag}: income {sum(NII_M[a:]):.0f}, profit {sum(OPS_M[a:]):.0f}; losses before support gains {loss:.0f} = {loss/yrs:.1f} a year = {loss/yrs/avg:.2%} of the book")
    print(f"losses ate {(sum(NII_M)-sum(OPS_M))/sum(NII_M):.0%} of income since 2019")
    print(f"support cash 90.0 = {90/SHARES:.2f} a share; asset value without it {NAV0-90/SHARES:.2f}")
    print(f"fees since 2019 {sum(FEES_M):.0f} = {sum(FEES_M)/(sum(FEES_M)+sum(OPS_M)):.0%} of profit before them")
    b = [(0, -10.98)] + [(i + .5, p) for i, p in enumerate(PAID[4:11])] + [(7.4, .78)]
    print(f"Barings holder at asset value {irr(b + [(7.75, NAV0)]):.1%} a year")
    m = [(0, -9.01)] + [(i + .5, p) for i, p in enumerate(PAID[4:11])] + [(7.5, 1.04), (8, PRICE)]
    print(f"bought at 9.01 end 2018, sold today {irr(m):.1%} a year, total {(sum(c for _, c in m[1:]))/9.01-1:.0%}")
    t = [(0, -20.29)] + [(i + .5, p) for i, p in enumerate(PAID[:3])] + [(3.6, .43 + 1.78)] + [(i + 4.5, p) for i, p in enumerate(PAID[4:11])] + [(11.5, 1.04), (12, PRICE)]
    print(f"bought Triangle at 20.29 end 2014: {irr(t):.1%} a year, got back {sum(c for _, c in t[1:]):.2f}")
    # yearly income before the profit fee: 9M26 pace 130.8, Q3 x4 134.2; less dearer debt, plus higher rates, less three loans that stopped paying
    pre = 132 - 8 + 3 - 1
    print(f"income before profit fee {pre}M = {pre/SHARES:.2f}; after the full fee, before losses {pre*.8/SHARES/4:.3f} a quarter against .26")
    for tag, l in (("0.9%", .009), ("1.1%, since 2019", .011), ("1.45%, last seven quarters", .0145), ("1.7%, since 2022", .017)):
        x = (pre - l * 2530) * .8 / SHARES
        print(f"losses {tag}: {l*2530:.0f}M, profit {x:.2f} a share = {x/NAV0:.1%}, {x/4:.3f} a quarter")
    print(f"P/asset value {PRICE/NAV0:.3f}; yield {1.04/PRICE:.1%}, after 24% {1.04*.76/PRICE:.1%}, after 24%+3.8% {1.04*.722/PRICE:.1%}")
    for name, r, pb, nav in [("good", .085, .90, NAV0), ("base", .065, .75, NAV0), ("weak", .045, .60, NAV0 * .9)]:
        v = nav * r / .10
        print(f"{name}: worth {v:.2f}, less 35% {v*.65:.2f}, 20% price {price_for(.2, r, pb, nav):.2f}, return at {PRICE} {ret_at(PRICE, r, pb, nav):.1%}")
    print(f"ROE 7%: {NAV0*.7*.65:.2f}; 7.5%: {NAV0*.75*.65:.2f}; 6%: {NAV0*.6*.65:.2f}; asset value 10% lower {NAV0*.9*.65*.65:.2f}; margin 30% {NAV0*.65*.7:.2f}")
    # after tax: 24% on payouts, price gain or loss ignored for tax (sale 8.19 v 8.24)
    print(f"after 24% tax {ret_at(PRICE, .065*.76, .75):.1%}")
    # what is really paid out is 1.04, so asset value shrinks: same answer another way
    nav, f = NAV0, [(0, -PRICE)]
    for y in range(1, 6):
        e = .065 * nav; f.append((y, 1.04)); nav += e - 1.04
    print(f"if 1.04 keeps being paid: asset value in 5 years {nav:.2f}, return at 0.75x {irr(f + [(5, .75*nav)]):.1%}")
    inv, dbt, eq = 2509.8, 1467.2, 1143.3
    print(f"debt/equity {dbt/eq:.2f}; with 9.1% of Jocassee's debt {(dbt+.091*894.5)/eq:.2f}; fall before the 150% limit {(eq-.5*dbt)/inv:.1%}; 5% off holdings {.05*inv/eq:.0%} of equity, {.05*inv/SHARES:.2f}")
    print(f"profit fee at sister fund's terms: base .75% v 1.25% of ~2,509: {.005*2509:.1f}M, income fee 10% v 20%: ~{.1*(131+12.5):.1f}M")
