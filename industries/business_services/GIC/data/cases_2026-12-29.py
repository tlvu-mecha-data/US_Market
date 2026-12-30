"""Global Industrial (GIC): three cases for the value of a share, 2026-12-29. USD millions.

Year 1 is the twelve months after Sep 30, 2026. The start is the last four quarters without tariff refunds
(sales 1,472, operating profit 99.1). Operating profit is after stock pay and after rent, so leases are not taken off again.
Facts are in research.md; everything after Sep 30, 2026 is ours.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX = 0.10, 0.26
SALES_0, OP_0 = 1472.0, 99.1    # reported 122.2 less 23.1 of tariff refunds in cost of sales
SHARES = 38.2 + 0.3             # Oct 30, 2026 count + options and unvested stock [Inference]
PRICE = 45.96

CASH = 119.2 - 38.2 - 30.0      # Sep 30, less the $1.00 special paid in November, less money the business needs [Guess]
WORKING_CAPITAL = 0.18          # bills owed to it plus stock less bills it owes: 14.5% of sales now; each new sales dollar since 2019 took ~25 cents, Indoff included
AMORTIZATION = 3.0              # yearly charge for Indoff's customer lists, not cash, ends about 2033

CASES = {
    # weak: a downturn in year 2 (sales fell 17% in 2009, 2% in core 2023-24), then slow growth; Uline, Amazon and Zoro hold margin near 2024's 6.1%
    "weak": dict(w=0.25, g=0.025, growth=(.03, -.10, .02, .05, .04, .03, .03, .03, .03, .03),
                 margin=(.063, .035, .05, .06, .06, .06, .06, .06, .06, .06)),
    # base: grows with prices plus a little volume; margin = average of 2017-25, 7.3%
    "base": dict(w=0.50, g=0.03, growth=(.06, .055, .05, .05, .045, .045, .04, .04, .035, .035),
                 margin=(.071, .073, .073, .073, .073, .073, .073, .073, .073, .073)),
    # good: new sales teams keep winning bigger accounts; margin gets back to 2022's 9.0% without 2022's cheap stock
    "good": dict(w=0.25, g=0.03, growth=(.08, .08, .075, .07, .065, .06, .055, .05, .045, .04),
                 margin=(.075, .08, .084, .087, .09, .09, .09, .09, .09, .09)),
}


def value(c, rate=RATE, margin_up=0.0, wc=WORKING_CAPITAL):
    s, pv, rows = SALES_0, 0.0, []
    for i, (gr, m) in enumerate(zip(c["growth"], c["margin"]), 1):
        new = s * (1 + gr)
        profit = new * (m + margin_up) * (1 - TAX)
        cash = profit - wc * (new - s) + (AMORTIZATION if i <= 7 else 0)
        pv += cash / (1 + rate) ** i
        rows.append((i, new, new * (m + margin_up), profit, cash))
        s = new
    g = c["g"]
    steady = rows[-1][3] * (1 + g) - wc * s * g
    pv += steady / (rate - g) / (1 + rate) ** len(rows)
    return (pv + CASH) / SHARES, pv, rows


def weighted(**k):
    return sum(c["w"] * value(c, **k)[0] for c in CASES.values())


def buyer_return(c, price):
    lo, hi = c["g"] + .005, .6
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(c, mid)[0] > price else (lo, mid)
    return lo


def main():
    print(f"Cash counted {CASH:.1f} = ${CASH / SHARES:.2f} a share; shares {SHARES:.2f}M")
    print(f"Normal profit: sales {SALES_0:.0f} x 7.3% x {1 - TAX:.2f} = {SALES_0 * .073 * (1 - TAX):.1f} = ${SALES_0 * .073 * (1 - TAX) / SHARES:.2f} a share")
    for name, c in CASES.items():
        v, pv, rows = value(c)
        print(f"\n{name} ({c['w']:.0%}): ${v:.2f} a share; business {pv:.0f}; at 8/9/11% " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.08, .09, .11))
              + f"; return at ${PRICE} {buyer_return(c, PRICE):.1%}; one margin point ${value(c, margin_up=.01)[0] - v:.2f}")
        for y, s, op, p, cash in rows:
            print(f"  year {y}: sales {s:6.0f}  operating profit {op:5.1f}  after tax {p:5.1f}  cash {cash:5.1f}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 25% off ${f * .75:.2f}; 30% ${f * .7:.2f}; 35% ${f * .65:.2f}")
    print("Weighted at 8/9/11%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.08, .09, .11)))
    print(f"If growth needed no money: ${weighted(wc=0):.2f}; working capital at 25 cents: ${weighted(wc=.25):.2f}")
    print(f"Weighted, one margin point: ${weighted(margin_up=.01) - f:.2f}")
    b = CASES["base"]
    for m in (.061, .067, .08, .09):
        print(f"Base at a steady {m:.1%}: ${value(b, margin_up=m - .073)[0]:.2f}")
    _, _, r = value(b)
    for pe in (14, 16, 18):
        v5 = sum(x[4] / 1.1 ** x[0] for x in r[:5]) + r[4][3] * pe / 1.1 ** 5
        print(f"Base five years, then sold at {pe}x profit: ${(v5 + CASH) / SHARES:.2f}")
    rate = next(m / 1000 for m in range(60, 200) if value(b, margin_up=m / 1000 - .073)[0] >= PRICE)
    print(f"Margin the base case needs to be worth ${PRICE}: {rate:.1%}")


if __name__ == "__main__":
    main()
