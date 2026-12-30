#!/usr/bin/env python3
"""HBB fair value, 2026-12-30. USD millions.
Cash to owners each year = operating profit after tax - money tied up in stock of goods and unpaid bills by growth.
Warehouse and office rent stays a cost, so leases are not debt. Run: python3 cases_2026-12-30.py"""
SALES0 = 607       # 2026: flat on 2025, the company's November forecast
START = 0.059      # ten-year average with one-time items out, see CLEAN
TAX = 0.255
GROW, SHRINK = 0.26, 0.20   # money tied up per extra dollar of sales (goods + unpaid bills - payables were 21-33% of sales, 2021-25); less comes back when sales fall
DISC = 0.10
NET_CASH_YE = 60   # end of 2026 [Inference]: -2.7 + 45 forecast + tariff refunds 41.7 less 25% tax - dividends 6.7 - buybacks 4.4 - 3 extra marketing
CASH_NEEDED = 22   # [Guess] stock is bought months before the holidays; net debt moved ~$40M within 2025
SHARES = 13.6      # 13.44M outstanding (both classes) + awards

# operating profit with one-time items taken out
CLEAN = {2017: (612.1, 38.0 + 2.5 + 1.3), 2018: (630.1, 33.6 + 4.9), 2019: (611.8, 26.8 + 7.3 - 4.7), 2020: (603.7, 37.4 + 1.9 - 2.1),
         2021: (658.4, 31.5 + 2.9), 2022: (640.9, 38.8 - 10.0), 2023: (625.6, 35.1 - 0.9), 2024: (654.7, 43.2),
         2025: (606.9, 36.6 + 5.3 + 1.6), 2026: (607, 30.0 + 5.0)}

def value(g1, g2, margin, term, disc=DISC, start=START, grow=GROW, tax=TAX, detail=False):
    s, pv = SALES0, 0
    for y in range(1, 11):
        new = s * (1 + (g1 if y <= 5 else g2))
        m = start + (margin - start) * min(y, 5) / 5
        d = new - s
        pv += (new * m * (1 - tax) - (grow if d > 0 else SHRINK if grow else 0) * d) / (1 + disc) ** y
        s = new
    d = s * term
    fcf = s * (1 + term) * margin * (1 - tax) - (grow if d > 0 else SHRINK if grow else 0) * d
    ev = pv + fcf / (disc - term) / (1 + disc) ** 10
    eq = ev + NET_CASH_YE - CASH_NEEDED
    return (ev, eq, eq / SHARES) if detail else eq / SHARES

CASES = {  # kwargs, weight [Guess]
    "squeezed: loses shelf space to Ninja and shop brands": (dict(g1=-0.025, g2=-0.01, margin=0.040, term=0.00), 0.25),
    "flat: the last ten years again": (dict(g1=0.01, g2=0.01, margin=0.059, term=0.015), 0.35),
    "base: commercial and premium grow, margin up": (dict(g1=0.03, g2=0.025, margin=0.067, term=0.02), 0.27),
    "good: premium and commercial work": (dict(g1=0.05, g2=0.04, margin=0.082, term=0.025), 0.13),
}
def irr(price, kw):
    lo, hi = kw["term"] + 0.003, 0.40
    for _ in range(60):
        mid = (lo + hi) / 2
        if value(**kw, disc=mid) > price: lo = mid
        else: hi = mid
    return lo
if __name__ == "__main__":
    P, tot, r = 27.60, 0, 0
    for y, (s, o) in CLEAN.items(): print(y, round(o, 1), f"{o / s:.1%}")
    n = len(CLEAN); print("average clean profit %.1f, margin %.1f%%" % (sum(o for _, o in CLEAN.values()) / n, 100 * sum(o / s for s, o in CLEAN.values()) / n))
    for k, (kw, w) in CASES.items():
        ev, eq, v = value(**kw, detail=True); tot += w * v; i = irr(P, kw); r += w * i
        print(f"{k:54s} EV {ev:5.0f} equity {eq:5.0f} ${v:6.2f} w{w} return at {P}: {i:.1%}")
    print("weighted $%.2f; less 30%% $%.2f; less 35%% $%.2f; avg return %.1f%%" % (tot, tot * .7, tot * .65, r * 100))
    nop = SALES0 * START * (1 - TAX); print("normal profit %.1f, after tax %.1f, a share %.2f; EV at price %.0f = %.1fx" % (SALES0 * START, nop, nop / SHARES, P * SHARES - 38, (P * SHARES - 38) / nop))
    W = lambda **x: sum(w * value(**{**kw, **x}) for kw, w in CASES.values())
    print("weighted 9% / 11%:", round(W(disc=.09), 2), round(W(disc=.11), 2))
    print("margin -1 / +1 pt:", [round(sum(w * value(**{**kw, "margin": kw["margin"] + d, "start": START + d}) for kw, w in CASES.values()), 2) for d in (-.01, .01)])
    print("growth free:", round(W(grow=0), 2))
    print("company clean 2025 margin 7.2%% forever, 2%% growth: $%.2f" % value(0.02, 0.02, 0.072, 0.02, start=0.072))
    print("takeover at 6.0x and 7.7x of ~$41M EBITDA (35.8 + 5): $%.2f, $%.2f" % tuple((m * 40.8 + 60) / SHARES for m in (6.0, 7.7)))
    kept = 21.3 + 25.3 + 25.2 + 30.8 + 26.5 - 30.1 - 29.2
    print("kept 2021-25 %.1f; profit 24.1 (2020, continuing) to 26.5: %.1f cents; clean 23.9 to %.1f: %.1f cents" % (kept, 100 * 2.4 / kept, 26.5 + 6.9 * .745, 100 * (26.5 + 6.9 * .745 - 23.9) / kept))
    b = [(0.365, 16.33), (0.261, 11.41), (0.251, 12.26), (0.669, 21.1), (0.507, 17.75), (0.192, 19.4)]
    c = sum(a * p for a, p in b); q = sum(a for a, _ in b); print("bought back %.2fM shares, $%.1fM, average $%.2f" % (q, c, c / q))
