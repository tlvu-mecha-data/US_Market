"""BKNG: normal profit, weak, base and good cases, bridge from the old price, sensitivity, ten-year sums (USD millions, 2026-12-29).

Same formulas as tools/valuation.py; run: python3 cases.py
All per-share figures use shares after the 25-for-1 split of April 2, 2026. Operating profit already has stock pay deducted.
Interest earned on cash (most of it customers' money) is left out; debt is taken off at face value.
"""
PRICE, SHARES = 151.58, 747.0      # Dec 28, 2026 close; 743.7M out on Oct 26, 2026 + about 3M dilution
TAX = 0.22                         # 22.1% in 9 months 2026, 20.9% in 2025
DEBT = 20219.0                     # face value, Sep 30, 2026 (books: 1,987 + 18,074)
CASH, STAKES = 15814.0, 435.0      # Sep 30, 2026
CUSTOMERS = 6450.0                 # deferred merchant bookings: paid by guests, mostly owed to hotels
FINES = 1000.0 + 469.0             # FTC matter at Priceline and the Spanish fine: booked, not paid
NETDEBT = DEBT + FINES + CUSTOMERS - CASH - STAKES

# last 12 months to Sep 30, 2026 = 2025 + 9M 2026 - 9M 2025
TTM_REV = 26917 + 22677 - 20568                     # without the 900 taken off sales for the FTC matter
TTM_OP = 8825 + 7189 - 6795
TTM_CLEAN = TTM_OP + 1000 + (205 + 78 - 175) - 89   # + FTC, + transformation costs, - lawsuit gain
SALES, MARGIN, LEGAL = 28500.0, 0.35, 250.0         # sales at a euro of about 1.12; yearly fines and back taxes
DA, CAPEX = 570.0, 380.0


def dcf(oe, g1, g2, gt, r=0.10):
    pv = 0.0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10


def ev_ret(oe, g1, pay, ex, h, n=5):
    pv = 0.0
    for t in range(1, n + 1):
        oe *= 1 + g1
        pv += oe * pay / (1 + h) ** t
    return pv + oe * ex / (1 + h) ** n


def owner(sales=SALES, margin=MARGIN, tax=TAX, legal=LEGAL):
    return (sales * margin - legal) * (1 - tax) + DA - CAPEX


def case(sales=SALES, margin=MARGIN, legal=LEGAL, tax=TAX, g=0.065, g2=0.045, gt=0.03, ex=15.0, nd=NETDEBT, pay=0.90,
         oe=None, shares=SHARES, price=PRICE, mos=0.30):
    oe = oe if oe is not None else owner(sales, margin, tax, legal)
    value = (dcf(oe, g, g2, gt) - nd) / shares
    p20 = (ev_ret(oe, g, pay, ex, 0.20) - nd) / shares
    ev = price * shares + nd
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(oe=oe, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), irr=lo * 100, ev_oe=ev / oe)


WEAK = dict(sales=27500, margin=0.28, g=0.01, g2=0.01, gt=0.01, ex=9, nd=NETDEBT + 3000)
GOOD = dict(sales=29000, margin=0.37, g=0.085, g2=0.055, gt=0.03, ex=18)

