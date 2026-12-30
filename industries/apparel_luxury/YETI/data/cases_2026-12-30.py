#!/usr/bin/env python3
"""YETI fair value, 2026-12-30. USD millions.
Cash to owners and lenders each year = operating profit after stock pay and tax - money tied up by growth.
Store and office rent stays a cost, so leases are not debt. Run: python3 cases_2026-12-30.py"""
SALES0 = 1981      # 2026: 2025 sales 1,868.5 x 1.06, the company's November forecast
START = 0.120      # clean 2026: 14.9% adjusted - 1.9 stock pay - 0.4 repeated "one-time" costs - 0.4 for a full year of tariffs and dearer steel and resin [Inference]
TAX = 0.245
GROW = 0.45        # stock, unpaid bills, shops, patents and small purchases per extra dollar of sales (2021-25: 210 / 457 = 0.46)
DISC = 0.10
DEBT = 70.7
CASH_YE = 210      # 74 at Oct 3 + what the company's forecast implies for the holiday quarter, about 140 [Inference]
CASH_NEEDED = 100  # January to June uses cash [Guess]
RECALL = 19.5 * (1 - TAX)   # still owed to owners of recalled soft coolers
REFUND = 8.4 * (1 - TAX)    # tariff money still due
SHARES = 74.0      # 72.7M outstanding + stock awards

def value(growth, g2, margin, term, dip=None, disc=DISC, start=START, grow=GROW, tax=TAX, detail=False):
    """growth: one number for years 1-5, or a list of five. dip: margins for years 1-5 instead of the straight path."""
    g1 = growth if isinstance(growth, (list, tuple)) else [growth] * 5
    s, pv = SALES0, 0
    for y in range(1, 11):
        new = s * (1 + (g1[y - 1] if y <= 5 else g2))
        m = dip[y - 1] if dip and y <= 5 else start + (margin - start) * min(y, 4) / 4
        pv += (new * m * (1 - tax) - grow * (new - s)) / (1 + disc) ** y
        s = new
    nxt = s * (1 + term)
    fcf = nxt * margin * (1 - tax) - grow * (nxt - s)
    ev = pv + fcf / (disc - term) / (1 + disc) ** 10
    eq = ev - DEBT + CASH_YE - CASH_NEEDED - RECALL + REFUND
    return (ev, eq, eq / SHARES) if detail else eq / SHARES

BUST = dict(growth=[-0.12, -0.03, 0.02, 0.03, 0.03], dip=[0.065, 0.060, 0.075, 0.085, 0.09])
CASES = {  # kwargs, weight [Guess]
    "bust: cups go out of fashion, shops return stock": (dict(growth=BUST["growth"], dip=BUST["dip"], g2=0.025, margin=0.090, term=0.02), 0.18),
    "slow: cups flat in the US, abroad carries it": (dict(growth=0.03, g2=0.03, margin=0.110, term=0.025), 0.30),
    "base: 5% a year, margin creeps up": (dict(growth=0.05, g2=0.04, margin=0.127, term=0.03), 0.35),
    "good: the company's own 2030 plan": (dict(growth=0.07, g2=0.05, margin=0.148, term=0.03), 0.17),
}
def irr(price, kw):
    lo, hi = kw["term"] + 0.003, 0.40
    for _ in range(60):
        mid = (lo + hi) / 2
        if value(**kw, disc=mid) > price: lo = mid
        else: hi = mid
    return lo
if __name__ == "__main__":
    P, tot, r = 32.38, 0, 0
    for k, (kw, w) in CASES.items():
        ev, eq, v = value(**kw, detail=True); tot += w * v; i = irr(P, kw); r += w * i
        print(f"{k:52s} EV {ev:6.0f} equity {eq:6.0f} ${v:6.2f} w{w} return at {P}: {i:.1%}")
    print("weighted $%.2f; less 30%% $%.2f; less 35%% $%.2f; avg return %.1f%%" % (tot, tot * .7, tot * .65, r * 100))
    nop = SALES0 * START * (1 - TAX); print("clean 2026 operating profit %.0f, after tax %.0f, a share %.2f" % (SALES0 * START, nop, nop / SHARES))
    b = CASES["base: 5% a year, margin creeps up"][0]
    W = lambda **x: sum(w * value(**{**kw, **x}) for kw, w in CASES.values())
    print("weighted 9% / 11%:", round(W(disc=.09), 2), round(W(disc=.11), 2))
    print("weighted, margin +-1 pt:", [round(sum(w * value(**{**kw, "margin": kw["margin"] + d, "start": START + d, **({"dip": [m + d for m in kw["dip"]]} if "dip" in kw else {})}) for kw, w in CASES.values()), 2) for d in (-.01, .01)])
    print("weighted, growth free:", round(W(grow=0), 2))
    print("repeat of 2016-17 (sales -22%%, profit -2/3, margin back to 10%%): $%.2f" % value([-0.22, 0.02, 0.06, 0.05, 0.03], 0.025, 0.10, 0.02, dip=[0.05, 0.05, 0.07, 0.085, 0.10]))
    q = [(1.677, 59.66), (2.641, 37.86), (2.485, 40.24), (8.158, 36.49), (2.8, 46.47), (0.5, 40.63)]
    n = sum(a for a, _ in q); c = sum(a * b for a, b in q)
    print("buybacks %.1fM shares, $%.0fM, average $%.2f, paid above fair value $%.0fM = $%.2f a share left" % (n, c, c / n, c - n * tot, (c - n * tot) / SHARES))
    kept = 155.8 + 212.6 + 89.7 + 169.9 + 175.7 - 300
    print("kept 2020-24 $%.0fM, yearly profit +%.1f: %.1f cents a dollar" % (kept, 165.4 - 155.8, 100 * (165.4 - 155.8) / kept))
    # Vietnam and Thailand proposal: tariffs double from ~40 to ~80, half passed on
    print("weighted, 20 more tariff cost for good:", round(sum(w * value(**{**kw, "margin": kw["margin"] - .01, "start": START - .01}) for kw, w in CASES.values()), 2))
    print("stock pay counted as free (+1.9 pts):", round(sum(w * value(**{**kw, "margin": kw["margin"] + .019, "start": START + .019}) for kw, w in CASES.values()), 2))
