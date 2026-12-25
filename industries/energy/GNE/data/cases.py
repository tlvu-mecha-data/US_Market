"""GNE: weak, base and good cases plus sensitivity (USD millions, 2026-12-25).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit is before interest and investment gains; stock pay is already an expense.
"""
PRICE = 18.65
SHARES = 26.2       # diluted, Q3 2026

# Sep 30, 2026 balance sheet (10-Q)
CASH = 185.2 + 9.9          # cash (Treasury bills inside) + Treasury bills shown apart
TAX_OWED = 17.4             # income taxes payable, mostly from undoing the insurance write-offs
CERTS = 33.2 - 17.9         # renewable certificates owed less those already held
REBATES = 9.7               # promised to customers
BUFFER = 40.0               # [Guess] one bad winter or storm (2014, 2021) plus supplier collateral
DEBT = 6.7                  # solar loan
STOCKS = 9.9 + 15.7         # public shares + private funds; counted at half


def spare(legal=10.0):
    """Cash that is really free, before the haircut for how it has been used."""
    return CASH - TAX_OWED - CERTS - REBATES - BUFFER - DEBT - legal + 0.5 * STOCKS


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


def case(retail=40.0, corp=9.5, other=-2.5, tax=0.28, over=-1.0, floatint=1.2, g1=0.01, g2=0.01, gt=0.01,
         ex=9.0, keep=0.70, legal=10.0, pay=0.80, mos=0.40, shares=SHARES, price=PRICE):
    """over = depreciation less upkeep spending; floatint = after-tax interest on the buffer cash the business must hold;
    keep = share of spare cash we count; pay = share of yearly cash not lost on side ventures."""
    op = retail - corp + other
    oe = op * (1 - tax) + over + floatint
    net = spare(legal) * keep
    value = (dcf(oe, g1, g2, gt) + net) / shares
    p20 = (ev_ret(oe, g1, pay, ex, 0.20) + net) / shares

    def money(h):   # the spare cash is not handed over on day one; it stays inside and earns ~2.5% after tax
        end = (net * 1.025 ** 5) / (1 + h) ** 5
        return ev_ret(oe, g1, pay, ex, h) + end - price * shares

    return dict(op=op, oe=oe, net=net, value=value, mos=value * (1 - mos), p20=p20,
                buy=min(value * (1 - mos), p20), ret=bisect(money))


if __name__ == "__main__":
    show = lambda n, **k: print(f"{n:52s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    print("spare cash before haircut", round(spare(), 1))
    show("weak", retail=28, other=-4, g1=-0.03, g2=-0.03, gt=0.0, ex=6, keep=0.5, legal=30, pay=0.7)
    show("BASE")
    show("good", retail=50, corp=9, other=3, g1=0.03, g2=0.02, gt=0.02, ex=11, keep=0.9, legal=5, pay=0.9)
    show("retail 35 (ten-year middle)", retail=35)
    show("retail 45 (2025 level)", retail=45)
    show("Massachusetts lost (retail -8)", retail=32)
    show("all spare cash counted", keep=1.0)
    show("spare cash counted at half", keep=0.5)
    show("Finland claim lost in full (47)", legal=57)
    show("shrinks 3% a year", g1=-0.03, g2=-0.03, gt=0.0)
    show("grows 3% a year", g1=0.03, g2=0.03, gt=0.02)
    show("exit 11x", ex=11)
    show("exit 7x", ex=7)
    show("margin of safety 30%", mos=0.30)
    show("old inputs", retail=30/0.72 + 12.0, over=0, floatint=0, g1=.03, g2=.025, gt=.02, ex=11, keep=1.0, mos=.3)
