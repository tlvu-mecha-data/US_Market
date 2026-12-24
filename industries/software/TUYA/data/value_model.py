"""Tuya (TUYA) five-year model. US$ millions, 1 ADS = 1 share. Run: python3 value_model.py

Free cash = 971.9 (30 Sep 2026) - 35 (dividend paid Jan 2027, received by the buyer)
            - 40 (left to pay on the new office, estimate) - 10 (working cash).
Owner earnings = operating profit before stock pay, last 12 months 36.5, less 7 normal stock pay, less 15% tax = 25.
"""
SH = 615.8
CASH = 971.9 - 35 - 40 - 10
PRICE = 1.49


def irr(price, flows):
    lo, hi = -0.9, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if sum(f / (1 + mid) ** t for t, f in flows) > price:
            lo = mid
        else:
            hi = mid
    return mid


def run(oe, g, g2, gt, interest, pay, mult, cash_exit, dilution, iv_cash, special=0, fee=0.008, price=PRICE):
    cash, e, sh = CASH, oe, SH
    flows = [(0.08, 0.057)]
    for y in range(1, 6):
        e *= 1 + g
        paid = pay + (special if y == 1 else 0)
        cash = cash * (1 + interest) + 0.9 * e - paid
        sh *= 1 + dilution
        flows.append((y, paid / sh - fee))
    end = (cash * cash_exit + e * mult) / sh
    flows.append((5, end))
    at20 = sum(f / 1.2 ** t for t, f in flows)
    v, x = 0, oe
    for y in range(1, 11):
        x *= 1 + (g if y <= 5 else g2)
        v += x / 1.1 ** y
    v += x * (1 + gt) / (0.10 - gt) / 1.1 ** 10
    iv = (CASH * iv_cash + 35 + v) / SH
    return dict(value=iv, value_less_40=iv * 0.6, price_for_20=at20, buy=min(iv * 0.6, at20),
                ret=irr(price, flows), end_price=end, end_cash=cash, end_oe=e, business=v / SH)


BASE = dict(oe=25, g=.08, g2=.04, gt=.02, interest=.03, pay=70, mult=5, cash_exit=1.0, dilution=.01, iv_cash=.85)
CASES = {
    "weak": {**BASE, **dict(oe=15, g=0, g2=0, gt=0, interest=.02, pay=35, mult=3, cash_exit=.75, dilution=.02, iv_cash=.60)},
    "base": BASE,
    "good": {**BASE, **dict(oe=30, g=.14, g2=.06, gt=.025, interest=.035, pay=100, mult=12, dilution=.005, iv_cash=1.0)},
    "500m special dividend": {**BASE, **dict(special=500, pay=40, iv_cash=1.0)},
}
CHANGES = {
    "cash worth 75% at the end": dict(cash_exit=.75), "growth 4%": dict(g=.04), "growth 12%": dict(g=.12),
    "end multiple 2x": dict(mult=2), "end multiple 10x": dict(mult=10), "payout 35 a year": dict(pay=35),
    "payout 150 a year": dict(pay=150), "interest 2%": dict(interest=.02), "owner earnings 20": dict(oe=20),
    "business worth nothing": dict(oe=0, mult=0),
}

if __name__ == "__main__":
    print(f"free cash {CASH:.0f} = ${CASH / SH:.2f} a share")
    for name, c in {**CASES, **{k: {**BASE, **v} for k, v in CHANGES.items()}}.items():
        r = run(**c)
        print(f"{name:28s} " + " ".join(f"{k} {v:.3f}" for k, v in r.items()))
    lo, hi = 0.3, 3
    for p in (0.90, 0.95, 1.00, 1.10, 1.20, 1.34, 1.40, 1.49):
        print(f"return at ${p:.2f}: {run(**{**BASE, 'price': p})['ret']:.1%}  weak {run(**{**CASES['weak'], 'price': p})['ret']:.1%}")
