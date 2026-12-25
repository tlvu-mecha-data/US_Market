"""LULU: weak, base and good cases, bridge from the old price, sensitivity, ten-year sums (USD millions, 2026-12-25).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted. Interest on cash is left out because spare cash is counted.
"""
PRICE, SHARES = 96.18, 109.0
TAX = 0.305
CASH = 1160.0 - 131.3   # Nov 1, 2026, less buybacks Nov 1 to Dec 2 (those shares are already out of the count)


def usable(floor=500.0, share_of_floor=0.30, reset=175.0, footwear=23.0):
    """Cash owners can count: all cash, less the floor (30% of it counted), less the after-tax shortfall of the 2027 'reset year'
    against a normal year ($250M x 0.7) and the footwear exit."""
    return CASH - floor * (1 - share_of_floor) - reset - footwear


NET = usable()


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


def owner(sales=9600.0, margin=0.125, da=570.0, capex=620.0, cloud=30.0, tax=TAX):
    return sales * margin * (1 - tax) + da - capex - cloud


def case(sales=9600.0, margin=0.125, da=570.0, capex=620.0, cloud=30.0, g=0.025, gt=None, ex=12.0, net=None, pay=0.90, oe=None,
         shares=SHARES, price=PRICE, mos=0.40):
    net = NET if net is None else net
    oe = oe if oe is not None else owner(sales, margin, da, capex, cloud)
    gt = min(g, 0.025) if gt is None else gt
    value = (dcf(oe, g, g, gt) + net) / shares
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + net) / shares
    ev = price * shares - net
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(oe=oe, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), irr=lo * 100, ev_oe=ev / oe)


WEAK = dict(sales=8800, margin=0.08, da=540, capex=540, cloud=20, g=0.0, ex=9, net=usable(share_of_floor=0, reset=250))
GOOD = dict(sales=10300, margin=0.17, capex=660, g=0.045, ex=15, net=usable(floor=400, reset=100))

