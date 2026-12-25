"""VLGEA: ten-year table, weak / base / good cases and sensitivity (USD millions, 2026-12-24 price).

Same formulas as tools/valuation.py; run: python3 cases.py
Operating profit already has store rent and stock pay deducted. No interest on cash or Wakefern notes is counted.
Shares: both classes together, because each Class B share can be swapped for one Class A share.
"""
PRICE, SHARES = 35.32, 14.81            # 10.681M Class A + 4.125M Class B (10-Q cover, Nov 27, 2026)
CASH, NOTES = 115.6, 121.3              # Oct 24, 2026; $97.9M of the cash is also on deposit at Wakefern
TILL, OWED = 45.0, 8.7                  # about one week of sales to run the stores [Guess]; building work done but not paid (10-Q)
DEBT = 51.8 + 17.7 + 0.5 + 2.6          # loans, finance leases, Wakefern and related-party notes, pension
SPARE = CASH - TILL - OWED + NOTES
MOS = 0.40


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


def case(op=58.0, tax=0.32, da=37.2, capex=47.0, g=0.02, ex=10.0, cash=0.75, pay=0.85, price=PRICE, spare=SPARE):
    oe = op * (1 - tax) + da - capex
    net = spare * cash - DEBT
    value = (dcf(oe, g) + net) / SHARES
    p20 = (ev_ret(oe, g, pay, ex, 0.20) + net) / SHARES
    ev = price * SHARES - net
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_ret(oe, g, pay, ex, m) > ev else (lo, m)
    return dict(op=op, oe=oe, net=net, value=value, mos=value * (1 - MOS), p20=p20, ref=min(value * (1 - MOS), p20), irr=lo)


Y = list(range(2016, 2027))
SALES = [1634.9, 1604.6, 1615.0, 1643.5, 1804.6, 2030.3, 2061.1, 2166.7, 2236.6, 2320.7, 2405.7]
GP = [445.0, 436.8, 443.0, 456.7, 506.5, 565.0, 579.7, 616.5, 642.0, 663.0, 677.8]
OP = [44.2, 40.8, 33.5, 34.7, 30.3, 29.2, 38.9, 65.5, 62.1, 72.1, 64.3]
NI = [25.0, 22.9, 25.1, 25.5, 24.9, 20.0, 26.8, 49.7, 50.5, 56.4, 52.5]
EQ = [271.7, 286.8, 303.1, 318.7, 332.3, 341.5, 372.1, 410.2, 447.6, 492.0, 527.2]
CFO = [64.1, 46.2, 58.9, 55.8, 83.9, 52.7, 79.6, 104.5, 80.9, 93.3, 108.8]
CAPEX = [20.0, 27.7, 35.5, 28.0, 54.5, 25.2, 43.3, 46.4, 63.1, 58.8, 53.7]
DA = [24.1, 24.5, 25.0, 27.3, 31.7, 35.7, 34.7, 35.7, 35.5, 36.7, 36.6]
DIV = [12.6, 12.8, 12.9, 12.9, 13.0, 13.1, 13.0, 13.2, 13.3, 13.3, 13.3]
BUY = [1.0, 4.1, 0.6, 1.1, 4.4, 0.0, 0.6, 3.7, 2.2, 0.0, 8.2]
REB = [30.6, 30.0, 28.5, 31.4, 33.2, 43.0, 39.0, 44.0, 46.3, 49.5, 41.8]
INT = [2.5, 2.8, 3.8, 5.3, 4.1, 3.6, 4.0, 11.4, 14.8, 13.5, 12.7]
SSS = [0.0, 0.2, -0.5, 5.3, 1.8, 4.1, 3.5, 2.3, 2.1, 2.2]   # FY2017-FY2026

