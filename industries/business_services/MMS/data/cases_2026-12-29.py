"""Maximus (MMS): three cases for the value of a share, 2026-12-29. USD millions. Fiscal years end in September.

"Profit" is operating profit after stock pay, before the write-off of purchased customer lists (bookkeeping for money already spent).
Facts are in research.md; the split by line of work and everything after fiscal 2026 is ours. Growth is own growth: no further purchases.
Rent is inside costs, so leases are left out. Run: python3 cases_2026-12-29.py
"""
RATE, TAX, SHARES = 0.10, 0.25, 53.0   # shares: 52.5 outstanding on Nov 12, 2026 plus ~0.5 of unvested stock

NET_DEBT = {
    "loans, Sep 30, 2026 (face value)": 1614.6,
    "borrowed for Agile Defense, Nov 18": 662,
    "Agile extra payment, half of the 50 limit [Guess]": 25,
    "unpaid bills sold to a bank, average (10 of yearly cost / ~5.5%) [Inference]": 180,
    "data breach claims [Guess]": 50,
    "cash needed to run the business (cash was 65 at the end of 2023)": 65,
    "cash, Sep 30, 2026": -280,
    "late bills now paid, back to ~70 days of sales [Inference; 330 was in by Nov 13]": -320,
}
WORKING_CAPITAL = 0.15   # per $ of sales growth: bills outstanding less what it owes
EXTRA_CAPEX = 15         # equipment and software averaged ~1.35% of sales in 2021-26, depreciation runs at ~1.0%
ONE_OFFS = 10            # deal, breach, disposal and write-off costs averaged ~20 a year in 2021-26, less the 10 cost of selling bills (counted as debt)
# Tax saved because some purchases can be written off for tax: Attain to 2036 [Fact], GDIT centers to 2033 [Guess], Agile to 2041 [company: a "step-up"].
# The largest one, VES, can't be [Fact: 10-K 2021, note 6].
TAX_SAVING = [25] * 7 + [18] * 2 + [11] * 6

LINES = ("VA exams", "other federal", "Agile Defense", "state programs", "outside US")
CASES = {   # sales and profit margin by line for 2027..2031, growth after that
    "weak": dict(w=0.30, g=0.015, sales=[
        (980, 700, 560, 560, 570), (1850, 1813, 1777, 1741, 1706), (450, 465, 480, 490, 500), (1766, 1784, 1784, 1748, 1748), (585,) * 5],
        margin=[(.22, .15, .12, .12, .12), (.11, .105, .10, .095, .095), (.115, .105, .105, .105, .105), (.095, .09, .088, .085, .085), (0,) * 5]),
    "base": dict(w=0.50, g=0.025, sales=[
        (980, 950, 950, 970, 990), (1850, 1878, 1906, 1935, 1964), (450, 480, 510, 540, 565), (1766, 1819, 1855, 1892, 1930), (585, 597, 609, 621, 633)],
        margin=[(.22, .18, .17, .17, .17), (.11, .107, .105, .105, .105), (.115,) * 5, (.10, .103, .103, .103, .103), (.02, .025, .025, .025, .025)]),
    "good": dict(w=0.20, g=0.03, sales=[
        (980, 1000, 1040, 1070, 1100), (1850, 1906, 1963, 2022, 2082), (450, 490, 535, 583, 635), (1766, 1854, 1928, 2005, 2065), (585, 603, 621, 639, 658)],
        margin=[(.22, .20, .20, .20, .20), (.11, .115, .115, .115, .115), (.12, .125, .125, .125, .125), (.10, .11, .115, .115, .115), (.02, .03, .04, .04, .04)]),
}
SALES_2026 = 5231 - 75 + 450   # without the VA bonus payments, with a full year of Agile


def value(c, rate=RATE, tax_saving=True, margin_up=0.0, va_margin_up=0.0):
    prev, pv, rows = SALES_2026, 0.0, []
    for i in range(5):
        s = [line[i] for line in c["sales"]]
        op = sum(x * m[i] for x, m in zip(s, c["margin"])) + sum(s) * margin_up + s[0] * va_margin_up * (i > 0)
        s = sum(s)
        profit = (op - ONE_OFFS) * (1 - TAX)
        cash = profit - EXTRA_CAPEX - WORKING_CAPITAL * (s - prev)
        pv += cash / (1 + rate) ** (i + 1)
        rows.append((2027 + i, s, op, profit, cash))
        prev = s
    g = c["g"]
    steady = rows[-1][3] * (1 + g) - EXTRA_CAPEX - WORKING_CAPITAL * prev * g
    pv += steady / (rate - g) / (1 + rate) ** 5
    saving = sum(t / (1 + rate) ** (i + 1) for i, t in enumerate(TAX_SAVING)) if tax_saving else 0
    ev = pv + saving
    return (ev - sum(NET_DEBT.values())) / SHARES, ev, saving, rows


def weighted(**k):
    return sum(c["w"] * max(value(c, **k)[0], 0) for c in CASES.values())


def buyer_return(c, price):
    lo, hi = c["g"] + 0.005, 0.6
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(c, mid)[0] > price else (lo, mid)
    return lo


def main():
    print(f"Net debt used: {sum(NET_DEBT.values()):,.0f} = ${sum(NET_DEBT.values()) / SHARES:.2f} a share")
    for name, c in CASES.items():
        v, ev, saving, rows = value(c)
        print(f"\n{name} ({c['w']:.0%}): ${v:.2f} a share, business worth {ev:,.0f} of which tax saving {saving:.0f}")
        for y, s, op, p, cash in rows:
            print(f"  {y}: sales {s:6,.0f}  profit {op:4.0f} ({op / s:.1%})  after tax {p:4.0f}  cash {cash:4.0f}")
        print("   at 9/11/12%: " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.09, .11, .12)),
              f"| one margin point, whole firm = ${value(c, margin_up=.01)[0] - v:.2f}, five points on VA exams = ${value(c, va_margin_up=.05)[0] - v:.2f}",
              f"| whole-firm return at $60.75: {buyer_return(c, 60.75):.1%}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f * .7:.2f}; 35% ${f * .65:.2f}; 40% ${f * .6:.2f}")
    print("Weighted at 9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.09, .11, .12)))
    print(f"Without the tax saving ${weighted(tax_saving=False):.2f}; margin +/-1 point ${weighted(margin_up=.01):.2f} / ${weighted(margin_up=-.01):.2f}")
    flat = dict(CASES["base"], margin=[(.22,) * 5] + CASES["base"]["margin"][1:], sales=[(980, 990, 1000, 1010, 1020)] + CASES["base"]["sales"][1:])
    print(f"Base case if the VA rebid changes nothing: ${value(flat)[0]:.2f}")
    lost = dict(CASES["base"], sales=[(980, 200, 0, 0, 0)] + CASES["base"]["sales"][1:])
    print(f"Base case if VA exams are lost altogether: ${value(lost)[0]:.2f}")


if __name__ == "__main__":
    main()
