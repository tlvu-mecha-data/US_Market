"""ONON: weak, base and good cases, bridge from the old price, sensitivity, history sums (CHF millions, turned into USD per share; 2026-12-25).

Run: python3 cases.py. Year 0 = 2026 without the tariff refund. Stock pay and all rent (wear on leased space plus lease interest) are costs.
Interest on cash is left out, because spare cash is counted on its own. valuation.yaml holds a fit of the base case for tools/valuation.py.
"""
PRICE, FX, SHARES, S0 = 28.65, 1.16, 345.0, 3515.0
TAX = 0.21
LEASE_INT = 0.0095      # lease interest and bank fees, about CHF 33M a year, sits below operating profit
CAPEX_NET = 0.013       # spending on stores, tools, software above wear and tear on owned things
WC = 0.18               # stock on hand and unpaid bills tied up per extra franc of sales (18.9% of sales at end 2025, 21.5% in 2024)


def cash(floor=350.0, wait=0.15):
    """Sept 30 cash less a floor for running the business, less 15% because it comes back over about three years."""
    return (1339.0 - floor) * (1 - wait)


BASE = dict(g=[.14, .12, .11, .10, .09], m=[.130, .135, .140, .145, .145], ex=15, g2=.06)
WEAK = dict(g=[.06, .05, .04, .04, .04], m=[.11, .10, .09, .09, .09], ex=10, g2=.03, net=cash(floor=500))
GOOD = dict(g=[.18, .175, .17, .14, .12], m=[.142, .15, .156, .16, .165], ex=19, g2=.08, net=cash(floor=250))


def case(g, m, ex, g2=.06, gt=.03, net=None, tax=TAX, wc=WC, capx=CAPEX_NET, fx=FX, shares=SHARES, price=PRICE, mos=.35, s0=S0, addm=0.0):
    net = cash() if net is None else net
    s, f, n, sales = s0, [], [], []
    for i in range(10):
        s1 = s * (1 + (g[i] if i < 5 else g2))
        nop = s1 * (m[min(i, 4)] + addm - LEASE_INT) * (1 - tax)
        f.append(nop - (s1 - s) * wc - s1 * capx)
        n.append(nop)
        sales.append(s1)
        s = s1
    tv = (n[-1] * (1 + gt) - s * gt * wc - s * capx * .5) / (.10 - gt)
    val = (sum(x / 1.1 ** (i + 1) for i, x in enumerate(f)) + tv / 1.1 ** 10 + net) * fx / shares

    def p(h):
        return (sum(x / (1 + h) ** (i + 1) for i, x in enumerate(f[:5])) + n[4] * ex / (1 + h) ** 5 + net) * fx / shares
    lo, hi = -.95, 3.0
    for _ in range(200):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if p(k) > price else (lo, k)
    return dict(value=val, mos=val * (1 - mos), p20=p(.2), buy=min(val * (1 - mos), p(.2)), irr=lo * 100, sales5=sales[4], nop5=n[4], cash1=f[0], cash5=f[4])


def tool(oe, g1, g2, gt, ex, pay, claims, shares, price=PRICE):
    """Same sums as tools/valuation.py (USD)."""
    pv, x = 0.0, oe
    for t in range(1, 11):
        x *= 1 + (g1 if t <= 5 else g2)
        pv += x / 1.1 ** t
    v = (pv + x * (1 + gt) / (.10 - gt) / 1.1 ** 10 - claims) / shares
    pv, x = 0.0, oe
    for t in range(1, 6):
        x *= 1 + g1
        pv += x * pay / 1.2 ** t
    return v, (pv + x * ex / 1.2 ** 5 - claims) / shares


