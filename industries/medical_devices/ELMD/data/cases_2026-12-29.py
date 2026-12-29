"""Electromed (ELMD): three cases for the value of a share, 2026-12-29. USD millions. Company years end in June.

Year 1 is the twelve months after Sep 30, 2026; the start is the last four quarters (sales 75.6, operating profit 14.7).
Operating profit is after stock pay. No debt. Facts are in research.md; everything after Sep 30, 2026 is ours.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX = 0.10, 0.255      # tax: 21.3% last year with research credits, 26.7% the year before
SALES_0, OP_0 = 75.57, 14.70
SHARES = 8.174 + 0.30 + 0.09  # Nov 3, 2026 count + options (544,000 at about $11, treasury method) + unvested stock

CASH = 15.875 - 1.70 - 4.0    # Sep 30, less ~62,600 shares bought in October [Inference], less money the business needs [Guess]
WORKING_CAPITAL = 0.33        # receivables, stock and other bills less what it owes, per $ of sales: 0.33-0.36 in fiscal 2023-26
EXTRA_CAPEX = 0.3             # equipment and demo vests above the yearly charge for wear

CASES = {
    # weak: Medicare pays 15% less from year 2 and asks for approval first; insurers follow partly; orders slow
    "weak": dict(w=0.25, g=0.02, growth=(.06, -.06, .02, .03, .03, .03, .03, .03, .03, .03),
                 margin=(.165, .105, .10, .105, .11, .11, .11, .11, .11, .11)),
    # base: holds its share of a market growing ~7-8% for some years; margin = last year's 18.8% less ~1 point of new CEO awards
    "base": dict(w=0.50, g=0.03, growth=(.10, .09, .08, .08, .07, .06, .06, .05, .05, .04),
                 margin=(.18,) * 10),
    # good: more reps at today's sales per rep, more of the undiagnosed found, no change in what Medicare pays
    "good": dict(w=0.25, g=0.03, growth=(.12, .12, .11, .10, .09, .08, .07, .06, .05, .05),
                 margin=(.19, .20, .205, .21, .215, .215, .215, .215, .215, .215)),
}


def value(c, rate=RATE, margin_up=0.0, wc=WORKING_CAPITAL):
    s, pv, rows = SALES_0, 0.0, []
    for i, (gr, m) in enumerate(zip(c["growth"], c["margin"]), 1):
        new = s * (1 + gr)
        profit = new * (m + margin_up) * (1 - TAX)
        cash = profit - wc * (new - s) - EXTRA_CAPEX
        pv += cash / (1 + rate) ** i
        rows.append((i, new, new * (m + margin_up), profit, cash))
        s = new
    g = c["g"]
    steady = rows[-1][3] * (1 + g) - wc * s * g - EXTRA_CAPEX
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
    for name, c in CASES.items():
        v, pv, rows = value(c)
        print(f"\n{name} ({c['w']:.0%}): ${v:.2f} a share; business {pv:.0f}; at 9/11/12% " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.09, .11, .12))
              + f"; return at $24.79 {buyer_return(c, 24.79):.1%}; one margin point ${value(c, margin_up=.01)[0] - v:.2f}")
        for y, s, op, p, cash in rows:
            print(f"  year {y}: sales {s:5.1f}  operating profit {op:4.1f}  after tax {p:4.1f}  cash {cash:4.1f}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f * .7:.2f}; 35% ${f * .65:.2f}; 40% ${f * .6:.2f}")
    print("Weighted at 9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.09, .11, .12)))
    print(f"If growth needed no money: ${weighted(wc=0):.2f}")
    b = CASES["base"]
    print(f"Base with no Medicare change but five-year average margin of 12.9%: ${value(b, margin_up=.129 - .18)[0]:.2f}")
    medicare = 0.48 * 66.6 / 73.8 * SALES_0   # Medicare and its supplements: 48% of home sales
    for cut in (.10, .25):
        lost = medicare * cut
        print(f"Medicare pays {cut:.0%} less: profit -{lost:.1f} = {lost / OP_0:.0%} of the last year's; base value ${value(b, margin_up=-lost / SALES_0)[0]:.2f}")
    home = 66.6 / 73.8 * SALES_0
    print(f"Every payer 10% less: profit -{home * .1:.1f} = {home * .1 / OP_0:.0%}; base value ${value(b, margin_up=-home * .1 / SALES_0)[0]:.2f}")


if __name__ == "__main__":
    main()
