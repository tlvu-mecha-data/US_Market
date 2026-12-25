"""BBW: weak, base and good cases, bridge from the old price, sensitivity (USD millions, 2026-12-24).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted. Leases ($129.4M) are therefore not added as debt.
No spare cash is counted: $9.7M at Oct 31, 2026, less $6.0M of buybacks since, is what the tills need.
"""
PRICE, SHARES = 19.63, 11.98    # 11,982,234 shares out on Dec 9, 2026 (10-Q cover), unvested restricted stock included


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


def case(op=35.0, tax=0.245, da=17.0, capex=18.0, g=0.01, g2=None, ex=7.5, cash=0.0, pay=0.90, oe=None,
         shares=SHARES, price=PRICE, mos=0.40):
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
    show = lambda n, **k: print(f"{n:50s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak: $13M (fiscal 2015-17 average), no growth, 6x", op=12.7, g=0.0, ex=6)
    show("BASE")
    show("good: $60M, 2% growth, 9x", op=60, g=0.02, ex=9)
    print("\nbridge")
    old = dict(oe=32.0, g=0.01, g2=0.02, ex=9, shares=12.25)
    show("old", **old)
    old.update(oe=42 * .755 - 1); show("+ profit 45 -> 42 (this year's guide)", **old)
    old.update(oe=35 * .755 - 1); show("+ full tariffs and normal bonuses 42 -> 35", **old)
    old.update(ex=7.5); show("+ exit 9x -> 7.5x", **old)
    old.update(g2=0.01); show("+ later growth 2% -> 1%", **old)
    old.update(shares=SHARES); show("+ shares 12.25 -> 11.98", **old)
    print("\nif only this changes")
    for op in (20, 27, 42, 50, 67): show(f"op {op}", op=op)
    show("growth 3%", g=0.03, g2=0.02)
    show("growth -3%", g=-0.03, g2=0.0)
    show("exit 6x", ex=6); show("exit 9x", ex=9)
    show("margin of safety 30%", mos=0.30)
    k = sum(0.90 * 1.01 ** t / 1.2 ** t for t in range(1, 6)) + 7.5 * 1.01 ** 5 / 1.2 ** 5
    need = PRICE * SHARES / k
    print(f"\nowner earnings needed for 20% a year at {PRICE}: {need:.1f} = op profit {(need + 1) / .755:.0f}")
    print("\nowner earnings multiple each spring (price x shares - cash) / net income")
    for y, p, s, c, ni in ((2022, 18.0, 15.7, 32.8, 38.5), (2023, 23.0, 14.8, 42.2, 48.0), (2024, 29.0, 14.2, 44.3, 52.8),
                           (2025, 36.0, 13.2, 27.8, 51.8), (2026, 37.0, 12.58, 26.8, 52.2)):
        print(y, round((p * s - c) / ni, 1))
