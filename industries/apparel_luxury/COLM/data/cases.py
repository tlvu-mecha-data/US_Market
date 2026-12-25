"""COLM: weak, base and good cases, bridge from the old price, sensitivity, ten-year sums (USD millions, 2026-12-25).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted. Interest on cash is left out because spare cash is counted.
"""
PRICE, SHARES = 66.76, 50.8   # 50.37M shares on Oct 23, 2026 + about 0.4M unvested staff shares
TAX = 0.25
LOW = 229.6                   # cash and short-term investments Sep 30, 2026, close to the low point of the year; no debt


def usable(early_stock=60.0, refunds=6.0, floor=150.0):
    """Cash owners can count: the autumn low, plus cash tied up in Spring 2027 goods made early (the cut in the cash guide),
    plus the last tariff refunds after tax, less working cash for tills, foreign units and the October drain."""
    return LOW + early_stock + refunds - floor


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


def owner(sales=3450.0, margin=0.08, da=57.0, capex=65.0, tax=TAX):
    return sales * margin * (1 - tax) + da - capex


def case(sales=3450.0, margin=0.08, da=57.0, capex=65.0, g=0.025, gt=None, ex=12.0, net=None, pay=0.90, oe=None,
         shares=SHARES, price=PRICE, mos=0.30):
    net = NET if net is None else net
    oe = oe if oe is not None else owner(sales, margin, da, capex)
    gt = min(g, 0.025) if gt is None else gt
    value = (dcf(oe, g, g, gt) + net) / shares
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + net) / shares
    ev = price * shares - net
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(oe=oe, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), irr=lo * 100, ev_oe=ev / oe)


WEAK = dict(sales=3200, margin=0.05, capex=55, g=0.0, ex=9, net=usable(early_stock=0, refunds=0))
GOOD = dict(sales=3700, margin=0.105, capex=70, g=0.04, ex=15, net=usable(floor=100))