if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:58s}", "  ".join(f"{a} {b:8.2f}" for a, b in case(**k).items()))
    print(f"last 12 months: sales {TTM_REV}, op profit as reported {TTM_OP}, clean {TTM_CLEAN} = {TTM_CLEAN / TTM_REV:.1%}")
    print(f"net debt used {NETDEBT:.0f} = {NETDEBT / SHARES:.2f} a share; owner cash {owner():.0f} = {owner() / SHARES:.2f} a share before interest\n")
    show("weak: 28% margin, 1% growth, 9x, $3B hotel claims", **WEAK)
    show("BASE: 28,500, 35%, 6.5% then 4.5%, 15x")
    show("good: 29,000, 37%, 8.5% then 5.5%, 18x", **GOOD)

    print("\nbridge (one change at a time)")
    k = dict(oe=7100.0, g=0.08, g2=0.055, gt=0.03, ex=17.0, nd=20061.0 - 9814.0, shares=750.0)
    prev = case(**k)["buy"]
    print(f"  {'old look':50s} buy {prev:7.2f}")
    for n, ch in (("owner cash 7,100 -> fresh", dict(oe=owner())), ("customers' cash, unpaid fines, face-value debt", dict(nd=NETDEBT)),
                  ("shares 750 -> 747", dict(shares=SHARES)), ("growth 8/5.5 -> 6.5/4.5", dict(g=0.065, g2=0.045)), ("exit 17x -> 15x", dict(ex=15.0))):
        k.update(ch)
        c = case(**k)["buy"]
        print(f"  {n:50s} buy {c:7.2f}  {c - prev:+7.2f}")
        prev = c

    print("\nif only this changes")
    for m in (0.28, 0.30, 0.32, 0.37):
        show(f"margin {m:.0%}", margin=m)
    show("growth 0", g=0, g2=0, gt=0)
    show("growth 4% then 3%", g=.04, g2=.03)
    show("growth 8% then 5.5% (company goal)", g=.08, g2=.055)
    show("exit 11x", ex=11)
    show("exit 13x", ex=13)
    show("exit 17x", ex=17)
    show("tax 26% (Innovation Box shrinks)", tax=.26)
    show("tax 31% (Innovation Box gone)", tax=.31)
    show("marketing +2 points of sales", margin=.33)
    show("no yearly fines", legal=0)
    show("$1B more fines or damages", nd=NETDEBT + 1000)
    show("$3B more", nd=NETDEBT + 3000)
    show("sales 29,026 (no euro haircut)", sales=TTM_REV)
    show("wrong: all cash counted", nd=DEBT - CASH - STAKES)
    show("wrong: stock pay added back (+590)", margin=MARGIN + 590 / SALES)
    show("wrong: interest on cash as profit (+807)", margin=MARGIN + 807 / SALES)
    show("wrong: reported last 12 months, fines in", oe=TTM_OP * (1 - TAX) + DA - CAPEX)
    show("today's multiple holds at sale", ex=case()["ev_oe"])
    k1 = ev_ret(1.0, 0.065, 0.90, 15.0, 0.20)
    need = (PRICE * SHARES + NETDEBT) / k1
    print(f"\nowner cash needed for 20% a year at {PRICE}: {need:.0f} against {owner():.0f}; op margin {((need - DA + CAPEX) / (1 - TAX) + LEGAL) / SALES:.0%}")
    print(f"EV {PRICE * SHARES + NETDEBT:.0f}; 15x owner cash = {15 * owner() / 10691:.1f}x last-12-month adjusted EBITDA (about 10,691)")

    print("\nten years (post-split shares)")
    yr = list(range(2015, 2026))
    ni = [2551, 2135, 2341, 3998, 4865, 59, 1165, 3058, 4289, 5882, 5404]
    cfo = [3102, 3984, 4662, 5338, 4865, 85, 2820, 6554, 7344, 8323, 9409]
    cap = [174, 268, 288, 442, 368, 286, 304, 368, 345, 429, 322]
    sbc = [247, 250, 261, 317, 308, 233, 370, 404, 530, 599, 613]
    acq = [140, 8, 553, 273, 9, 0, 1185, 0, 0, 0, 0]
    bb = [3089, 1014, 1828, 5971, 8187, 1303, 163, 6621, 10377, 6509, 6438]
    div = [0] * 9 + [1174, 1248]
    for n, x in dict(net_income=ni, cash_from_ops=cfo, capex=cap, stock_pay=sbc, companies_bought=acq, buybacks=bb, dividends=div).items():
        print(f"  {n:18s} {sum(x):7d}")
    fcf = sum(cfo) - sum(cap) - sum(sbc)
    print(f"  free after stock pay {fcf} = {fcf / sum(ni):.0%} of net income; paid out {(sum(bb) + sum(div)) / sum(ni):.0%} of net income, {(sum(bb) + sum(div)) / fcf:.0%} of free cash")
    prog = {2015: (2468.259 + 5.813, 3007), 2016: (635.877, 861.5), 2017: (968.521, 1744), 2018: (3020.561, 5850), 2019: (4358, 8002),
            2020: (601, 1122), 2022: (3320, 6526), 2023: (3660, 10249), 2024: (1581, 6104), 2025: (1191, 5906)}
    ts = tc = 0
    for y, (s, c) in prog.items():
        s = s * 25 / 1000
        ts, tc = ts + s, tc + c
        print(f"  {y}: {s:6.1f}M shares, ${c / s:7.2f}, ${c:,.0f}M")
    ts, tc = ts + 54, tc + 9570
    print(f"  9M 2026:  54.0M shares, ${9570 / 54:7.2f}, $9,570M\n  total {ts:.0f}M shares for ${tc:,.0f}M = ${tc / ts:.2f} average")
    late_s, late_c = 1191 * .025 + 54, 5906 + 9570
    intr = (1617 + 864 - 1368) - (921 + 609 - 723)
    eq = owner() - intr * (1 - TAX)
    print(f"  owner cash after net interest {intr}: {eq:.0f} = {eq / SHARES:.2f} a share; on the 2025-26 price of {late_c / late_s:.2f}: {eq / SHARES / (late_c / late_s):.1%}; "
          f"on the all-years average: {eq / SHARES / (tc / ts):.1%}; at {PRICE}: {eq / SHARES / PRICE:.1%}")
    from math import log
    for y, op, sh in ((2015, 3259, 51.593 * 25), (2019, 5345, 43.509 * 25)):
        a, b = log(TTM_CLEAN / op), log(sh / SHARES)
        yrs = 2026.75 - (y + 1)
        print(f"  op profit since {y}: {op} -> {TTM_CLEAN} ({(TTM_CLEAN / op) ** (1 / (yrs)) - 1:.1%}/yr); a share {op / sh:.2f} -> {TTM_CLEAN / SHARES:.2f}; "
              f"shares {sh:.0f}M -> {SHARES:.0f}M ({SHARES / sh - 1:.0%}); buybacks made {b / (a + b):.0%} of the rise a share")
    eqs = [8567, 8795, 9820, 11261, 8785, 5933, 4893, 6178, 2782]
    print("  ROE on start equity:", {y: f"{ni[i] / eqs[i]:.1%}" for i, y in enumerate(range(2015, 2024))})
    # return on the money the business uses
    nopat = 9409 * .79
    print(f"  2025 clean op profit after tax {nopat:.0f}: on goodwill, intangibles, equipment, leases at the start of 2025 {2799 + 1382 + 832 + 559} = {nopat / 5572:.0%}; "
          f"on equity with all buybacks added back {-4020 + 47877} = {nopat / 43857:.0%}")
    print(f"  net operating money Sep 2026: equity -10,407 + debt 20,061 - cash 15,814 - stakes 435 = {-10407 + 20061 - 15814 - 435}")
    old, new = 3073 * .81, nopat
    kept = sum(ni) - sum(div)
    print(f"  kept 2015-25 if buybacks count as kept: {kept}; profit after tax {old:.0f} -> {new:.0f}: {(new - old) / kept:.2f} per $1")
    eps = [49.45, 42.65, 46.86, 83.26, 111.82, 1.44, 28.17, 76.35, 117.40, 172.69, 165.57]
    dps = 35 + 38.4
    ps0, ps1 = old / (53.023 * 25), new / (32.639 * 25)
    print(f"  a share: kept {(sum(eps) - dps) / 25:.2f}, clean profit {ps0:.2f} -> {ps1:.2f}: {(ps1 - ps0) / ((sum(eps) - dps) / 25):.2f} per $1")
    gb = dict(zip([2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025], [55528, 68087, 81225, 92731, 96443, 35395, 76586, 121253, 150627, 165580, 186107]))
    rn = [432.3, 556.6, 673.1, 760, 845, 355, 591, 896, 1049, 1144, 1235]
    mk = [2797 + 215, 3479 + 296, 4142 + 392, 4956, 4967, 2179, 3801, 5993, 6773, 7278, 8186]
    rv = [9224, 10743, 12681, 14527, 15066, 6796, 10958, 17090, 21365, 23739, 26917]
    cost = [632, 428, 251, 0, 0, 0, 0, 0, 0, 0, 0]
    op = [3259, 2906 + 941, 4538, 5341, 5345, 580, 2496 + 13, 5102 - 199, 6793, 7555 + 34 + 337 - 78 + 77, 9409]
    for i, y in enumerate(gb):
        r = rv[i] - cost[i]
        print(f"  {y} GB {gb[y]:7d} cut {r / gb[y]:.1%} mkt/GB {mk[i] / gb[y]:.1%} mkt/rev {mk[i] / r:.1%} GB a night {gb[y] / rn[i]:.0f} clean op {op[i]} {op[i] / r:.1%}")
