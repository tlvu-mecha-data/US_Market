"""Second look at LKFN and FFIN beside CHCO, one method for all three (2026-12-30). USD millions, per share where said.

Idea: each year the bank keeps growth x capital, where capital is tangible equity BEFORE bond losses (what regulators count),
and pays out the rest. Old low-yield bonds slowly come due; the base case counts half of the extra income, because a normal
margin already holds part of it. Inputs come from the full studies; the loan-loss rates are the average yearly charge of 2008-25.
Run: python3 industries/banks/data/second_look_2026-12-30.py
"""


def value(profit, shares, capital, g1, g2, gt, r, short=0.0, life=8, share=0.5, tax=0.19):
    """short = yearly income the bonds lack against new ones, before tax; life = years for them to come due."""
    v, e, c = 0.0, profit, capital
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g
        extra = short * share * (1 - tax) * (1 - (1 - 1 / life) ** t)
        v += (e + extra - g * c) / (1 + r) ** t
        c *= 1 + g
    extra = short * share * (1 - tax) * (1 - (1 - 1 / life) ** 11)
    return (v + (e * (1 + gt) + extra - gt * c) / (r - gt) / (1 + r) ** 10) / shares


def normal(b, case):
    margin, fees, costs, loss, *_ = b[case]
    before = b["earning"] * margin - b["tax_adj"] + fees - costs
    return before, (before - b["loans"] * loss) * (1 - b["tax"])


def yearly_return(price, f):
    lo, hi = 0.04, 0.30
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > price else (lo, mid)
    return lo


# case = margin, fees, costs, yearly loan loss, growth years 1-5, years 6-10, after, share of the bond income counted
BANKS = {
    "LKFN": dict(price=51.87, shares=25.1, assets=7208, earning=6838, loans=5683, capital=29.1 * 25.1 + 182.5, short=245 / 8.5,
                 life=11, tax=0.19, tax_adj=4.5,
                 weak=(.0320, 47.5, 145, .0035, .02, .02, .02, 0), base=(.0345, 49.5, 145, .0029, .04, .04, .03, .5),
                 good=(.0360, 51, 146, .0015, .055, .05, .03, 1)),
    "FFIN": dict(price=25.11, shares=143.4, assets=15163, earning=14430, loans=8539, capital=10.59 * 143.4 + 489.6, short=6008 * .016,
                 life=8, tax=0.183, tax_adj=14.4,
                 weak=(.0335, 130, 325, .0040, .03, .03, .025, 0), base=(.0378, 138, 324, .0028, .055, .05, .03, .5),
                 good=(.0395, 142, 324, .0012, .07, .06, .03, 1)),
}
# set aside for bad loans each year and loans at the time (approximate for the older years)
SET_ASIDE = {
    "LKFN": ([10.21, 21.2, 23.95, 13.8, 2.55, 0, 0, 0, 1.15, 3.0, 6.4, 3.24, 14.77, 1.08, 9.38, 5.85, 16.75, 11.8],
             [1662, 1907, 2040, 2163, 2250, 2407, 2535, 2947, 3250, 3640, 3870, 3960, 4460, 4400, 4430, 4850, 5030, 5230]),
    "FFIN": ([7.957, 11.419, 8.962, 6.626, 3.484, 3.753, 4.465, 9.685, 10.212, 6.53, 5.665, 2.965, 19.517, -1.139, 17.427, 10.631, 13.821,
              28.609],
             [1537, 1495, 1544, 1715, 1910, 2432, 2786, 3100, 3350, 3450, 3900, 4100, 5153, 5341, 5924, 6784, 7516, 8130]),
}

if __name__ == "__main__":
    for name, b in BANKS.items():
        for case in ("weak", "base", "good"):
            _, p = normal(b, case)
            g1, g2, gt, sh = b[case][4:]
            f = lambda r, s=sh: value(p, b["shares"], b["capital"], g1, g2, gt, r, b["short"], b["life"], s, b["tax"])
            print(f"{name} {case}: EPS {p / b['shares']:.2f}, ROA {p / b['assets']:.2%}, on capital {p / b['capital']:.1%}; value at 9% {f(.09):.2f}, "
                  f"10% {f(.10):.2f}, 10.5% {f(.105):.2f}, 11% {f(.11):.2f}; without the bond income {f(.10, 0):.2f}; "
                  f"return at ${b['price']} {yearly_return(b['price'], f):.1%}")
        a, l = SET_ASIDE[name]
        print(f"{name} set aside 2008-25: {sum(a) / sum(l):.3%} weighted, {sum(x / y for x, y in zip(a, l)) / len(a):.3%} simple average")
    cap = 44.42 * 14.08 + 131
    f = lambda r: value(8.15 * 14.08, 14.08, cap, .04, .035, .03, r, 171.5 / 6, 8, .5, .2)
    print(f"CHCO on its study's inputs: 9% {f(.09):.2f}, 10% {f(.10):.2f}, 10.5% {f(.105):.2f}, 11% {f(.11):.2f}; return at $123.50 "
          f"{yearly_return(123.5, f):.1%}")
