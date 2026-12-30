"""Academy Sports and Outdoors (ASO): three cases for the value of a share, 2026-12-30. USD millions.

Fiscal 2026 ends January 30, 2027. Start: fiscal 2026 from nine reported months plus the middle of the December 8, 2026
forecast, without the tariff refunds. Year 1 is fiscal 2027. Everything after fiscal 2026 is ours.
Store rent is a cost inside operating profit, so store leases are not taken off again below. Share pay is a cost too.
Run: python3 cases_2026-12-30.py
"""
RATE, TAX = 0.10, 0.225
SALES_0 = (6330 + 6390) / 2
STORES_0, OPEN_0 = 346, 24            # 342 on October 31, 2026; 22-24 planned for the year, 25 named on the December call
# operating profit fiscal 2026 without refunds
NINE_MONTHS = 414.7 - 83.7            # 83.7 of tariff refunds sat in cost of goods sold
PRETAX_YEAR = 402.5 / (1 - .22)       # middle of the net income forecast 390-415, company's 22% tax rate
Q4 = PRETAX_YEAR - 335.2 + 8.2 - 2.5  # less nine months' pre-tax, plus interest, less other income
OP_0 = NINE_MONTHS + Q4
NEW_SALES = 10.5                      # sales a new store really added before it entered the same-store figure: 10.4 in FY2025, about 9 in FY2026
                                      # (see stores_check). It then climbs to about 13; that climb sits inside "comp" below
NEW_COST = 6.5                        # net building 5.0 (6.1 spent a store in FY2023-25, less 1.1 got back by selling and renting) + 1.5 stock
INFLATION = 0.025
SHARES = 60.70 + 1.2                  # outstanding December 1, 2026 + options and unvested stock (diluted less basic: 1.3)
CASH = 200.0 + (380 - 216.3) - 9.1 - 150.0   # October cash + rest of the year's cash flow forecast - dividend - money the stores need [Guess]
DEBT = 500.0
PRICE = 58.35
STOCK = 0.19                          # stock less payables per dollar of extra sales from old stores [Inference: 25% less ~11%, plus receivables; rounded up]

CASES = {
    # weak: lower-income shoppers keep leaving and Dick's takes the better-off ones. Margin goes half way back to 2017-19 (2.7-3.7%)
    "weak": dict(w=.30, comp=(-.02, -.04, -.025, -.005, .005, .01, .01, .01, .01, .01), opens=(22, 14, 6, 4, 4, 4, 4, 4, 4, 4),
                 margin=(.073, .060, .053, .054, .055, .055, .055, .055, .055, .055)),
    # base: as in 2025-26. Prices rise, visits slip, climbing new stores give most of the comp; costs rise a little faster than sales.
    # Fewer openings than the company's 125 in five years, because it missed the 2023 plan and cut its store goal twice
    "base": dict(w=.45, comp=(.010, .007, .007, .007, .010, .010, .010, .010, .010, .010), opens=(25, 22, 18, 15, 12, 10, 10, 8, 8, 8),
                 margin=(.081, .080, .079, .078, .078, .078, .078, .078, .078, .078)),
    # good: the company's April 2026 plan: 125 stores in five years, $8 billion of sales, margin of about 9% after share pay (its 10% is before)
    "good": dict(w=.25, comp=(.02, .02, .02, .02, .02, .02, .02, .02, .02, .02), opens=(26, 25, 25, 25, 25, 22, 20, 18, 16, 15),
                 margin=(.083, .086, .089, .092, .094, .094, .094, .094, .094, .094)),
}
G = 0.02
KEEP_FOR_GROWTH = 0.15                # of profit after year 10: growth of 2% at about 13% on new money


def value(c, rate=RATE, up=0.0, cost=NEW_COST, opens=None, tax=TAX):
    s, last, pv, rows, stores = SALES_0, OPEN_0, 0.0, [], STORES_0
    for i, (cg, n, m) in enumerate(zip(c["comp"], opens or c["opens"], c["margin"]), 1):
        infl = (1 + INFLATION) ** i
        old = s
        s = s * (1 + cg) + NEW_SALES * infl * (n + last) / 2
        op = s * (m + up)
        profit = op * (1 - tax)
        cash = profit - n * cost * infl - old * cg * STOCK
        pv += cash / (1 + rate) ** i
        stores += n
        rows.append((2026 + i, stores, s, op, profit, cash))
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