if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:58s}", "  ".join(f"{a} {b:8.2f}" for a, b in case(**k).items()))
    print(f"usable cash {NET:.1f}, per share {NET / SHARES:.2f}; op profit base {3450 * .08:.0f}\n")
    show("weak: 3.2B sales, 5% margin, no growth, 9x", **WEAK)
    show("BASE: 3.45B, 8%, 2.5% growth, 12x")
    show("good: 3.7B, 10.5% margin, 4% growth, 15x", **GOOD)
    print("\nbridge (one change at a time)")

    def oldcase(oe=265.0, net=80.0, ex=13.0, pay=0.90, shares=50.9, g=(0.04, 0.035, 0.03)):
        v = (dcf(oe, *g) + net) / shares
        p = (ev_ret(oe, g[0], pay, ex, 0.20) + net) / shares
        return v * 0.7, p, min(v * 0.7, p)
    p = lambda n, **k: print(f"{n:58s}", " ".join(f"{x:7.2f}" for x in oldcase(**k)))
    k = {}
    p("old look", **k)
    k["oe"] = 3450 * .10 * (1 - TAX); p("+ tax 22% -> 25%, sales 3.45B", **k)
    k["oe"] = 3450 * .08 * (1 - TAX); p("+ normal margin 10% -> 8%", **k)
    k["oe"] = owner(); p("+ spending above wear and tear", **k)
    k["g"] = (0.025, 0.025, 0.025); p("+ growth 4/3.5/3 -> 2.5", **k)
    k["ex"] = 12.0; p("+ exit 13x -> 12x", **k)
    k["net"] = NET; p("+ cash 80 -> 146", **k)
    k["shares"] = SHARES; p("+ shares 50.9 -> 50.8", **k)
    print("\nif only this changes")
    for m in (0.05, 0.06, 0.07, 0.09, 0.10, 0.12):
        show(f"margin {m:.0%}", margin=m)
    show("growth 0", g=0.0)
    show("growth 4%", g=0.04)
    show("exit 9x", ex=9)
    show("exit 15x", ex=15)
    show("new tariffs at full rates, half passed on (-42)", margin=0.08 - 42.5 / 3450)
    show("no cash counted", net=0)
    show("all of September's cash", net=LOW)
    show("wrong: year-end 2025 cash 790.8 counted in full", net=790.8)
    show("interest on seasonal cash above the low counted (+8)", oe=owner() + 8)
    show("supplier finance 75.8 taken off as debt", net=NET - 75.8)
    show("wrong: 2026 guide 310 with refunds as normal", sales=3480, margin=310 / 3480)
    show("wrong: 2021 margin 14.4% as normal", margin=0.144)
    show("margin of safety 40%", mos=0.40)
    show("today's multiple holds at exit", ex=case()["ev_oe"])
    lease = 458.0
    print(f"\nleases as debt: add back 4.5% interest on {lease:.0f}, take {lease:.0f} off:",
          {a: round(b, 2) for a, b in case(oe=owner() + lease * .045 * (1 - TAX), net=NET - lease).items()})
    k1 = ev_ret(1.0, 0.025, 0.90, 12.0, 0.20)
    need = (PRICE * SHARES - NET) / k1
    op = (need + 65 - 57) / (1 - TAX)
    print(f"owner earnings needed for 20% a year at {PRICE}: {need:.0f} = op profit {op:.0f} = {op / 3450:.1%} of 3.45B")

    print("\nten years, 2016-2025")
    sales = [2326.2, 2377.0, 2466.1, 2802.3, 3042.5, 2501.6, 3126.4, 3464.2, 3487.2, 3368.6, 3397.4]
    opi = [249.7, 256.5, 263.0, 351.0, 395.0, 137.0, 450.5, 393.1, 310.3, 270.7, 207.0]
    cfo = [275.2, 341.1, 289.6, 285.5, 276.1, 354.4, -25.2, 636.3, 491.0, 282.9]
    cap = [50.0, 53.4, 65.6, 123.5, 28.8, 34.7, 58.5, 54.6, 59.8, 66.2]
    sbc = [11.0, 11.3, 14.3, 17.8, 17.8, 19.1, 21.0, 23.1, 24.8, 24.2]
    ni = [191.9, 105.1, 268.3, 330.5, 108.0, 354.1, 311.4, 251.4, 223.3, 177.2]
    div = [48.1, 50.9, 62.7, 65.1, 17.2, 68.6, 75.1, 73.4, 69.7, 65.5]
    bb = [0.0, 35.5, 201.6, 121.7, 132.9, 165.4, 287.4, 184.0, 317.8, 201.1]
    sh = [0.0, 0.665, 2.349, 1.244, 1.557, 1.655, 3.235, 2.378, 3.962, 2.973]
    eq = [1399.8, 1560.8, 1622.0, 1673.9, 1849.4, 1832.8, 1989.3, 1935.8, 1938.6, 1780.0, 1710.1]
    for n, x in dict(cfo=cfo, capex=cap, free=[a - b for a, b in zip(cfo, cap)], sbc=sbc, ni=ni, dividends=div, buybacks=bb).items():
        print(f"  {n:9s} sum {sum(x):7.1f}  a year {sum(x) / 10:6.1f}")
    print(f"  free after stock pay / net income: {(sum(cfo) - sum(cap) - sum(sbc)) / sum(ni):.0%}")
    margins = [o / s * 100 for o, s in zip(opi, sales)]
    print("  op margin:", [round(m, 1) for m in margins], "avg 2016-25", round(sum(margins[1:]) / 10, 1))
    kept = sum(ni) - sum(div) - sum(bb)
    print(f"  kept after dividends and buybacks {kept:.1f}; kept before buybacks {sum(ni) - sum(div):.0f}; profit 2015 174.3 -> 2025 177.2")
    roe = [ni[i] / eq[i] * 100 for i in range(10)]
    print("  ROE on start equity:", [round(r, 1) for r in roe], "avg10", round(sum(roe) / 10, 1), "avg5", round(sum(roe[5:]) / 5, 1))
    print(f"  buybacks 2016-25: {sum(sh):.2f}M sh for {sum(bb):.0f} = {sum(bb) / sum(sh):.2f}; with 9M 2026: {sum(sh) + 3.343:.2f}M for {sum(bb) + 200:.0f} = {(sum(bb) + 200) / (sum(sh) + 3.343):.2f}")
    avg = (sum(bb) + 200) / (sum(sh) + 3.343)
    print(f"  earned on buybacks at 3.90 a share: {3.90 / avg:.1%}; per $1 not paid as dividends: "
          f"{(3.90 * SHARES - 174.3) / (sum(ni) - sum(div)):.2f}")
    print(f"  profit a share 2.45 (2015) -> 3.24 (2025): {((3.24 / 2.45) ** .1 - 1):.1%} a year; -> 3.90 clean 2026: {((3.90 / 2.45) ** (1 / 11) - 1):.1%}")
    print(f"  sales growth 2015-25 {((sales[-1] / sales[0]) ** .1 - 1):.1%}, 2019-25 {((sales[-1] / sales[4]) ** (1 / 6) - 1):.1%}; US 2019-25 {((1979.0 / 1943.0) ** (1 / 6) - 1):.1%}")
    print(f"  outside US op profit 2019 {80.1 + 45.4 + 39.6:.0f}, 2021 {42 + 65.5 + 52.7:.0f}, 2025 {87.9 + 121.4 + 44.4:.0f}; central 226.8 -> 343.8")
