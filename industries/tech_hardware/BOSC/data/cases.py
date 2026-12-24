"""BOSC: weak, base and good cases plus sensitivity (USD millions, 2026-12-24).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit is before currency gains, interest on cash and stock-reserve releases; stock pay is already an expense.
Tax is the full Israeli 23%; old tax losses are a separate one-time value, so they are not counted for ever.
"""
PRICE = 3.85
SHARES = 7.3    # 7.10 out on Oct 20, 2026 + net effect of 0.228 warrants at $2.20 and 0.126 options at ~$3.0 (~0.13) + ~0.07 new awards
CASH, NEED, DEBT = 11.4, 3.0, 2.4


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


def case(op=3.2, tax=0.23, wc=0.35, g1=0.04, g2=0.03, gt=0.025, ex=9.0, keep=0.75, losses=2.0, pay=0.75, shares=SHARES, price=PRICE):
    """keep = share of free cash (above NEED) we count; wc = yearly money tied up in customers' bills and stock as sales grow."""
    net = (CASH - NEED) * keep + losses - DEBT
    oe = op * (1 - tax) - wc
    value = (dcf(oe, g1, g2, gt) + net) / shares
    p20 = (ev_ret(oe, g1, pay, ex, 0.20) + net) / shares
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g1, pay, ex, m) > price * shares - net else (lo, m)
    return dict(oe=oe, net=net, value=value, mos=value * 0.6, p20=p20, buy=min(value * 0.6, p20), irr=lo)


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:44s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak", op=1.8, wc=0.0, g1=0.0, g2=0.0, gt=0.0, ex=6, keep=0.4, losses=1.0)
    show("BASE")
    show("good", op=4.4, wc=0.5, g1=0.07, g2=0.04, gt=0.03, ex=11, keep=1.0, losses=3.4)
    show("defense back to 2023-24 (op 2.2)", op=2.2)
    show("shekel 10% stronger (op -0.85)", op=2.35)
    show("shekel 10% weaker (op +0.85)", op=4.05)
    show("cash counted at zero", keep=0)
    show("all cash above 3 counted", keep=1)
    show("no working capital for growth", wc=0)
    show("no value for old tax losses", losses=0)
    show("tax 10% for ever, as before", tax=0.10, losses=0)
    show("exit 7x", ex=7)
    show("exit 11x", ex=11)
    show("growth 7%", g1=0.07, wc=0.55)
    show("shares +10% for a deal, no gain", shares=SHARES * 1.1)
    show("old study's inputs", op=2.9, tax=0.10, wc=0, g1=0.06, g2=0.03, gt=0.03, ex=10, keep=1, losses=0, pay=0.6, shares=7.21)