if __name__ == "__main__":
    show = lambda t, **k: print(f"{t:58s}", "  ".join(f"{a} {b:8.2f}" for a, b in case(**k).items()))
    v = lambda **k: {**BASE, **k}
    print(f"cash counted CHF {cash():.0f}M = ${cash() * FX / SHARES:.2f} a share; year-0 profit after rent and tax {S0 * (.134 - LEASE_INT) * (1 - TAX):.0f}, "
          f"cash after growth spending {S0 * (.134 - LEASE_INT) * (1 - TAX) - 500 * WC - S0 * CAPEX_NET:.0f}\n")
    show("weak", **WEAK); show("BASE", **BASE); show("good", **GOOD)
    show("weak, bought at 17.23", **{**WEAK, "price": 17.23})
    show("management plan: 5.6B in 2029, ~15.5% margin, 15x", **v(g=[.18, .17, .155, .11, .09], m=[.135, .145, .155, .155, .155]))
    show("management plan, 19x", **v(g=[.18, .17, .155, .11, .09], m=[.135, .145, .155, .155, .155], ex=19, g2=.07))
    print("\nif only this changes")
    for d in (-.03, -.02, -.01, .01, .02, .03):
        show(f"margin {d * 100:+.0f} points all years", **v(addm=d))
    show("growth 3 points lower for five years", **v(g=[x - .03 for x in BASE["g"]]))
    show("growth 3 points higher for five years", **v(g=[x + .03 for x in BASE["g"]]))
    show("exit 10x (Deckers today)", **v(ex=10)); show("exit 12x", **v(ex=12)); show("exit 18x", **v(ex=18))
    show("franc 1.05", **v(fx=1.05)); show("franc 1.26", **v(fx=1.26))
    show("all cash counted", **v(net=1339)); show("no cash counted", **v(net=0))
    show("shares 336.6, no extra new shares", **v(shares=336.6))
    show("margin of safety 40%", **v(mos=.40)); show("tax 18%", **v(tax=.18))
    show("Vietnam 20% (deal), half passed on: -0.6 point", **v(addm=-20 / S0)); show("Vietnam 35%, half passed on: -1.7 points", **v(addm=-58 / S0))
    show("Vietnam 35%, none passed on: -3.3 points", **v(addm=-117 / S0))
    lo, hi = 0.0, .2
    for _ in range(100):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if case(**v(addm=k))["p20"] < PRICE else (lo, k)
    print(f"margin needed in five years for 20% a year at {PRICE}, base growth, 15x: {.145 + lo:.1%}")
    b = case(**BASE)

    print("\nbridge on the 20%-a-year price (the test that set the old $22.46)")
    st = dict(oe=360.0, fx=1.25, g1=.15, ex=18, pay=.2, lease=733.0, net=1336.0 * 0 + 1221.0, sh=336.4)
    def step(t, **k):
        st.update(k)
        c = (st["lease"] - st["net"]) * st["fx"]
        r = tool(st["oe"] * st["fx"], st["g1"], .08, .03, st["ex"], st["pay"], c, st["sh"])[1]
        print(f"  {t:52s} {r:6.2f}")
    step("old look")
    step("franc 1.25 -> 1.16", fx=1.16)
    step("leases are rent, not taken off twice", lease=0.0)
    step("profit 360 -> 346", oe=S0 * (.134 - LEASE_INT) * (1 - TAX))
    step("growth of profit 15% -> 13.0%", g1=(b["nop5"] / 345.7) ** .2 - 1)
    step("exit 18x -> 15x", ex=15)
    step("cash paid out or bought back 20% -> 70%", pay=.70)
    step("cash 1,221 -> 841", net=cash())
    step("shares 336.4 -> 345", sh=SHARES)
    print(f"  explicit model {b['p20']:.2f}; value less 35% {b['mos']:.2f}")

    print("\nfit for tools/valuation.py (USD)")
    oe = 211 * FX
    g1 = (b["cash5"] / 211) ** .2 - 1
    claims = -cash() * FX
    ex = b["nop5"] * 15 / b["cash5"]
    lo, hi = .0, .2
    for _ in range(100):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if tool(oe, g1, k, .03, ex, 1.0, claims, SHARES)[0] < b["value"] else (lo, k)
    print(f"oe {oe:.1f} g1 {g1:.4f} g2 {lo:.4f} exit {ex:.2f}", [round(x, 2) for x in tool(oe, g1, lo, .03, ex, 1.0, claims, SHARES)])

    print("\nhistory")
    yr = [2022, 2023, 2024, 2025, "2026e"]
    op = [85.1, 180.2, 211.6, 377.0, 470.0]; inc = [5.7, 11.5, 23.5, 30.9, 38.0]; exp = [6.4, 11.3, 23.1, 29.6, 33.0]
    clean = [(a + i - e) * (1 - TAX) for a, i, e in zip(op, inc, exp)]
    eq0 = [848.4, 969.5, 1074.5, 1391.8, 1632.4]; ni = [57.7, 79.6, 242.3, 203.7]
    for y, c, e in zip(yr, clean, eq0):
        print(f"  {y}: profit without currency, at 21% tax {c:.0f}; return on start equity {c / e:.1%}")
    print("  reported return:", [f"{a / b:.1%}" for a, b in zip(ni, eq0)])
    print(f"  kept 2022-25 {sum(ni):.0f}; clean profit up {clean[-1] - clean[0]:.0f} = {(clean[-1] - clean[0]) / sum(ni):.2f} per franc")
    fcf = {2019: -16.9, 2020: -37.3, 2021: -35.4, 2022: -330.0, 2023: 153.0, 2024: 379.0, 2025: 189.5}
    sbc = {2023: 27.3, 2024: 57.5, 2025: 66.6}
    print(f"  free cash after leases and interest 2019-25 {sum(fcf.values()):.0f}; 2023-25 {sum(fcf[y] for y in sbc):.0f}, less stock pay {sum(fcf[y] - sbc[y] for y in sbc):.0f}")
    print(f"  FX 2019-9M26 sum {sum([-1.9, -6.4, -14.9, -6.5, -111.4, 67.7, -173.2, 17.2]):.0f}")
    print(f"  share count 318.76 -> 334.52 in 2.75 years = {(334.52 / 318.76) ** (1 / 2.75) - 1:.2%} a year; at $28.65 = ${334.5 * .0177 * PRICE:.0f}M a year against stock pay of ${65 * FX:.0f}M")
    cv = 57.4 / .20 / (200 / 365)
    print(f"  tariffs: 57.4M paid at ~20% over ~200 days -> goods worth about {cv:.0f}M a year; 12.5% = {cv * .125:.0f}, 20% = {cv * .2:.0f}, 35% = {cv * .35:.0f}")