def stores_check():
    new25, new26 = 39 * 13 + 142.8, 58 * 13 + 110      # 110 = 99.8 in nine months + about 10 in the holiday quarter of 2025 [Inference]
    old22 = 6395.1 - 50.7
    print("\nOld 259 stores, sales each (online included): FY2019 {:.1f}, FY2022 {:.1f}, FY2025 {:.1f}, twelve months to Oct 2026 {:.1f}".format(
        4829.9 / 256, old22 / 259, (6053.4 - new25) / 259, (6252.4 - new26) / 259))
    print(f"  FY2022 to FY2025 {(6053.4 - new25) / old22 - 1:+.1%}; to Oct 2026 {(6252.4 - new26) / old22 - 1:+.1%}; new stores' share of sales {new26 / 6252.4:.0%}")
    built = 42.7 + 100.4 + 107.7 + 119.9
    back = 57.8
    stock = 63 * 1.5
    put_in = built - back + stock
    for y, a, b, comp, n in (("FY2025", 5933.5, 6053.4, -.015, 20), ("FY2026", 6053.4, SALES_0, .015, 24)):
        print(f"  {y}: sales growth outside the same-store figure {b - a - a * comp:.0f} = {(b - a - a * comp) / n:.1f} for each of about {n} store-years")
    print(f"  Money in 63 new stores FY2022-25: building {built:.0f}, got back by selling and renting {back:.0f}, stock {stock:.0f}: {put_in:.0f}, {put_in / 63:.1f} a store")
    sga = 84.8 + 50 + 35 + 10                          # FY2025 from the 10-K; earlier years our guess from partial figures
    pre = 14.6
    c = new25 * .348 - sga
    for label, x in (("as booked", c), ("without opening costs", c + pre)):
        print(f"  New stores FY2025 {label}: sales {new25:.0f}, gross profit less own costs {x:.0f} ({x / new25:.0%}), after tax {x * .775 / put_in:.0%} on the money put in, before head office")
    print(f"  At the chain's own margin of 8.0% a $13M store earns {13 * .08 * .775:.2f} after tax on {NEW_COST}: {13 * .08 * .775 / NEW_COST:.0%}")


def main():
    print(f"FY2026 without refunds: operating profit {OP_0:.0f} = {OP_0 / SALES_0:.2%} of {SALES_0:.0f}; fourth quarter {Q4:.0f}; "
          f"profit a share {(OP_0 - 33.4 + 9.5 + 2.5) * (1 - TAX) / SHARES:.2f} on {SHARES:.1f}M shares; net debt {DEBT - CASH:.0f}")
    for name, c in CASES.items():
        v, rows = value(c)
        print(f"\n{name} ({c['w']:.0%}): ${v:.2f}; at 8/9/11/12% " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.08, .09, .11, .12))
              + f"; buyer's return at ${PRICE} {solve(lambda r: value(c, r)[0] - PRICE, .03, .6):.1%}; one margin point ${value(c, up=.01)[0] - v:.2f}")
        for y, n, s, op, p, cash in rows:
            print(f"  FY{y}: stores {n:4d}  sales {s:6,.0f}  operating profit {op:4.0f} ({op / s:.1%})  after tax {p:4.0f}  cash to owners {cash:4.0f}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f * .7:.2f}; 35% ${f * .65:.2f}; 40% ${f * .6:.2f}")
    print("Weighted at 8/9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.08, .09, .11, .12)))
    print(f"New stores free: ${weighted(cost=0):.2f}; at $8M each: ${weighted(cost=8.0):.2f}; at the company's $4.0M: ${weighted(cost=4.0):.2f}")
    b = CASES["base"]
    print(f"Base, long-run margin at which today's price is fair: {.078 + solve(lambda u: PRICE - value(b, up=u)[0], -.05, .05):.2%}")
    print(f"Base with 5 openings a year from year 3: ${value(b, opens=(26, 14, 5, 5, 5, 5, 5, 5, 5, 5))[0]:.2f}")
    old = dict(comp=(-.03, -.05, -.05, -.02, .0, .01, .01, .01, .01, .01), opens=(20, 8, 0, 0, 0, 0, 0, 0, 0, 0), margin=(.065, .048, .035, .033, .033, .033, .033, .033, .033, .033))
    print(f"Back to the 2017-19 margin (3.3%), same-store sales down 14%: ${value(old)[0]:.2f}")
    stores_check()


if __name__ == "__main__":
    main()
