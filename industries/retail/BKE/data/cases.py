"""BKE: weak, base and good cases, bridge from the old price, sensitivity (USD millions, 2026-12-24).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted. Interest on cash is left out because cash is counted.
"""
PRICE, SHARES = 39.66, 51.51    # shares out incl. unvested staff stock, which also gets dividends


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


def case(op=240.0, tax=0.243, da=28.0, capex=37.0, g=0.015, g2=None, ex=9.0, cash=150.0, pay=0.95, oe=None,
         shares=SHARES, price=PRICE, mos=0.35):
    oe = oe if oe is not None else op * (1 - tax) + da - capex
    g2 = g if g2 is None else g2
    value = (dcf(oe, g, g2, g2) + cash) / shares
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + cash) / shares
    ev = price * shares - cash
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(oe=oe, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), irr=lo, ev_oe=ev / oe)


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:46s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak: 13.7% margin on $1.25B, no growth, 7x", op=171, g=0.0, ex=7, cash=100)
    show("BASE")
    show("good: $275M, 3% growth, 10x, $225M cash", op=275, g=0.03, g2=0.02, ex=10, cash=225)
    print("\nbridge")
    old = dict(oe=195, cash=272.13, g=0.03, g2=0.02, ex=10, shares=51.04)
    show("old", **old)
    old.update(oe=240 * .757 + 26 - 32); show("+ normal profit 262 -> 240", **old)
    old.update(oe=240 * .757 + 28 - 37); show("+ store spending", **old)
    old.update(cash=150); show("+ cash 272 -> 150", **old)
    old.update(g=0.015, g2=0.015); show("+ growth 3% -> 1.5%", **old)
    old.update(ex=9); show("+ exit 10x -> 9x", **old)
    old.update(shares=SHARES); show("+ unvested shares", **old)
    print("\nif only this changes")
    show("op 254 (last 12 months, no one-offs)", op=254)
    show("op 261 (fiscal 2025)", op=261.4)
    show("op 275 (as reported, one-offs in)", op=275.2)
    show("op 214 (ten-year average)", op=214.5)
    show("op 171 (pre-2020 margin)", op=171)
    show("cash all 304", cash=304.4)
    show("cash 0", cash=0)
    show("exit 7x", ex=7)
    show("exit 11x", ex=11)
    show("growth 3%", g=0.03, g2=0.02)
    show("growth 0", g=0)
    show("margin of safety 30%", mos=0.30)
    k = sum(0.95 * 1.015 ** t / 1.2 ** t for t in range(1, 6)) + 9 * 1.015 ** 5 / 1.2 ** 5
    need = (PRICE * SHARES - 150) / k
    print(f"\nowner earnings needed for 20% a year at {PRICE}: {need:.0f} = op profit {(need + 9) / .757:.0f}")
    print("floor maths: cash above ten-year low + 30% of the rest:", 304.4 - 215.9 + 0.3 * 215.9)
