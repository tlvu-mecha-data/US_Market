"""Boot Barn (BOOT): three cases for the value of a share, 2026-12-30. USD millions.

Fiscal years end in late March: FY2027 ends March 2027. Start: middle of the October 28, 2026 forecast for
FY2027 without the one-time tariff refunds ($17.6M). Year 1 is FY2028. Everything after FY2027 is ours.
Store rent is a cost inside operating profit, so store leases are not taken off again below.
Run: python3 cases_2026-12-30.py
"""
RATE, TAX = 0.10, 0.255
SALES_0, OPEN_0 = 2579.0, 78          # middle of 2,565-2,593; 75-80 openings
OP_0 = (351 + 362) / 2 - 17.6         # 338.9 = 13.1% of sales
STORES_0 = 539 + 78
NEW_SALES = 3.3                       # first-year sales of a new store: target 3.2, latest 3.4
NEW_COST = 1.8                        # company says 1.7; cash really put in over FY2024-26 came to 1.8 a store (see money_per_store)
INFLATION = 0.025
SHARES = 29.90 + 0.35                 # outstanding Oct 23, 2026 + unvested stock and options [Inference]
# Sep 26 cash, less October buybacks, plus cash we expect from the holiday half [Inference], less money the stores need [Guess]
CASH = 97.4 - 23.0 + 130.0 - 50.0
DEBT = 13.0                           # finance leases; no bank loan
PRICE = 129.50

CASES = {
    # weak: western goes out of fashion again. Same-store sales fall as in FY2023-24 and then a bit more; openings stop after signed leases
    "weak": dict(w=.30, comp=(-.03, -.06, -.02, .0, .01, .015, .02, .02, .02, .02), opens=(65, 35, 15, 10, 10, 10, 10, 10, 10, 10),
                 margin=(.120, .100, .095, .097, .100, .100, .100, .100, .100, .100)),
    # base: old stores roughly keep up with prices, new ones still growing add a little; about 1,000 stores in the end, as dense as Texas is today
    "base": dict(w=.45, comp=(.01, .015, .02, .02, .02, .02, .02, .02, .02, .02), opens=(75, 68, 58, 48, 38, 30, 25, 20, 15, 15),
                 margin=(.129, .128, .127, .127, .127, .127, .127, .127, .127, .127)),
    # good: the company's own plan: 12% more stores a year at first, 1,200 stores, own brands towards half of sales
    "good": dict(w=.25, comp=(.03, .03, .03, .03, .03, .03, .025, .025, .025, .025), opens=(78, 78, 75, 70, 65, 60, 50, 45, 35, 30),
                 margin=(.134, .137, .139, .140, .140, .140, .140, .140, .140, .140)),
}
G = 0.025
KEEP_FOR_GROWTH = 0.125               # of profit after year 10: growth of 2.5% at 20% on new money


def value(c, rate=RATE, up=0.0, cost=NEW_COST, opens=None):
    s, last, pv, rows, stores = SALES_0, OPEN_0, 0.0, [], STORES_0
    for i, (cg, n, m) in enumerate(zip(c["comp"], opens or c["opens"], c["margin"]), 1):
        infl = (1 + INFLATION) ** i
        old = s
        s = s * (1 + cg) + NEW_SALES * infl * (n + last) / 2
        op = s * (m + up)
        profit = op * (1 - TAX)
        cash = profit - n * cost * infl - old * cg * .20     # stock for same-store growth: 20 cents per dollar of sales, given back when sales fall
        pv += cash / (1 + rate) ** i
        stores += n
        rows.append((2027 + i, stores, s, op, profit, cash))
        last = n
    end = rows[-1][4] * (1 + G) * (1 - KEEP_FOR_GROWTH) / (rate - G) / (1 + rate) ** len(rows)
    return (pv + end + CASH - DEBT) / SHARES, rows


def weighted(**k):
    return sum(c["w"] * value(c, **k)[0] for c in CASES.values())


