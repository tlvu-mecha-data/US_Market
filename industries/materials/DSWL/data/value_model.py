"""Deswell (DSWL) five-year model. US$ millions, 15.885239M shares, no options. Run: python3 value_model.py

Pile = 77.1 on 30 Sep 2026 (cash 22.4, time deposits 14.5, listed shares 36.5, Treasury bills 3.7)
       - 1.6 dividend paid 23 Dec 2026 - 5 the factories need day to day = 70.5.
OE   = what the factories and the rented space earn after tax for the owner, without interest, dividends on
       shares or trading gains. Those are earned by the pile instead, so nothing is counted twice.
       Base 2.0: operating profit 2.0 (ten-year average) + net rent 0.35 - tax 0.35 = 2.0; depreciation is ~1.0
       above spending on equipment, left out because the machines are old and spending has been cut [Inference].
"paid" = dividends a year, in the holder's hand. "exit" = what the market pays per dollar of pile in year 5.
Today's price pays about 50 cents per dollar of pile after 6x for the factories.
"""
SH = 15.885239
PILE = 77.1 - 1.6 - 5
PRICE = 2.97

# Worth of the pile to an outside holder, by place [Inference]. March 2026 split of cash and deposits (54% mainland,
# 46% Hong Kong and Macau) carried to September.
CASHDEP = 22.4 + 14.5
MAIN = CASHDEP * 23.0 / 42.6
HKM = CASHDEP - MAIN - 1.6
PLACES = {  # amount: (weak, base, good) share of face value
    "mainland cash, less 5 the factories need": (MAIN - 5, .15, .40, .85),
    "Hong Kong and Macau cash": (HKM, .70, .90, 1.0),
    "Treasury bills": (3.7, .70, .90, 1.0),
    "listed shares, names not published": (36.5, .45, .75, .95),
}


def irr(price, flows):
    lo, hi = -0.95, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if sum(f / (1 + mid) ** t for t, f in flows) > price:
            lo = mid
        else:
            hi = mid
    return mid


def run(oe, grow, paid, exit, mult, oe_mult, col, first=0, price=PRICE):
    pile, flows = PILE, []
    for y in range(1, 6):
        out = paid + (first if y == 1 else 0)
        pile = pile * (1 + grow) + oe - out
        flows.append((y, out / SH))
    end = (pile * exit + oe * mult) / SH
    flows.append((5, end))
    at20 = sum(f / 1.2 ** t for t, f in flows)
    iv = (sum(v[0] * v[col] for v in PLACES.values()) + oe * oe_mult) / SH
    return dict(value=iv, less_45=iv * .55, price_for_20=at20, buy=min(iv * .55, at20), ret=irr(price, flows),
                end_price=end, end_pile=pile, paid_5y=sum(f for _, f in flows[:-1]))


# oe_mult: worth today of a factory business that never grows, at a 10% rate = 10x
BASE = dict(oe=2.0, grow=.04, paid=4.8, exit=.50, mult=6, oe_mult=10, col=2)
CASES = {
    "weak": dict(oe=0.0, grow=.00, paid=3.2, exit=.35, mult=0, oe_mult=0, col=1),
    "base": BASE,
    "good": dict(oe=3.0, grow=.06, paid=8.0, exit=.75, mult=8, oe_mult=10, col=3),
    "base + $2 a share special": {**BASE, "first": 2 * SH},
}
CHANGES = {
    "market pays 35c per $1 of pile": dict(exit=.35), "market pays 65c": dict(exit=.65), "market pays 80c": dict(exit=.80),
    "pile earns 0%": dict(grow=0), "pile earns 7%": dict(grow=.07),
    "factories earn 0": dict(oe=0, mult=0), "factories earn 3": dict(oe=3),
    "dividend 0.20 a share": dict(paid=3.18), "dividend 0.40 a share": dict(paid=6.35),
}


def after_tax(case, rate=.24, top=.37, price=PRICE):
    """Default PFIC rules, bought today, sold in year 5. Dividends all taxed at the holder's own rate; the gain at the
    top rate (own rate for the last year's share). The IRS interest charge is left out, so this flatters it a little."""
    r = run(**{**case, "price": price})
    pay = case["paid"] / SH
    gain = max(0, r["end_price"] - price)
    tax = gain * (.8 * top + .2 * rate)
    return irr(price, [(y, pay * (1 - rate)) for y in range(1, 6)] + [(5, r["end_price"] - tax)])


if __name__ == "__main__":
    print(f"pile {PILE:.1f} = ${PILE/SH:.2f} a share; all ${77.1/SH:.2f}; mainland {MAIN:.1f}, HK+Macau after dividend {HKM:.1f}")
    print("market pays per $1 of pile today:", round((PRICE * SH - 2.0 * 6) / PILE, 2))
    for n, c in {**CASES, **{k: {**BASE, **v} for k, v in CHANGES.items()}}.items():
        print(f"{n:34s} " + " ".join(f"{k} {v:.3f}" for k, v in run(**c).items()))
    for n in ("weak", "base", "good"):
        print("after US tax, default PFIC rules:", n, f"{after_tax(CASES[n]):.1%}")
    for p in (1.8, 2.0, 2.1, 2.2, 2.57, 2.97):
        print(p, " ".join(f"{n} {run(**{**CASES[n], 'price': p})['ret']:.1%}" for n in ("weak", "base", "good")))
