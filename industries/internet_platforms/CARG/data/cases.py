"""CARG: weak, base and good cases, bridge from the old price, sensitivity, ten-year sums (USD millions, 2026-12-29).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all office rent deducted. Interest on cash is left out because spare cash is counted.
"""
PRICE, SHARES = 32.74, 90.1   # Dec 28, 2026 close; diluted shares Q3 2026 (89.40M out on Oct 29, 2026)
TAX = 0.23                    # 22.5-23.1% in 2026
CASH, FLOOR = 164.9, 50.0     # Sep 30, 2026; no debt
NET = CASH - FLOOR
SALES, MARGIN = 1000.0, 0.25  # last 12 months 994 and about 26% without write-offs
DA = 33.0                     # yearly rate, Q3 2026 8.7 x 4 less a little for the head office fit-out
CAPEX, WEB, STOCKWEB = 7.0, 26.0, 5.5   # equipment; website work paid in cash; website work paid in stock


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


def owner(sales=SALES, margin=MARGIN, tax=TAX):
    return sales * margin * (1 - tax) + DA - CAPEX - WEB - STOCKWEB


def case(sales=SALES, margin=MARGIN, g=0.05, g2=0.035, gt=0.025, ex=12.0, net=NET, pay=0.90, oe=None, shares=SHARES, price=PRICE, mos=0.30):
    oe = oe if oe is not None else owner(sales, margin)
    value = (dcf(oe, g, g2, gt) + net) / shares
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + net) / shares
    ev = price * shares - net
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(oe=oe, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), irr=lo * 100, ev_oe=ev / oe)


WEAK = dict(sales=950, margin=0.18, g=0.0, g2=0.0, gt=0.0, ex=8)
GOOD = dict(sales=1015, margin=0.27, g=0.08, g2=0.05, gt=0.03, ex=15)

