"""APT: weak, base and good cases plus sensitivity (USD millions, 2026-12-24).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit is before tariff refunds, interest on cash and the India venture's income; stock pay is already an expense.
"""
PRICE = 6.49
SHARES = 10.36      # 10.263 out on Oct 29, 2026 + unvested awards and options net of what is still to be expensed or paid (~0.09)
CASH = 25.5         # Sep 30, 2026
PARKED = 2.8        # tariff refund held in accrued liabilities (~2.3) + tax on staff shares due (0.5)
NEED = 2.0          # to run the business
RESTOCK = 2.5       # stock is 17.9 against 20-25 in 2021-25; part of it has to be bought back
JV = 5.8            # books, 41.66% of Harmony, India
REFUND = 2.3 * 0.76 # after tax, if none goes back to customers or the government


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


def case(op=4.6, tax=0.24, capex=0.1, wc=0.7, g1=0.025, g2=0.025, gt=0.025, ex=11.0, keep=0.80, jv=0.5, refund=0.5, pay=0.85,
         restock=RESTOCK, mos=0.35, shares=SHARES, price=PRICE):
    """capex = yearly spending above depreciation; wc = yearly money tied up by growth; keep, jv, refund = share of each we count."""
    free = CASH - PARKED - NEED - restock
    net = free * keep + JV * jv + REFUND * refund
    oe = op * (1 - tax) - capex - wc
    value = (dcf(oe, g1, g2, gt) + net) / shares
    p20 = (ev_ret(oe, g1, pay, ex, 0.20) + net) / shares

    def money(h):   # whole purchase: cash is not handed over on day one, it stays inside and earns ~3% after tax
        end = net * 1.03 ** 5 / (1 + h) ** 5
        return ev_ret(oe, g1, pay, ex, h) + end - price * shares

    def money_mkt(h):  # same, but the market keeps pricing all cash (less the parked refund) and the venture at full value
        end = (CASH - PARKED + JV) * 1.03 ** 5 / (1 + h) ** 5
        return ev_ret(oe, g1, pay, ex, h) + end - price * shares

    return dict(oe=oe, net=net, value=value, mos=value * (1 - mos), p20=p20, buy=min(value * (1 - mos), p20), ret=bisect(money),
                ret_mkt=bisect(money_mkt))


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:52s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak", op=3.0, wc=0.0, g1=0.0, g2=0.0, gt=0.0, ex=8, keep=0.5, jv=0, refund=0)
    show("BASE")
    show("good", op=6.5, wc=1.1, g1=0.04, g2=0.03, gt=0.025, ex=13, keep=1.0, jv=1, refund=1, restock=0)
    show("last 12 months hold (op 5.2)", op=5.2)
    show("Q2-Q3 2026 pace holds (op 7.3)", op=7.3)
    show("2022-25 average (op 4.0)", op=4.0)
    show("biggest customer cut by half (op -1.8)", op=2.8)
    show("25% tariff on India, two thirds passed on (op -1.0)", op=3.6)
    show("all spare cash counted", keep=1)
    show("cash at half", keep=0.5)
    show("venture at zero", jv=0)
    show("venture at full book value", jv=1)
    show("no restocking needed", restock=0)
    show("growth ties up no money", wc=0)
    show("exit 9x", ex=9)
    show("exit 13x", ex=13)
    show("margin of safety 30%", mos=0.30)
    show("margin of safety 40%", mos=0.40)
    show("old inputs", op=4.0/0.76, capex=0, wc=0, g1=0.03, g2=0.02, gt=0.02, ex=10, keep=1.0, jv=1, refund=0, restock=0, pay=0.8, mos=0.30)
