"""InMode (INMD) five-year model. US$ millions. Run: python3 cases.py

Shares: 58.2 diluted (57.54 in issue Sep 30, 2026 + options and share awards).
Spare cash = 512.7 (Sep 30, 2026: cash, deposits, securities) - 40 to run the business. No debt.
Owner earnings = normal operating profit after stock pay, less ~15.5% tax. Interest is left out and earned on the cash instead.
"pay" = buybacks (or dividends) a year, treated as money in the holder's hand; the cash not paid stays inside.
"deal" = cash spent on a purchase in year 2; "deal_worth" = what $1 of it is worth afterwards.
"""
SH, SPARE, PRICE = 58.2, 512.7 - 40, 12.22


def irr(price, flows):
    lo, hi = -0.9, 3.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sum(f / (1 + m) ** t for t, f in flows) > price else (lo, m)
    return m


def run(op, tax, g, g2, gt, interest, pay, mult, cash_exit, iv_cash, deal=0, deal_worth=1.0, price=PRICE, r=0.10):
    oe0 = op * (1 - tax)
    cash, e, flows = SPARE, oe0, []
    for y in range(1, 6):
        e *= 1 + g
        cash = cash * (1 + interest) + e - pay - (deal if y == 2 else 0)
        flows.append((y, pay / SH))
    end = (cash * cash_exit + deal * deal_worth + e * mult) / SH
    flows.append((5, end))
    at20 = sum(f / 1.2 ** t for t, f in flows)
    v, x = 0, oe0
    for y in range(1, 11):
        x *= 1 + (g if y <= 5 else g2)
        v += x / (1 + r) ** y
    v += x * (1 + gt) / (r - gt) / (1 + r) ** 10
    value = (SPARE * iv_cash + v) / SH
    return dict(oe=oe0, value=value, less40=value * 0.6, at20=at20, buy=min(value * 0.6, at20), ret=irr(price, flows),
                end=end, cash5=cash, business=v / SH)


BASE = dict(op=57, tax=.155, g=0, g2=.01, gt=.01, interest=.03, pay=90, mult=7, cash_exit=.85, iv_cash=.85)
CASES = {
    "weak: profit fades, bad $300M deal": dict(op=40, tax=.17, g=-.05, g2=-.03, gt=-.03, interest=.03, pay=50, mult=4, cash_exit=.70, iv_cash=.55, deal=300, deal_worth=.4),
    "BASE": BASE,
    "good: back to 2025 profit": dict(op=85, tax=.15, g=.04, g2=.03, gt=.02, interest=.03, pay=120, mult=10, cash_exit=1.0, iv_cash=1.0),
}
CHANGES = {
    "op profit 65.8 (last 12 months)": dict(op=65.8), "op profit 45": dict(op=45),
    "growth +3%": dict(g=.03, g2=.02), "growth -5%": dict(g=-.05, g2=-.02),
    "exit 5x": dict(mult=5), "exit 9x": dict(mult=9),
    "cash worth 65% in five years": dict(cash_exit=.65, iv_cash=.65), "cash at full value": dict(cash_exit=1.0, iv_cash=1.0),
    "$150M a year paid out": dict(pay=150), "$40M a year paid out": dict(pay=40),
    "$300M deal worth half": dict(deal=300, deal_worth=.5),
    "business worth nothing": dict(op=0, mult=0),
    "11% discount rate": dict(r=.11),
}

if __name__ == "__main__":
    print(f"spare cash {SPARE:.0f} = ${SPARE / SH:.2f} a share; all cash ${512.7 / SH:.2f}")
    for n, c in {**CASES, **{k: {**BASE, **v} for k, v in CHANGES.items()}}.items():
        print(f"{n:36s}", " ".join(f"{a} {b:.3f}" for a, b in run(**c).items()))
    for p in (8, 8.5, 9, 9.5, 10.51, 12.22):
        print(f"return at ${p:.2f}: base {run(**{**BASE, 'price': p})['ret']:.1%} weak {run(**{**CASES['weak: profit fades, bad $300M deal'], 'price': p})['ret']:.1%} good {run(**{**CASES['good: back to 2025 profit'], 'price': p})['ret']:.1%}")
    # PFIC arithmetic: cash and securities / (market value + liabilities), quarter ends
    q = [("Mar25", 512.9, 17.74, 63.2, 85.3), ("Jun25", 510.7, 14.44, 63.2, 79.9), ("Sep25", 532.3, 14.90, 63.2, 81.2), ("Dec25", 555.3, 14.69, 63.4, 83.2),
         ("Mar26", 537.2, 13.68, 60.5, 89.6), ("Jun26", 501.1, 14.62, 57.5, 91.2), ("Sep26", 512.7, 14.17, 57.5, 89.3), ("Dec26 est", 520, 12.22, 57.5, 89)]
    s = [c / (p * n + l) for _, c, p, n, l in q]
    print("cash share of market-value assets:", " ".join(f"{a[0]} {b:.0%}" for a, b in zip(q, s)), f"avg25 {sum(s[:4]) / 4:.0%} avg26 {sum(s[4:]) / 4:.0%}")
