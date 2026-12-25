"""GAP: weak, base and good cases, bridge from the old price, sensitivity, ten-year sums (USD millions, 2026-12-25).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted. Interest on cash is left out because spare cash is counted.
"""
PRICE, SHARES, DEBT, CASH = 19.15, 360.0, 1493.0, 2972.0


def usable(floor=1200.0, vendors=95.0, lease=150.0, share_of_floor=0.30):
    """Cash owners can count: all cash, less money owed, less the floor (30% of the floor counted, because it earns interest)."""
    return CASH - vendors - lease - floor * (1 - share_of_floor)


NET = usable() - DEBT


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


def case(op=950.0, tax=0.26, da=500.0, capex=575.0, g=0.005, ex=9.0, net=NET, pay=0.90, oe=None,
         shares=SHARES, price=PRICE, mos=0.40):
    oe = oe if oe is not None else op * (1 - tax) + da - capex
    value = (dcf(oe, g, g, g) + net) / shares
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + net) / shares
    ev = price * shares - net
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(oe=oe, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), irr=lo, ev_oe=ev / oe)


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:52s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    print(f"usable cash {usable():.0f}, less debt {NET:.0f}, per share {NET / SHARES:.2f}\n")
    show("weak: 4% margin, sales shrink 1%, 7x, floor not counted", op=600, g=-0.01, ex=7, net=usable(share_of_floor=0) - DEBT)
    show("BASE")
    show("good: 7.5% margin, 1.5% growth, 10x", op=1150, g=0.015, ex=10, capex=550, net=usable(floor=1000) - DEBT)
    print("\nbridge")
    old = dict(oe=840, net=2972 - 800 - 1493, g=0.01, pay=0.70, shares=356)
    show("old look", **old)
    old.update(oe=1115 * .74 + 500 - 485); show("(check: old owner earnings = op profit about 1,115)", **old)
    old.update(oe=950 * .74 + 500 - 485); show("+ normal profit to 950", **old)
    old.update(oe=950 * .74 + 500 - 575); show("+ store and computer spending 575", **old)
    old.update(net=NET); show("+ cash and debt", **old)
    old.update(g=0.005); show("+ growth 1% -> 0.5%", **old)
    old.update(pay=0.90); show("+ payout 70% -> 90%", **old)
    old.update(shares=SHARES); show("+ shares 360", **old)
    print("\nif only this changes")
    show("op 1,063 (last 12 months, no one-offs)", op=1063)
    show("op 1,115 (fiscal 2025)", op=1115)
    show("op 1,517 + 229 (as reported, one-offs in)", op=1746)
    show("op 800 (11-year average with 2020)", op=800)
    show("op 600", op=600)
    show("capex 500 = wear and tear", capex=500)
    show("capex 650 (this year's plan)", capex=650)
    show("all cash counted, less debt", net=CASH - DEBT)
    show("floor cash not counted at all", net=usable(share_of_floor=0) - DEBT)
    show("exit 7x", ex=7)
    show("exit 11x", ex=11)
    show("growth 2%", g=0.02)
    show("sales and profit shrink 1%", g=-0.01)
    show("margin of safety 35%", mos=0.35)
    k = case(oe=1000, net=0)["p20"] * SHARES / 1000
    need = (PRICE * SHARES - NET) / k
    print(f"\nowner earnings needed for 20% a year at {PRICE}: {need:.0f} = op profit {(need + 75) / .74:.0f}")

    print("\nten years, fiscal 2016-2025")
    cfo = [1719, 1380, 1381, 1411, 237, 809, 607, 1532, 1486, 1293]
    cap = [524, 731, 705, 1045, 392, 694, 685, 420, 447, 470]    # 2019 includes a $343M building
    da = [593, 559, 578, 557, 507, 504, 540, 522, 500, 496]
    ni = [676, 848, 1003, 351, -665, 256, -202, 502, 844, 816]
    div = [367, 361, 373, 364, 0, 226, 220, 222, 225, 247]
    bb = [0, 315, 398, 200, 0, 201, 123, 0, 75, 155]
    op = [1191, 1479, 1362, 574, -862, 810, -69, 560, 1112, 1115]
    sales = [15516, 15855, 16580, 16383, 13800, 16670, 15616, 14889, 15086, 15366]
    for n, x in dict(cfo=cfo, capex=cap, da=da, free=[a - b for a, b in zip(cfo, cap)], ni=ni, div=div, buybacks=bb, op=op).items():
        print(f"  {n:9s} sum {sum(x):7.0f}  a year {sum(x) / 10:6.0f}")
    print("  kept:", sum(ni) - sum(div) - sum(bb), " op margin ten-year:", round(sum(op) / sum(sales) * 100, 2),
          " without 2020:", round((sum(op) + 862) / (sum(sales) - 13800) * 100, 2), " op without 2020:", round((sum(op) + 862) / 9))
    eq = [2545, 2904, 3144, 3553, 3316, 2614, 2722, 2233, 2595, 3264, 3801]
    roe = [ni[i] / eq[i] * 100 for i in range(10)]
    print("  ROE start:", [round(r, 1) for r in roe], "avg10", round(sum(roe) / 10, 1), "avg5", round(sum(roe[5:]) / 5, 1))
    print("  buybacks incl. 9 months 2026:", sum(bb) + 601, " net shares 399->352 since Jan 2017")
