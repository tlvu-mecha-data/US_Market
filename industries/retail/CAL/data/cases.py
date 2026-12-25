"""CAL: weak, base and good cases, bridge from the old price, sensitivity, debt check, ten-year sums (USD millions, 2026-12-25).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted, and leaves out the tariff refund.
Year labels are the company's: fiscal 2025 = year ended Jan 31, 2026.
"""
PRICE, SHARES, DEBT, CASH, MINORITY = 9.22, 35.0, 266.4, 36.7, 8.0
# $36.7M of cash sits in tills and in transit for 972 stores: none of it is spare.
NET = -DEBT - MINORITY


def dcf(oe, g, r=0.10):
    pv = 0.0
    for t in range(1, 11):
        oe *= 1 + g
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + g) / (r - g) / (1 + r) ** 10


def ev_ret(oe, g, pay, ex, h, n=5):
    pv = 0.0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * ex / (1 + h) ** n


def levered(oe, g, ex, h=None, price=None, interest=0.06, tax=0.26, shares=SHARES, net=NET):
    """Cross-check with debt at its own cost: spare cash pays down the loan, we sell after five years."""
    debt = -net
    for _ in range(5):
        oe *= 1 + g
        debt -= oe - debt * interest * (1 - tax)
    end = (oe * ex - debt) / shares
    return end / (1 + h) ** 5 if h is not None else (max(end, 0.0001) / price) ** 0.2 - 1


def case(op=95.0, tax=0.26, da=52.5, capex=55.0, g=0.0, ex=8.0, net=NET, pay=0.90, oe=None, shares=SHARES, price=PRICE, mos=0.40):
    oe = oe if oe is not None else op * (1 - tax) + da - capex
    value = (dcf(oe, g) + net) / shares
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + net) / shares
    ev = price * shares - net
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(oe=oe, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), irr=lo, ev_oe=ev / oe,
                lev20=levered(oe, g, ex, h=0.20, net=net, shares=shares), lev_irr=levered(oe, g, ex, price=price, net=net, shares=shares))


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:54s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    print(f"debt and minority a share {-NET / SHARES:.2f}\n")
    show("weak: last 12 months fades to 50, shrinks 1%, 7x", op=50, g=-0.01, ex=7, capex=50)
    show("BASE")
    show("good: 150 again, 1% growth, 9x", op=150, g=0.01, ex=9)
    print("\nbridge")
    old = dict(oe=80, net=-266 + 7 - 8, g=0.01, ex=9, pay=0.85, shares=32.9)
    show("old look", **old)
    old.update(oe=95 * .74 + 65 - 55); show("+ profit 95, tax 26%, wear and tear 65, spend 55", **old)
    old.update(oe=95 * .74 + 52.5 - 55); show("+ brand write-off counted as a cost (12 a year)", **old)
    old.update(net=NET); show("+ no spare cash", **old)
    old.update(shares=35); show("+ shares 35", **old)
    old.update(g=0.0); show("+ growth 1% -> 0", **old)
    old.update(ex=8); show("+ sold at 8x, not 9x", **old)
    old.update(pay=0.90); show("+ 90% of cash usable, not 85%", **old)
    print("\nif only this changes")
    show("op 62 (last 12 months, clean)", op=62)
    show("op 80 (company's plan for fiscal 2026, about)", op=80)
    show("op 130 (seven years without 2020-2022)", op=130)
    show("op 118 = 62 + 56 refund (the trap)", op=118)
    show("brand write-off added back", da=64)
    show("brand buying at its ten-year pace (80 a year)", da=64, capex=135)
    show("capex 51 (ten-year average)", capex=51)
    show("debt 300 (average of the last four quarter ends)", net=-300 - 8)
    show("pension surplus counted at half (44)", net=NET + 44)
    show("growth 2%", g=0.02)
    show("shrinks 2%", g=-0.02)
    show("exit 9x", ex=9)
    show("margin of safety 30%", mos=0.30)
    k = ev_ret(1, 0, .9, 8, .20)
    need = (PRICE * SHARES - NET) / k
    print(f"\nowner cash needed for 20% a year at {PRICE}: {need:.0f} = op profit {(need + 2.5) / .74:.0f}")

    print("\nten years, fiscal 2016-2025")
    d = dict(
        sales=[2579, 2786, 2835, 2922, 2117, 2778, 2968, 2817, 2723, 2758],
        op=[96.0, 127.7, .4, 103.8, -485.7, 204.8, 214.3, 194.5, 149.9, 6.4],
        clean=[119.4, 137.5, 126.9, 127.4, None, 218.3, 217.2, 200.6, 157.0, 42.7],   # one-off charges added back
        ni=[65.7, 87.2, -5.4, 62.8, -439.1, 137.0, 181.7, 171.4, 107.3, -6.7],
        div=[12.1, 12.0, 12.0, 11.4, 10.8, 10.6, 10.2, 10.0, 9.7, 9.4],
        buyb=[27.3, 9.8, 48.1, 36.1, 24.5, 20.9, 68.6, 28.5, 74.3, 8.9],         # with tax paid on staff stock
        cfo=[183.6, 191.4, 129.6, 170.8, 126.4, 168.4, 125.9, 200.2, 104.6, 103.2],
        capex=[59.6, 51.2, 66.9, 50.2, 22.1, 24.1, 64.0, 49.6, 51.7, 67.9],
        da=[56.1, 64.1, 62.7, 65.6, 60.5, 52.3, 49.0, 53.3, 56.4, 64.6],
        deals=[259.9, 0, 369.5, 0, 0, 9.0, 0, 0, 0, 108.9])                       # another 45.6 for Blowfish sits inside cfo
    for n, x in d.items():
        v = [i for i in x if i is not None]
        print(f"  {n:6s} sum {sum(v):8.1f}  a year {sum(v) / len(v):7.1f}")
    s = lambda n: sum(d[n])
    print("  free cash", round(s("cfo") - s("capex"), 1), " after deals", round(s("cfo") - s("capex") - s("deals"), 1),
          " deals with Blowfish", round(s("deals") + 45.6, 1), " paid to owners", round(s("div") + s("buyb"), 1),
          " kept", round(s("ni") - s("div") - s("buyb"), 1))
    n7 = [0, 1, 2, 3, 7, 8, 9]
    print("  clean op without 2020-2022:", round(sum(d["clean"][i] for i in n7) / 7, 1), "=",
          round(sum(d["clean"][i] for i in n7) / sum(d["sales"][i] for i in n7) * 100, 2), "% of sales")
    eq = [600, 613.1, 717.5, 634.1, 646.0, 200.2, 318.6, 420.7, 560.6, 599.0]
    roe = [n / e * 100 for n, e in zip(d["ni"], eq)]
    print("  ROE start:", [round(r, 1) for r in roe], " avg", round(sum(roe) / 10, 1), " ten-year profit / average equity", round(s("ni") / 10 / (sum(eq) / 10) * 100, 1))
    print("  price per share really removed, Jan 2017 - Jan 2026:", round(sum(d["buyb"][1:]) / (42.963 - 33.850), 1))
    print("  last 12 months: reported op", round(6.4 + 124.8 - 32.8, 1), " clean", round(42.7 + 74.4 - 54.6, 1),
          " Famous", round(47.2 + 9.9 - 44.1, 1), " Brands without refund", round(32.3 + 116.5 - 35.2, 1))
    print("  rent and interest cover, last 12 months:", round((62.5 + 213) / (213 + 17), 2), " interest cover", round(62.5 / 17, 1))
    print("  Famous per-foot sales 2014-2025:", round((229 / 215 - 1) * 100, 1), "%")