def solve(f, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


# fiscal year: sales, op profit, equity, debt with finance leases, cash, stores, online share, net income, cash from operations, capex, share pay  [10-Ks, Webull copy]
H = {2021: (893.5, 86.3, 394.9, 124.5, 73.1, 273, .186, 59.4, 155.9, 28.4, 7.2), 2022: (1488.3, 258.3, 599.7, 45.6, 20.7, 300, .155, 192.5, 88.9, 60.4, 9.5),
     2023: (1657.6, 231.8, 776.5, 82.2, 18.2, 345, .128, 170.6, 88.9, 124.5, 9.7), 2024: (1667.0, 198.2, 943.6, 15.3, 75.8, 400, .110, 147.0, 236.1, 118.8, 12.9),
     2025: (1911.1, 239.4, 1131.1, 14.4, 69.8, 459, .105, 180.9, 147.5, 148.3, 11.0), 2026: (2253.9, 299.1, 1318.7, 13.5, 141.0, 539, .104, 225.9, 304.9, 178.6, 16.1)}


def money_per_store():
    a, b = H[2023], H[2026]
    yrs = [H[y] for y in (2024, 2025, 2026)]
    made, free = sum(h[7] for h in yrs), sum(h[8] - h[9] - h[10] for h in yrs)
    n = b[5] - a[5]
    cap = lambda h: h[2] + h[3] - h[4]
    print(f"\nFY2024-26, {n} more stores: profit {made:.0f}, left as cash after stores and share pay {free:.0f}, so {made - free:.0f} put in, ${(made - free) / n:.1f}M a store; "
          f"balance sheet capital up {cap(b) - cap(a):.0f}, ${(cap(b) - cap(a)) / n:.1f}M a store")
    for y0 in (2021, 2023, 2024):
        h = H[y0]
        print(f"  Return on new money FY{y0}-26: {(b[1] - h[1]) * .75 / (cap(b) - cap(h)):.0%} after tax (profit +{(b[1] - h[1]) * .75:.0f}, capital +{cap(b) - cap(h):.0f})")
    # stores opened before FY2022, sales in FY2022 and FY2026; the company says the 267 newer ones sold "more than $750M" in FY2026
    old22 = H[2022][0] * (1 - H[2022][6]) - 14 * 3.5     # less about half a year of 28 stores opened in FY2022 [Inference]
    old26 = b[0] * (1 - b[6]) - 750
    print(f"  Old stores (about 272): {old22:,.0f} in FY2022, at most {old26:,.0f} in FY2026: {old26 / old22 - 1:+.0%} in four years, ${old26 / 272:.1f}M each")
    # how full is the map: stores per million people (rounded census estimates)
    print(f"  Stores per million people: Texas {93 / 31.5:.1f}, California {79 / 39.4:.1f}, Arizona {23 / 7.6:.1f}; whole US at Texas's density {93 / 31.5 * 342:,.0f}; 1,200 stores would be {1200 / 342:.1f}")


def main():
    for name, c in CASES.items():
        v, rows = value(c)
        print(f"\n{name} ({c['w']:.0%}): ${v:.2f}; at 8/9/11/12% " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.08, .09, .11, .12))
              + f"; buyer's return at ${PRICE} {solve(lambda r: value(c, r)[0] - PRICE, .03, .6):.1%}; one margin point ${value(c, up=.01)[0] - v:.2f}")
        for y, n, s, op, p, cash in rows:
            print(f"  FY{y}: stores {n:5d}  sales {s:6,.0f}  operating profit {op:4.0f} ({op / s:.1%})  after tax {p:4.0f}  a share {p / SHARES:5.2f}  cash to owners {cash:4.0f}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f * .7:.2f}; 35% ${f * .65:.2f}; 40% ${f * .6:.2f}")
    print("Weighted at 8/9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.08, .09, .11, .12)))
    print(f"New stores free: ${weighted(cost=0):.2f}; at $2.5M each: ${weighted(cost=2.5):.2f}")
    b = CASES["base"]
    print(f"Base, long-run margin at which today's price is fair: {.127 + solve(lambda u: PRICE - value(b, up=u)[0], -.05, .05):.2%}")
    bust = dict(comp=(-.08, -.10, -.06, .0, .02, .02, .02, .02, .02, .02), opens=(50, 10, 0, 0, 0, 0, 0, 0, 0, 0), margin=(.095, .055, .04, .045, .055, .06, .065, .065, .065, .065))
    print(f"Western bust, same-store sales down 22% in three years, margin 4-6.5%: ${value(bust)[0]:.2f}")
    print(f"Base with 20 openings a year from year 3: ${value(b, opens=(75, 50, 20, 20, 20, 20, 20, 20, 20, 20))[0]:.2f}")
    print(f"FY2027 profit a share without refunds: {OP_0 * (1 - TAX) / SHARES:.2f}; price {PRICE / (OP_0 * (1 - TAX) / SHARES):.1f} times it")
    # one new store: company targets, then less wear, tax and sales taken from own stores
    for taken in (0, .3, .6):
        own = (.9 - .09 - taken * .35) * (1 - TAX) / 1.7
        print(f"New store: cash return 53%; after wear and tax{f', less ${taken}M of sales taken from own older stores' if taken else ''}: {own:.0%}")
    money_per_store()


if __name__ == "__main__":
    main()