if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:56s}", "  ".join(f"{a} {b:8.2f}" for a, b in case(**k).items()))
    print(f"cash after buybacks {CASH:.0f}, usable {NET:.0f}, per share {NET / SHARES:.2f}; op profit base {9600 * .125:.0f}\n")
    show("weak: 8.8B sales, 8% margin, no growth, 9x", **WEAK)
    show("BASE: 9.6B, 12.5%, 2.5% growth, 12x")
    show("good: 10.3B, 17% margin, 4.5% growth, 15x", **GOOD)
    print("\nbridge (one change at a time)")
    old = dict(oe=850, net=760, g=None, ex=13, pay=0.85, shares=110.1)
    def oldcase(oe=850.0, net=760.0, ex=13.0, pay=0.85, shares=110.1, g=(0.04, 0.035, 0.03)):
        v = (dcf(oe, *g) + net) / shares
        p = (ev_ret(oe, g[0], pay, ex, 0.20) + net) / shares
        return v * 0.6, p, min(v * 0.6, p)
    p = lambda n, **k: print(f"{n:56s}", " ".join(f"{x:7.2f}" for x in oldcase(**k)))
    k = {}
    p("old look", **k)
    k["oe"] = 9600 * .125 * (1 - TAX); p("+ profit: 9.6B x 12.5% less 30.5% tax", **k)
    k["oe"] = owner(); p("+ spending above wear and tear, cloud software", **k)
    k["g"] = (0.025, 0.025, 0.025); p("+ growth 4/3.5/3 -> 2.5", **k)
    k["ex"] = 12.0; p("+ exit 13x -> 12x", **k)
    k["pay"] = 0.90; p("+ payout 85 -> 90", **k)
    k["net"] = NET; p("+ cash", **k)
    k["shares"] = SHARES; p("+ shares 110.1 -> 109.0", **k)
    print("\nif only this changes")
    for m in (0.08, 0.10, 0.14, 0.16, 0.18, 0.20):
        show(f"margin {m:.0%}", margin=m)
    show("sales 10.3B (this year)", sales=10300)
    show("sales 8.8B", sales=8800)
    show("growth 0", g=0.0)
    show("growth 4.5% for ten years, then 2.5%", g=0.045)
    show("exit 9x", ex=9)
    show("exit 15x", ex=15)
    show("capex 700", capex=700)
    show("capex = wear and tear, no cloud", capex=570, cloud=0)
    show("all cash counted, no reset year", net=1160)
    show("no cash counted", net=0)
    show("margin of safety 30%", mos=0.30)
    show("as reported: op 1,809 of 2025 basis, 19.9% of 11.1B", sales=11103, margin=0.199)
    show("tariff refunds counted as normal", margin=0.125 + 220 / 9600)
    lease = 2178.0
    print(f"\nleases as debt: add back 4.4% interest on {lease:.0f} = {lease * .044:.0f} before tax to profit, take {lease:.0f} off:",
          {a: round(b, 2) for a, b in case(oe=owner() + lease * .044 * (1 - TAX), net=NET - lease).items()})
    k1 = case(oe=1000, net=0)["p20"] * SHARES / 1000
    need = (PRICE * SHARES - NET) / k1
    op = (need + 620 + 30 - 570) / (1 - TAX)
    print(f"owner earnings needed for 20% a year at {PRICE}: {need:.0f} = op profit {op:.0f} = {op / 9600:.1%} of 9.6B")

    print("\nten years, fiscal 2016-2025")
    cfo = [385.1, 489.3, 742.8, 669.3, 803.3, 1389.1, 966.5, 2296.2, 2272.7, 1602.0]
    cap = [149.5, 157.8, 225.8, 283.0, 229.2, 394.5, 638.7, 651.9, 689.2, 680.8]
    sbc = [16.8, 17.6, 28.6, 45.6, 50.8, 69.1, 78.1, 93.6, 90.0, 62.2]
    ni = [303.4, 258.7, 483.8, 645.6, 588.9, 975.3, 854.8, 1550.2, 1814.6, 1579.2]
    bb = [29.3, 100.3, 598.3, 173.4, 63.7, 812.6, 444.0, 558.7, 1636.9, 1178.3]
    eq = [1027.5, 1360.0, 1597.0, 1446.0, 1952.2, 2558.6, 2740.0, 3148.8, 4232.1, 4324.0, 4961.8]
    for n, x in dict(cfo=cfo, capex=cap, free=[a - b for a, b in zip(cfo, cap)], sbc=sbc, ni=ni, buybacks=bb).items():
        print(f"  {n:9s} sum {sum(x):7.0f}  a year {sum(x) / 10:6.0f}")
    kept = sum(ni) - sum(bb)
    print(f"  free after stock pay / net income: {(sum(cfo) - sum(cap) - sum(sbc)) / sum(ni):.0%}")
    clean = (9.67 - 1.43) * 111
    print(f"  kept {kept:.0f}; profit up {ni[-1] - 266.0:.0f} by 2025 = {(ni[-1] - 266.0) / kept:.2f} per $1; "
          f"by 2026 without refunds ({clean:.0f}) = {(clean - 266.0) / kept:.2f}")
    roe = [ni[i] / eq[i] * 100 for i in range(10)]
    print("  ROE start:", [round(r, 1) for r in roe], "avg10", round(sum(roe) / 10, 1), "avg5", round(sum(roe[5:]) / 5, 1),
          "2026 clean", round(clean / eq[10] * 100, 1))
    print(f"  buybacks 2016-2025 {sum(bb):.0f}; 2023 to Oct 2026: {558.7 + 1636.9 + 1178.3 + 978.0:.0f} for 1.48+5.15+5.0+7.5 = 19.1M shares, avg {(558.7 + 1636.9 + 1178.3 + 978.0) / 19.13:.0f}")
    print("  sales per average store ($M):", {y: round(s / ((a + b) / 2), 2) for y, s, a, b in
          [(2016, 1704.4, 363, 406), (2019, 2501.1, 440, 491), (2022, 3648.1, 574, 655), (2023, 4411.0, 655, 711), (2024, 5007.9, 711, 767), (2025, 5050, 767, 811)]})
    print("  central costs (segments less total):", {2022: 1006.0, 2023: 1240.4, 2024: round(3015.6 + 509.9 + 314.9 - 2505.7), 2025: round(2560.7 + 701.1 + 345.9 - 2210.6)})
