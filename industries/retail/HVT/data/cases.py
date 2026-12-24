"""HVT: weak, base and good cases plus sensitivity (USD millions, 2026-12-24).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has stock pay and all store rent deducted. No interest on cash is counted.
"""
PRICE, SHARES = 21.68, 16.14    # 15.594M shares of both classes (Nov 3, 2026) + 0.55M for unvested stock pay (Q3 2026 10-Q)
CASH = 120.3 - 46.2 - 9.9       # cash less customers' deposits less the computer order due Q1 2027
MOS = 0.35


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


def case(op=31.0, tax=0.26, da=24.5, capex=28.0, g=0.01, ex=10.0, cash=CASH, pay=0.90, price=PRICE):
    oe = op * (1 - tax) + da - capex
    value = (dcf(oe, g) + cash) / SHARES
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + cash) / SHARES
    ev = price * SHARES - cash
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(op=op, oe=oe, cash=cash, value=value, mos=value * (1 - MOS), p20=p20, buy=min(value * (1 - MOS), p20), irr=lo)


if __name__ == "__main__":
    pretax_out = [45.8, 43.2, 40.4, 27.4, 20.1, 21.7, 21.9]
    print("average of the seven years outside the boom:", round(sum(pretax_out) / 7, 1))
    sales, gm, var, fixed = 793, 0.609, 0.193, 308
    print("2026 without refunds:", round(sales * (gm - var) - fixed, 1), "break-even sales:", round(fixed / (gm - var)),
          "profit per 1% of sales:", round(sales * 0.01 * (gm - var), 1))
    show = lambda n, **k: print(f"{n:44s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak: this year is the new normal", op=20, g=0.0, ex=8, capex=26, cash=50)
    show("BASE")
    show("good: housing recovers, 5.5% margin", op=48, g=0.025, ex=11, capex=30, da=26, cash=74)
    print()
    show("old study's $40M profit", op=40)
    show("this year's profit without refunds (22)", op=22)
    show("company's planned $34M of spending", capex=34)
    show("capex = depreciation", capex=24.5)
    show("growth 2%", g=0.02)
    show("growth 0%", g=0.0)
    show("only $40M of cash reaches owners", cash=40)
    show("deposits counted as ours", cash=120.3 - 9.9)
    show("exit 8x", ex=8)
    show("exit 12x", ex=12)
    show("each $5M more profit", op=36)
    k = 0.9 * sum((1.01 / 1.2) ** t for t in range(1, 6)) + 10 * (1.01 / 1.2) ** 5
    need = (PRICE * SHARES - CASH) / k
    print(f"\nowner earnings needed for 20% a year at {PRICE}: {need:.1f}; operating profit {(need-24.5+28)/0.74:.1f}")
    need10 = (PRICE * SHARES - CASH) * 0.09 / 1.01
    print(f"owner earnings needed for 10% a year: {need10:.1f}; operating profit {(need10+3.5)/0.74:.1f}")
