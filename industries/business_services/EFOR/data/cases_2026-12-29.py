"""Everforth (EFOR): three cases for the value of a share, 2026-12-29. USD millions. Calendar years.

"Profit" here is operating profit after stock pay and normal yearly deal costs, but before the write-off of purchased
customer lists (a bookkeeping charge for money already spent). Facts are in research.md; everything after 2026 is ours.
Growth is own growth: no purchases are assumed, so none are paid for either. Rent is inside costs, so leases are left out.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX, SHARES = 0.10, 0.29, 41.1
NET_DEBT = 1200          # [Guess] year-end 2026: 1,399 of loans and notes less 147.5 cash on Sep 30, less ~50 of Q4 free cash
OPERATING_CASH = 60      # 1.5% of sales
WORKING_CAPITAL = 0.15   # unpaid bills less payables, per $ of sales growth
SALES_2026 = 4005        # 3,987 for the year (Q4 at the middle of the guide) + Quinnox for the months not owned

# Tax saved by writing off old purchases for tax. The company gives about 9.6 a quarter for goodwill and brand names; we add ~10 a year
# for customer lists. US law spreads each purchase over 15 years, so it fades: Apex 2012, Creative Circle 2015, ECS 2018 ... [Guess on the fade]
TAX_SAVING = [47, 43, 41, 34, 29, 25, 21, 16, 13, 12, 11, 10, 9, 5, 2]

CASES = {   # own sales growth, profit margin, one-off plan costs on top, growth after 2031
    "weak": dict(w=0.35, growth=[-.04, -.05, -.01, .01, .015], margin=[.062, .052, .055, .057, .058], plan=[25, 20, 5, 0, 0], g=0.015),
    "base": dict(w=0.45, growth=[0, .015, .02, .025, .025], margin=[.071, .073, .075, .076, .076], plan=[20, 10, 0, 0, 0], g=0.025),
    "good": dict(w=0.20, growth=[.015, .03, .04, .04, .035], margin=[.076, .085, .092, .095, .095], plan=[20, 10, 0, 0, 0], g=0.03),
}


def value(c, rate=RATE, tax_saving=True, margin_up=0.0, net_debt=NET_DEBT):
    sales, pv, rows = SALES_2026, 0.0, []
    for i in range(5):
        new = sales * (1 + c["growth"][i])
        op = new * (c["margin"][i] + margin_up)
        profit = (op - c["plan"][i]) * (1 - TAX)                     # equipment is taken as equal to wear, ~1.1% of sales
        cash = profit - WORKING_CAPITAL * (new - sales)
        pv += cash / (1 + rate) ** (i + 1)
        rows.append((2027 + i, new, op, profit, cash))
        sales = new
    steady = rows[-1][3] - WORKING_CAPITAL * sales * c["g"] / (1 + c["g"])
    end = steady * (1 + c["g"]) / (rate - c["g"]) / (1 + rate) ** 5
    saving = sum(t / (1 + rate) ** (i + 1) for i, t in enumerate(TAX_SAVING)) if tax_saving else 0
    ev = pv + end + saving
    return (ev - net_debt - OPERATING_CASH) / SHARES, ev, saving, rows


def weighted(**k):
    return sum(c["w"] * max(value(c, **k)[0], 0) for c in CASES.values())


def buyer_return(c, price):
    lo, hi = 0.0, 0.6                                                # rate at which the case is worth the price (whole firm)
    lo = c["g"] + 0.005
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(c, mid)[0] > price else (lo, mid)
    return lo


def main():
    for name, c in CASES.items():
        v, ev, saving, rows = value(c)
        print(f"\n{name} ({c['w']:.0%}): ${v:.2f} a share, business worth {ev:,.0f} of which tax saving {saving:.0f}")
        for y, s, op, p, cash in rows:
            print(f"  {y}: sales {s:6,.0f}  profit {op:4.0f} ({op/s:.1%})  after tax {p:4.0f}  cash {cash:4.0f}")
        print("   at 9/11/12%: " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.09, .11, .12)), f"| one margin point = ${value(c, margin_up=.01)[0]-v:.2f}",
              f"| whole-firm return at $37.33: {buyer_return(c, 37.33):.1%}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f*.7:.2f}; 35% ${f*.65:.2f}; 40% ${f*.6:.2f}")
    print("Weighted at 9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.09, .11, .12)))
    print(f"Without the tax saving ${weighted(tax_saving=False):.2f}; margin +/-1 point ${weighted(margin_up=.01):.2f} / ${weighted(margin_up=-.01):.2f}")
    print(f"If the company's 2028 target is met and lasts (about 10% after stock pay): "
          f"${value(dict(CASES['good'], margin=[.076, .09, .10, .10, .10]))[0]:.2f}")


if __name__ == "__main__":
    main()