if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:60s}", "  ".join(f"{a} {b:7.2f}" for a, b in case(**k).items()))
    print(f"usable cash {NET:.1f}, per share {NET / SHARES:.2f}; op profit base {SALES * MARGIN:.0f}\n")
    show("weak: 950 sales, 18% margin, no growth, 8x", **WEAK)
    show("BASE: 1,000, 25%, 5% then 3.5%, 12x")
    show("good: 1,015, 27%, 8% then 5%, 15x", **GOOD)
    print("\nbridge (one change at a time)")

    def old(oe=188.0, g=(0.07, 0.05, 0.03), ex=15.0, pay=0.80):
        v = (dcf(oe, *g) + NET) / SHARES
        p = (ev_ret(oe, g[0], pay, ex, 0.20) + NET) / SHARES
        return v, v * 0.7, p, min(v * 0.7, p)
    p = lambda n, **k: print(f"{n:60s}", " ".join(f"{x:7.2f}" for x in old(**k)))
    k = {}
    p("old look", **k)
    k["oe"] = owner(); p("+ owner cash 188 -> fresh", **k)
    k["g"] = (0.05, 0.035, 0.025); p("+ growth 7/5/3 -> 5/3.5/2.5", **k)
    k["ex"] = 12.0; p("+ exit 15x -> 12x", **k)
    k["pay"] = 0.90; p("+ paid out 80% -> 90%", **k)
    print("\nif only this changes")
    for m in (0.15, 0.18, 0.20, 0.22, 0.27, 0.30):
        show(f"margin {m:.0%}", margin=m)
    show("growth 0", g=0, g2=0, gt=0)
    show("growth 3%", g=.03, g2=.03)
    show("growth 8%", g=.08, g2=.05)
    show("exit 9x", ex=9)
    show("exit 15x", ex=15)
    show("payout 80%", pay=.8)
    show("no cash counted", net=0)
    show("wrong: all cash", net=CASH)
    show("wrong: stock pay added back (+53)", margin=.25 + .053)
    show("stock pay at today's share price (84 a year, not 58)", oe=owner() - 26 * (1 - TAX))
    show("wrong: 351.5 adj. EBITDA taxed as owner cash", oe=351.5 * (1 - TAX))
    show("today's multiple holds at exit", ex=case()["ev_oe"])
    lease = 182.3
    print(f"\nleases as debt: add back 6.2% interest on {lease:.0f}, take {lease:.0f} off:",
          {a: round(b, 2) for a, b in case(oe=owner() + lease * .062 * (1 - TAX), net=NET - lease).items()})
    k1 = ev_ret(1.0, 0.05, 0.90, 12.0, 0.20)
    need = (PRICE * SHARES - NET) / k1
    print(f"owner cash needed for 20% a year at {PRICE}: {need:.0f} = op profit {(need + 5.5) / (1 - TAX):.0f} on 1,000 sales")
    # takeover of Cars.com: $17 x about 58.4M diluted = 993; net debt 445 - 64.6; adjusted EBITDA guide 29-30% of about 725
    ev = 993 + 445 - 64.6
    eb = 725 * .30
    print(f"Cars.com deal EV {ev:.0f} / adj EBITDA {eb:.0f} = {ev / eb:.1f}x; CARG at {PRICE}: {(PRICE * SHARES - CASH) / 351.5:.1f}x; "
          f"CARG at the deal multiple: {(ev / eb * 351.5 + CASH) / SHARES:.2f}; 12x owner cash = {12 * owner() / 351.5:.1f}x adj EBITDA")

    print("\nten years, 2016-2025 (group, as first reported; 2023-25 net income of the group with CarOffer)")
    yr = list(range(2016, 2026))
    ni = [6.5, 13.2, 65.2, 42.1, 77.6, 109.2, 84.4, 36.9, 21.0, 155.9]
    cfo = [20.0, 25.7, 51.7, 70.1, 156.7, 98.3, 256.1, 124.5, 255.5, 295.3]
    cap = [7.2, 7.4, 7.5, 14.2, 7.5, 13.9, 17.3, 41.2, 94.1, 29.3]     # equipment + website cash
    sbc = [0.3, 5.0, 20.8, 34.3, 45.3, 77.7, 33.7, 119.2, 62.5, 50.4]  # 2023 with 55.5 for CarOffer staff units
    wh = [0, 0, 25.9, 16.5, 11.2, 15.4, 16.0, 15.6, 24.9, 30.4]
    bb = [60.0, 0, 0, 0, 0, 0, 18.7, 204.1, 146.1, 350.0]
    eq = [-16.1, -68.0, 127.0, 194.1, 256.9, 373.6, 516.8, 734.6, 616.9, 541.7, 374.2]
    for n, x in dict(ni=ni, cfo=cfo, capex=cap, sbc=sbc, tax_on_staff_shares=wh, buybacks=bb).items():
        print(f"  {n:20s} sum {sum(x):7.1f}")
    print(f"  free after stock pay {sum(cfo) - sum(cap) - sum(sbc):.0f} = {(sum(cfo) - sum(cap) - sum(sbc)) / sum(ni):.0%} of net income")
    roe = {y: round(ni[i] / eq[i] * 100, 1) for i, y in enumerate(yr) if eq[i] > 0}
    print("  ROE on start equity:", roe, "avg 2019-25", round(sum(roe[y] for y in range(2019, 2026)) / 7, 1))
    print(f"  continuing only: 2024 {128.7 / 616.9:.1%}, 2025 {196.7 / 541.7:.1%}")
    s = sum(ni[3:9])   # 2019-2024 earned
    print(f"  earned 2019-24: {s:.0f}; profit 2018 without the tax gain {23.2 * .77 + 2:.0f} -> 2025 continuing 196.7: {(196.7 - 20) / s:.2f} per $1 earned")
    kept = 616.0
    sh = [1.350, 11.077, 6.357, 10.724, 6.881]
    px = [13.84, 18.43, 22.98, 32.65, 32.70]
    c = sum(a * b for a, b in zip(sh, px))
    print(f"  buybacks 2022-9M26: {sum(sh):.2f}M for {c:.0f} = {c / sum(sh):.2f}; owner cash a share {owner() / SHARES:.2f} = {owner() / SHARES / (c / sum(sh)):.1%} on cost, "
          f"{owner() / SHARES / 32.67:.1%} on the 2025-26 price")
    print(f"  US price per dealer 5,016 (Q4 19) -> 8,308 (Q3 26): {((8308 / 5016) ** (1 / 6.75) - 1):.1%} a year; dealers 26,289 -> 26,402")
    print(f"  ad cost share: {[round(a / b * 100, 1) for a, b in zip([112.2,173.2,238.6,287.1,155.6,151.5,156.1,138.8,160.7,183.0],[198.1,316.9,454.1,588.9,551.5,636.9,658.8,698.4,798.0,907.0])]}")
