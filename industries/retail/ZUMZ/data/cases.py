"""ZUMZ: weak, base and good cases plus sensitivity (USD millions, 2026-12-24).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted. No interest on cash.
Tax is charged on the US profit alone, because the losses abroad have given no tax relief.
"""
PRICE, SHARES = 11.27, 15.27    # 15,266,406 shares out on Nov 28, 2026, unvested stock included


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


def case(us=26.0, abroad=-16.0, tax=0.26, da=18.8, capex=14.0, g=0.0, ex=7.0, cash=45.0, one_off=0.0, pay=0.8, price=PRICE):
    oe = us + abroad - us * tax + da - capex
    cash -= one_off
    value = (dcf(oe, g, g, g) + cash) / SHARES
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + cash) / SHARES
    ev = price * SHARES - cash
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(op=us + abroad, oe=oe, cash=cash, value=value, mos=value * 0.6, p20=p20, buy=min(value * 0.6, p20), irr=lo)


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:44s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak: this year becomes normal", us=17, abroad=-17, ex=5, cash=30)
    show("BASE")
    show("good: 3.4% margin, loss abroad halved", us=40, abroad=-8, capex=16, g=0.02, ex=8, cash=60)
    print()
    show("FY2025 repeats (op 17)", us=35, abroad=-18)
    show("abroad closed, $50M closing bill", abroad=0, one_off=50)
    show("loss abroad 10", abroad=-10)
    show("all $60M spare cash counted", cash=60)
    show("no spare cash", cash=0)
    show("exit 5x", ex=5)
    show("exit 9x", ex=9)
    show("capex 18.8 = depreciation", capex=18.8)
    show("sales fade 2% a year", g=-0.02)
    show("each $5M of US profit", us=31)
    k = 0.8 * sum(1.2 ** -t for t in range(1, 6)) + 7 / 1.2 ** 5
    need = (PRICE * SHARES - 45) / k
    print(f"\nowner earnings needed for 20% a year at {PRICE}: {need:.1f}; priced in at 10%: {(PRICE*SHARES-45)*0.10:.1f}")
