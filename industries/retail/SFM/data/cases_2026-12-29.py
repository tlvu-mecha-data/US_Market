"""Sprouts Farmers Market (SFM): three cases for the value of a share, 2026-12-29. USD millions.

Start: the 2026 forecast of October 28, 2026 on 52 weeks (sales about 9,180, operating profit about 605).
Year 1 is 2027. Everything after 2026 is ours. Facts are in research.md.
Store rent is a cost inside operating profit, so store leases are not taken off again below.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX = 0.10, 0.25
SALES_0, OPEN_0 = 9180.0, 43          # 42 net new stores + 1 closed
NEW_SALES = 13.0                      # first-year sales of a new store: company target; 2025-26 totals fit it
NEW_COST = 4.0                        # company target 3.8 (building, stock, opening costs) + something for warehouses [Inference]
INFLATION = 0.025
SHARES = 92.23 + 0.60                 # outstanding late Oct 2026 + unvested stock and options [Inference]
CASH = 228.7 - 30.0 - 150.0           # Sep 27, less October buybacks, less money the stores need [Guess]
DEBT = 3.5 + 129.6                    # mostly the new head office, booked as a debt-like obligation
PRICE = 48.38

CASES = {
    # weak: the 2016-19 story again. Price cuts don't bring visits back; margin returns to 2018-19; openings cut after signed leases
    "weak": dict(w=.30, comp=(-.03, -.015, .0, .01, .015, .02, .02, .02, .02, .02), opens=(36, 22, 10, 10, 10, 10, 10, 10, 10, 10),
                 margin=(.046, .041, .039, .040, .041, .042, .042, .042, .042, .042)),
    # base: price cuts cost what analysts expect, visits level off in 2028, margin settles between the ordinary years (4.9% in 2017-19 and 2021-23) and the ten-year average (5.5%)
    "base": dict(w=.45, comp=(-.015, .01, .02, .025, .025, .025, .025, .025, .025, .025), opens=(38, 32, 28, 26, 25, 25, 25, 25, 25, 25),
                 margin=(.051, .051, .052, .053, .053, .053, .053, .053, .053, .053)),
    # good: the cuts work within a year, vendor money and own warehouses pay for them, 40 stores a year go on; margin of 2024 and 2026, not 2025
    "good": dict(w=.25, comp=(.005, .03, .03, .03, .03, .03, .025, .025, .025, .025), opens=(40, 40, 42, 44, 45, 45, 45, 45, 45, 45),
                 margin=(.055, .060, .063, .065, .065, .065, .065, .065, .065, .065)),
}
G = 0.025
KEEP_FOR_GROWTH = 0.10                # of profit after year 10: growth of 2.5% at 25% on new money


def value(c, rate=RATE, up=0.0, cost=NEW_COST, opens=None):
    s, last, pv, rows = SALES_0, OPEN_0, 0.0, []
    for i, (cg, n, m) in enumerate(zip(c["comp"], opens or c["opens"], c["margin"]), 1):
        infl = (1 + INFLATION) ** i
        s = s * (1 + cg) + NEW_SALES * infl * (n + last) / 2
        op = s * (m + up)
        profit = op * (1 - TAX)
        cash = profit - n * cost * infl          # upkeep of old stores = wear charged in profit
        pv += cash / (1 + rate) ** i
        rows.append((2026 + i, s, op, profit, cash))
        last = n
    end = rows[-1][3] * (1 + G) * (1 - KEEP_FOR_GROWTH) / (rate - G) / (1 + rate) ** len(rows)
    return (pv + end + CASH - DEBT) / SHARES, rows


def weighted(**k):
    return sum(c["w"] * value(c, **k)[0] for c in CASES.values())


def solve(f, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


def main():
    for name, c in CASES.items():
        v, rows = value(c)
        print(f"\n{name} ({c['w']:.0%}): ${v:.2f}; at 8/9/11/12% " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.08, .09, .11, .12))
              + f"; buyer's return at ${PRICE} {solve(lambda r: value(c, r)[0] - PRICE, .03, .6):.1%}; one margin point ${value(c, up=.01)[0] - v:.2f}")
        for y, s, op, p, cash in rows:
            print(f"  {y}: sales {s:7,.0f}  operating profit {op:5.0f} ({op / s:.1%})  after tax {p:5.0f}  a share {p / SHARES:5.2f}  cash to owners {cash:5.0f}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f * .7:.2f}; 35% ${f * .65:.2f}; 40% ${f * .6:.2f}")
    print("Weighted at 8/9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.08, .09, .11, .12)))
    print(f"If new stores cost nothing: ${weighted(cost=0):.2f}; if each costs $6M: ${weighted(cost=6):.2f}")
    b = CASES["base"]
    print(f"Base, margin held where today's price is fair: {.053 + solve(lambda u: PRICE - value(b, up=u)[0], -.05, .05):.2%} long run")
    print(f"Weak, but the margin stays near 3%: ${value(CASES['weak'], up=-.012)[0]:.2f}")
    few = (38, 20, 10, 5, 5, 5, 5, 5, 5, 5)
    print(f"Base with far fewer openings, same margin and same-store sales: ${value(b, opens=few)[0]:.2f}")
    # one new store, company targets, then less what it takes from own older stores
    for bps, flow in ((100, .20), (125, .20), (150, .25)):
        taken = SALES_0 * bps / 1e4 / OPEN_0
        ebitda, wear = 16.0 * .08, 3.8 / 15
        own = (ebitda - wear) * (1 - TAX) / 3.8
        net = (ebitda - wear - taken * flow) * (1 - TAX) / 3.8
        print(f"New store: cash return {ebitda / 3.8:.0%}, after wear and tax {own:.0%}; takes ${taken:.1f}M of sales from own stores ({bps} bp, {flow:.0%} lost): {net:.0%}")


if __name__ == "__main__":
    main()
