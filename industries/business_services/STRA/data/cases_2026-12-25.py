"""STRA: weak, base and good cases built from the three segments (USD millions, 2026-12-25).

Same formulas as tools/valuation.py. Run: python3 cases_2026-12-25.py. All forecasts are [Inference].
Segment profit is after stock pay, rent and depreciation. Interest on cash is left out because cash is counted on its own.
"""
PRICE, SHARES = 50.85, 21.461        # Dec 24 close; Q3 2026 adjusted diluted average (10-Q)
CASH, BACKPAY, NEED = 138.6, 13.9 * 0.7, 60.0   # Sep 30, 2026; Torrens back pay booked but not yet paid, after tax; tuition paid ahead
TAX = 0.29

# 2026 estimate = nine months 2026 + (year 2025 - nine months 2025)
E26 = dict(us=79.9 + 101.9 - 73.6, ets=57.4 + 58.8 - 44.8, au=9.8 + 13.9 + 35.5 - 23.1)


def path(us27, ets27, au27, us_g, ets_g, au_g, restr, capex_gap=0.0):
    """Owner earnings 2027-2036. *_g: list of 9 yearly growth rates for 2028-2036."""
    us, ets, au, out = us27, ets27, au27, []
    for t in range(10):
        if t:
            us *= 1 + us_g[t - 1]; ets *= 1 + ets_g[t - 1]; au *= 1 + au_g[t - 1]
        out.append((us + ets + au - restr) * (1 - TAX) - capex_gap)
    return out


def case(p, gt, ex, claims=0.0, pay=0.95, mos=0.40, r=0.10, h=0.20):
    net = CASH - BACKPAY - NEED - claims
    pv = sum(x / (1 + r) ** (i + 1) for i, x in enumerate(p)) + p[9] * (1 + gt) / (r - gt) / (1 + r) ** 10
    ev = lambda q: sum(p[i] * pay / (1 + q) ** (i + 1) for i in range(5)) + p[4] * ex / (1 + q) ** 5
    v, p20 = (pv + net) / SHARES, (ev(h) + net) / SHARES
    lo, hi = -0.9, 2.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (ev(m) + net) / SHARES > PRICE else (lo, m)
    return dict(y2027=p[0], y2031=p[4], y2036=p[9], value=v, after_mos=v * (1 - mos), p20=p20, buy=min(v * (1 - mos), p20), ret=lo * 100)


# Base: 2027 as management guides (flat revenue, costs +2%, margins down). 2029-30: some Capella graduate programs lose loans.
BASE = path(86, 75, 29, [.02, -.09, -.07, .01, .02, .02, .02, .02, .02], [.05] * 4 + [.03] * 5, [.03] * 9, 12)
# Weak: counseling and other graduate programs shrink hard, Strayer keeps falling, Torrens stays weak; Sophia only offsets a little.
WEAK = path(80, 70, 22, [-.08, -.25, -.20, -.05, 0, 0, 0, 0, 0], [.02, -.03, -.03] + [.01] * 6, [0] * 9, 15)
# Good: no program problem, new US students grow, Sophia keeps growing, Australia back in 2028.
GOOD = path(95, 78, 33, [.05] * 4 + [.03] * 5, [.09] * 4 + [.05] * 5, [.08] * 4 + [.04] * 5, 8)

if __name__ == "__main__":
    show = lambda n, d: print(f"{n:46s}", "  ".join(f"{k} {v:6.1f}" if k[0] == 'y' or k == 'ret' else f"{k} {v:6.2f}" for k, v in d.items()))
    print("2026 estimate by segment:", {k: round(v, 1) for k, v in E26.items()}, "sum", round(sum(E26.values()), 1))
    show("weak (claims cost 60, sells at 6x)", case(WEAK, 0.0, 6, 60))
    show("BASE (sells at 8x, as today)", case(BASE, 0.02, 8))
    show("good (sells at 11x)", case(GOOD, 0.025, 11))
    show("base, exit 6x", case(BASE, 0.02, 6))
    show("base, exit 10x", case(BASE, 0.02, 10))
    show("base, claims cost 100", case(BASE, 0.02, 8, 100))
    show("base, all cash spare", case(BASE, 0.02, 8, -NEED))
    show("base, leases counted as debt too", case(BASE, 0.02, 8, 102.9))
    show("base, no Capella loss of loans", case(path(86, 75, 29, [.02] * 9, [.05] * 4 + [.03] * 5, [.03] * 9, 12), 0.02, 8))
    for u in (50, 25, 0):
        k = u / 86
        show(f"US schools earn {u} for good", case(path(u, 75 * (1 - .25 * (1 - k)), 29, [0] * 9, [.03] * 9, [.03] * 9, 12), 0.02, 8))
    print("probability-weighted value 30/50/20:", round(.3 * case(WEAK, 0., 6, 60)['value'] + .5 * case(BASE, .02, 8)['value'] + .2 * case(GOOD, .025, 11)['value'], 2))
