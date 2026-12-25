"""RAVE: weak, base and good cases plus sensitivity (USD millions, 2026-12-25).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit is before interest on cash and other income; stock pay is already an expense.
"""
PRICE = 2.45
SHARES = 14.42      # diluted, Q1 FY2027
CASH = 14.83        # cash 1.23 + Treasury bills 13.60, Sep 27, 2026
NEED = 2.0          # about equal to all liabilities (2.0)
NOL = 1.9           # $12M of old tax losses (Jun 2026) less Q1 use, x 21%, spread over ~4 years, today's value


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


def bisect(f, lo=-0.9, hi=3.0):
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return lo


def case(op=3.1, tax=0.25, over=0.05, g1=0.0, g2=0.01, gt=0.015, ex=9.0, keep=0.75, nol=NOL, pay=0.85,
         mos=0.40, shares=SHARES, price=PRICE):
    """over = depreciation above capex; keep = share of spare cash we count; pay = share of yearly cash not wasted."""
    net = (CASH - NEED) * keep + nol
    oe = op * (1 - tax) + over
    value = (dcf(oe, g1, g2, gt) + net) / shares
    p20 = (ev_ret(oe, g1, pay, ex, 0.20) + net) / shares

    def money(h):   # whole purchase: cash is not handed over on day one, it stays inside and earns ~3% after tax
        end = ((CASH - NEED) * keep * 1.03 ** 5) / (1 + h) ** 5
        return ev_ret(oe, g1, pay, ex, h) + nol + end - price * shares

    return dict(oe=oe, net=net, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), ret=bisect(money))


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:56s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak", op=2.0, g1=-0.03, g2=-0.03, gt=0.0, ex=6, keep=0.5, nol=1.5)
    show("BASE")
    show("good", op=3.6, g1=0.04, g2=0.03, gt=0.02, ex=11, keep=1.0)
    show("FY2026 profit holds in full (op 3.49)", op=3.49)
    show("supplier payments back to 4.3% of sales (op -0.68)", op=2.42)
    show("Pie Five gone (op -0.5)", op=2.6)
    show("Pizza Inn sales -5% (op -0.5)", op=2.6)
    show("all spare cash counted", keep=1)
    show("spare cash at half", keep=0.5)
    show("spare cash lost in a bad deal", keep=0)
    show("growth 3% a year", g1=0.03, g2=0.03, gt=0.025)
    show("shrinks 2% a year", g1=-0.02, g2=-0.02, gt=0.0)
    show("exit 11x", ex=11)
    show("exit 7x", ex=7)
    show("margin of safety 30%", mos=0.30)
    show("old inputs", op=2.6/0.75, over=0, g1=0, g2=.02, gt=.03, ex=10, keep=1, nol=0, pay=.9)
