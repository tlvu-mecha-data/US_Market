"""iRadimed (IRMD): three cases for the value of a share, 2026-12-29. USD millions, calendar years.

Year 1 is 2027. Sales are built line by line, because the pump swap does not last and the rest does.
Operating profit is after stock pay. No debt. Facts are in research.md; everything after Sep 30, 2026 is ours.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX = 0.10, 0.245       # tax 24.9% in Q3 2026, guide 24-25%
SHARES = 12.788 + 0.09        # Oct 30, 2026 count + unvested stock (Q3 2026 diluted 12.876)

# 2026, estimated: nine months reported + Q4 at the middle of the company's guide ($25.0-26.5m)
BASE26 = dict(pumps=34.3, monitors=28.8, disposables=19.6, service=7.4, detectors=2.3)
SALES_0, OPEX_0 = sum(BASE26.values()), 39.5   # nine months 28.7 + ~10.8 in Q4
OP_0 = 30.6                                    # nine months 21.8 + ~8.8 in Q4

# cash: 63.3 on Sep 30 + ~6.5 free cash in Q4 - 2.6 November dividend - 12.8 special dividend (went ex on Dec 28)
CASH_TOTAL = 63.3 + 6.5 - 2.6 - 12.8
CASH_NEEDED = 5.0             # [Guess] kept to run the business
WORKING_CAPITAL = 0.25        # bills, stock and prepaid less what it owes, per $ of new sales: 0.27 in 2022-25
NEXT_CEO = 2.5                # [Guess] from 2029: the founder takes $0.8m a year and no shares; a hired chief would cost more
EXTRA_CAPEX = 1.0             # equipment and product software above the yearly charge for wear

# pumps in $m; the other lines as growth a year, 2027-2036
CASES = {
    # weak: a stop or recall in 2028 as in 2014, hospitals buy fewer four-pump stacks, then an after-the-rush drop as in 2017
    "weak": dict(w=0.25, g=0.025, gross=0.75, pumps=(44, 35, 39, 38, 34, 33, 34, 35, 36, 37),
                 monitors=(.04, .02, .03, .03, .03, .03, .03, .03, .03, .03),
                 disposables=(.09, .04, .05, .05, .05, .04, .04, .04, .04, .04), opex=(.07, .03, .03, .03, .03, .03, .03, .03, .03, .03)),
    # base: ~2,100-2,300 pump channels a year at ~$25,000; the rush fades in 2031-33, then the 2027 pumps come up for replacement
    "base": dict(w=0.50, g=0.035, gross=0.77, pumps=(46, 53, 57, 59, 57, 54, 53, 56, 60, 63),
                 monitors=(.07, .07, .08, .07, .06, .05, .05, .04, .04, .04),
                 disposables=(.13, .13, .11, .10, .09, .08, .07, .06, .05, .05), opex=(.08, .065, .06, .055, .05, .045, .045, .045, .045, .045)),
    # good: four-pump stacks become normal, intensive care and Europe open up, the 2028 monitor takes more from Philips
    "good": dict(w=0.25, g=0.04, gross=0.785, pumps=(49, 60, 69, 75, 78, 80, 84, 90, 96, 102),
                 monitors=(.09, .10, .12, .11, .09, .08, .07, .06, .06, .05),
                 disposables=(.16, .16, .14, .13, .12, .10, .09, .08, .07, .06), opex=(.09, .08, .075, .07, .065, .06, .06, .055, .055, .055)),
}


def project(c, margin_up=0.0):
    m, d, s, f, opex, last, rows = BASE26["monitors"], BASE26["disposables"], BASE26["service"], BASE26["detectors"], OPEX_0, SALES_0, []
    for i in range(10):
        m *= 1 + c["monitors"][i]
        d *= 1 + c["disposables"][i]
        s *= 1.06
        f *= 1.06
        opex *= 1 + c["opex"][i]
        sales = c["pumps"][i] + m + d + s + f
        op = sales * (c["gross"] + margin_up) - opex - (NEXT_CEO if i >= 2 else 0)
        profit = op * (1 - TAX)
        rows.append((2027 + i, c["pumps"][i], m, d, sales, op, profit, profit - WORKING_CAPITAL * (sales - last) - EXTRA_CAPEX))
        last = sales
    return rows


def cash_value(rate):
    """Spare cash is worth less than its face: it earns ~3% after tax and is assumed paid out evenly over five years."""
    spare = CASH_TOTAL - CASH_NEEDED
    return sum(spare / 5 * (1.03 / (1 + rate)) ** t for t in range(1, 6))


def value(c, rate=RATE, margin_up=0.0):
    rows, g = project(c, margin_up), c["g"]
    pv = sum(r[-1] / (1 + rate) ** i for i, r in enumerate(rows, 1))
    end = (rows[-1][6] * (1 + g) - WORKING_CAPITAL * rows[-1][4] * g - EXTRA_CAPEX) / (rate - g)
    return (pv + end / (1 + rate) ** 10 + cash_value(rate)) / SHARES


def weighted(**k):
    return sum(c["w"] * value(c, **k) for c in CASES.values())


def buyer_return(c, price):
    lo, hi = c["g"] + .005, .6
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(c, mid) > price else (lo, mid)
    return lo


def main():
    price = 87.63
    print(f"2026 estimate: sales {SALES_0:.1f}, operating profit {OP_0:.1f} ({OP_0 / SALES_0:.1%}), after tax {OP_0 * (1 - TAX):.1f} = ${OP_0 * (1 - TAX) / SHARES:.2f} a share")
    print(f"Cash {CASH_TOTAL:.1f}, spare {CASH_TOTAL - CASH_NEEDED:.1f}, counted {cash_value(RATE):.1f} = ${cash_value(RATE) / SHARES:.2f} a share; shares {SHARES:.2f}M")
    ev = price * SHARES - (CASH_TOTAL - CASH_NEEDED)
    print(f"Price of the business {ev:.0f} = {ev / (OP_0 * (1 - TAX)):.0f}x 2026 profit after tax")
    for name, c in CASES.items():
        rows = project(c)
        print(f"\n{name} ({c['w']:.0%}): ${value(c):.2f}; at 8/9/11% " + ", ".join(f"${value(c, r):.2f}" for r in (.08, .09, .11))
              + f"; return at ${price} {buyer_return(c, price):.1%}; one margin point ${value(c, margin_up=.01) - value(c):.2f}")
        for y, p, m, d, s, op, pr, cash in rows:
            print(f"  {y}: pumps {p:5.1f} monitors {m:5.1f} disposables {d:5.1f} sales {s:6.1f}  op {op:5.1f} ({op / s:.0%})  after tax {pr:5.1f}  cash {cash:5.1f}")
        print(f"  sales growth 2026-36: {(rows[-1][4] / SALES_0) ** .1 - 1:.1%} a year")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 25% off ${f * .75:.2f}; 30% ${f * .7:.2f}; 35% ${f * .65:.2f}")
    print("Weighted at 8/9/11%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.08, .09, .11)))
    n = OP_0 * (1 - TAX)
    lo, hi = 0.0, .5                       # growth for ten years, then 3.5%, that makes today's price fair at 10%
    for _ in range(60):
        mid = (lo + hi) / 2
        v = sum(n * (1 + mid) ** t / 1.1 ** t for t in range(1, 11)) + n * (1 + mid) ** 10 * 1.035 / .065 / 1.1 ** 10
        lo, hi = (mid, hi) if v < ev else (lo, mid)
    print(f"Growth in profit that makes ${price} fair at 10%: {lo:.1%} a year for ten years, then 3.5%")


if __name__ == "__main__":
    main()