if __name__ == "__main__":
    for i, y in enumerate(Y):
        roe = f"{NI[i]/EQ[i-1]*100:5.1f}" if i else "  9.9"
        print(y, f"GM {GP[i]/SALES[i]*100:5.2f} op% {OP[i]/SALES[i]*100:4.2f} ROE {roe} rebates/op {REB[i]/OP[i]*100:4.0f}% CFO-capex {CFO[i]-CAPEX[i]:6.1f}")
    s = lambda a: sum(a[1:])
    print("10y sums: NI", round(s(NI), 1), "CFO", round(s(CFO), 1), "capex", round(s(CAPEX), 1), "D&A", round(s(DA), 1), "div", round(s(DIV), 1), "buy", round(s(BUY), 1), "sales", round(s(SALES)))
    kept = s(NI) - s(DIV) - s(BUY)
    print("kept", round(kept, 1), "NI gain per $", round((NI[-1] - NI[0]) / kept, 3), "op profit after 32% tax per $", round((OP[-1] - OP[0]) * 0.68 / kept, 3), "TTM", round((59.8 - OP[0]) * 0.68 / kept, 3))
    print("avg ROE", round(sum(NI[i] / EQ[i - 1] for i in range(1, 11)) * 10, 1), "avg op margin (pension charge out)", round(sum((OP[i] + (12.3 if Y[i] == 2022 else 0)) / SALES[i] for i in range(1, 11)) * 10, 2),
          "x TTM sales", round(2413 * sum((OP[i] + (12.3 if Y[i] == 2022 else 0)) / SALES[i] for i in range(1, 11)) / 10, 1))
    print("capex % sales", round(s(CAPEX) / s(SALES) * 100, 2), "last 3y FCF/yr", round(sum(CFO[-3:]) / 3 - sum(CAPEX[-3:]) / 3, 1))
    c = 1.0
    for x in SSS:
        c *= 1 + x / 100
    print("same-store sales compounded", round(c, 3), "grocery prices", round(321.643 / 238.207, 3), "volume", round(c / (321.643 / 238.207) - 1, 3))
    print("spare", SPARE, "at 75%", SPARE * .75, "debt", DEBT)
    show = lambda n, **k: print(f"{n:52s}", "  ".join(f"{a} {b:7.3f}" for a, b in case(**k).items()))
    show("weak: dispute drags on, 1.9% margin", op=46, g=0.01, ex=8, cash=0.57)
    show("BASE")
    show("good: settled, 3.0% margin", op=72, g=0.025, ex=11, cash=0.90, capex=50)
    print()
    show("old study's profit and tax (59.8 at 28%)", op=59.8, tax=0.28)
    show("store spending = depreciation", capex=37.2)
    show("store spending at the 10-year share of sales (53)", capex=53)
    show("cash and notes at full value", cash=1.0)
    show("cash and notes at 57c", cash=0.57)
    show("cash and notes at zero", cash=0.0)
    show("growth 0%", g=0.0)
    show("growth 3%", g=0.03)
    show("exit 8x", ex=8)
    show("exit 12x", ex=12)
    show("each $5M more profit", op=63)
    show("this quarter's pace (op 50)", op=50)
    k = 0.85 * sum((1.02 / 1.2) ** t for t in range(1, 6)) + 10 * (1.02 / 1.2) ** 5
    n = SPARE * .75 - DEBT
    need = (PRICE * SHARES - n) / k
    print(f"\nOE needed for 20% at {PRICE}: {need:.1f}; op {(need-37.2+47)/0.68:.1f}")
    need10 = (PRICE * SHARES - n) * 0.08 / 1.02
    print(f"OE needed for 10%: {need10:.1f}; op {(need10-37.2+47)/0.68:.1f}")
    # what one point of 'profit contribution' would cost if Village left (Stockholders' Agreement, Schedule 4)
    buys = 0.85 * 1580; r = 0.07
    print("withdrawal payment per 1% of profit contribution:", round(buys * 0.01 * sum(1 / (1 + r) ** t for t in range(1, 11))), "Big V scaled:", round(200 / 700 * 1500))
