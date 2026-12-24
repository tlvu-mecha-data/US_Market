"""NATR: weak, base and good cases plus sensitivity (USD millions, 2026-12-24).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay deducted. No currency gains, no interest on cash.
"""
PRICE, SHARES = 10.39, 18.3     # 17.33 out on Oct 23, 2026 + ~1.0 of the 1.44 unvested stock awards (rest withheld for tax)


def cash_free(china=0.5, abroad=0.9, need=25.0):
    """Sep 30, 2026 cash 89.4: US 13.3, abroad 76.1. China 41.1 is the Dec 31, 2025 figure (later split not published)."""
    return 13.3 + 41.1 * china + (76.1 - 41.1) * abroad - need - 1.0 - 0.8   # JV instalment, legal accrual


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


def case(op=20.0, tax=0.40, da=2.0, g1=0.01, g2=0.02, gt=0.02, ex=8.0, cash=None, pay=0.75, shares=SHARES, price=PRICE):
    cash = cash_free() if cash is None else cash
    oe = op * (1 - tax) + da
    value = (dcf(oe, g1, g2, gt) + cash) / shares
    p20 = (ev_ret(oe, g1, pay, ex, 0.20) + cash) / shares
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g1, pay, ex, m) > price * shares - cash else (lo, m)
    return dict(oe=oe, cash=cash, value=value, mos=value * 0.6, p20=p20, buy=min(value * 0.6, p20), irr=lo)


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:42s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    print("free cash", round(cash_free(), 1))
    show("weak", op=13, tax=0.45, da=1, g1=-0.02, g2=0.0, gt=0.0, ex=6, cash=cash_free(0.25, 0.8, 30))
    show("BASE")
    show("good", op=27, tax=0.35, da=3, g1=0.03, g2=0.03, gt=0.025, ex=10, cash=cash_free(0.8, 0.95, 20))
    show("China business worth nothing (op -5)", op=15)
    show("China cash counted at zero", cash=cash_free(0))
    show("all cash above 25 counted", cash=89.4 - 25)
    show("dollar 10% stronger (op -20.7%)", op=20 * (1 - 0.207))
    show("tax 32% as before", tax=0.32)
    show("tax 50%", tax=0.50)
    show("op profit 25 (last 12 months)", op=25.6)
    show("exit 6x", ex=6)
    show("exit 10x", ex=10)
    show("plan shares all issued (20.3m)", shares=20.3)
    show("5% discontinued growth: g 4%", g1=0.04)
