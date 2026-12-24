"""Yalla (YALA) five-year model. US$ millions, 1 ADS = 1 share. Run: python3 value_model.py

Shares = 149.5 in issue (Q3 2026 average) + 29.8 staff options at a $0.29 strike, net of what they pay in = 177.
Free cash = 912.1 (30 Sep 2026: cash, deposits, short- and long-term investments) - 40 working cash.
Owner earnings = normal operating profit 77 (last 12 months 95.2, less more game marketing) less 9% UAE tax = 70.
Stock pay is already taken out of that profit and all options are in the share count, so no extra dilution is added.
Interest is left out of owner earnings and earned on the cash instead, so the cash is counted once.
"Paid" = buybacks (or dividends) a year, treated as money in the holder's hand.
"""
SH = 177.0
CASH = 912.1 - 40
PRICE = 5.98


def irr(price, flows):
    lo, hi = -0.9, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if sum(f / (1 + mid) ** t for t, f in flows) > price:
            lo = mid
        else:
            hi = mid
    return mid


def run(oe, g, g2, gt, interest, pay, mult, cash_exit, iv_cash, special=0, keep=0.9, price=PRICE):
    cash, e, flows = CASH, oe, []
    for y in range(1, 6):
        e *= 1 + g
        paid = pay + (special if y == 1 else 0)
        cash = cash * (1 + interest) + keep * e - paid
        flows.append((y, paid / SH))
    end = (cash * cash_exit + e * mult) / SH
    flows.append((5, end))
    at20 = sum(f / 1.2 ** t for t, f in flows)
    v, x = 0, oe
    for y in range(1, 11):
        x *= 1 + (g if y <= 5 else g2)
        v += x / 1.1 ** y
    v += x * (1 + gt) / (0.10 - gt) / 1.1 ** 10
    iv = (CASH * iv_cash + v) / SH
    return dict(value=iv, value_less_40=iv * 0.6, price_for_20=at20, buy=min(iv * 0.6, at20),
                ret=irr(price, flows), end_price=end, end_cash=cash, end_oe=e, business=v / SH)


BASE = dict(oe=70, g=.02, g2=.02, gt=0, interest=.03, pay=40, mult=4, cash_exit=1.0, iv_cash=.85)
CASES = {
    "weak": dict(oe=45, g=-.05, g2=-.05, gt=-.05, interest=.025, pay=20, mult=2, cash_exit=.65, iv_cash=.60),
    "base": BASE,
    "good": dict(oe=90, g=.08, g2=.04, gt=.02, interest=.035, pay=100, mult=10, cash_exit=1.0, iv_cash=1.0),
    "500m special dividend": {**BASE, **dict(special=500, iv_cash=1.0)},
}
CHANGES = {
    "cash worth 75% at the end": dict(cash_exit=.75), "growth 0%": dict(g=0, g2=0), "growth 6%": dict(g=.06),
    "end multiple 2x": dict(mult=2), "end multiple 8x": dict(mult=8), "paid 10 a year": dict(pay=10),
    "paid 100 a year": dict(pay=100), "interest 2%": dict(interest=.02), "owner earnings 50": dict(oe=50),
    "owner earnings 87 (last 12 months)": dict(oe=87), "business worth nothing": dict(oe=0, mult=0),
}

if __name__ == "__main__":
    print(f"free cash {CASH:.0f} = ${CASH / SH:.2f} a share; all cash ${912.1 / SH:.2f}")
    for name, c in {**CASES, **{k: {**BASE, **v} for k, v in CHANGES.items()}}.items():
        r = run(**c)
        print(f"{name:36s} " + " ".join(f"{k} {v:.3f}" for k, v in r.items()))
    for p in (3.5, 4.0, 4.5, 5.0, 5.42, 5.98):
        print(f"return at ${p:.2f}: {run(**{**BASE, 'price': p})['ret']:.1%}  weak {run(**{**CASES['weak'], 'price': p})['ret']:.1%}  good {run(**{**CASES['good'], 'price': p})['ret']:.1%}")
