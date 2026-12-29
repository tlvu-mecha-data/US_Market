"""Betterware (BWMX) fair value cases, 2026-12-29. Millions of Mexican pesos; answers in US dollars a share.
Run: python3 cases_2026-12-29.py

Each year, cash to owners before interest =
  EBITDA - rent paid on leases - equipment and software - extra stock and customer credit (15 centavos per extra peso of sales)
  - tax at 36% on (EBITDA - depreciation of assets we count as 'equipment and rent' - write-off of bought customer lists)
Bad debts and seller rewards are already costs in EBITDA. Rate: 12% a year in pesos on the whole company (debt included), about 16% on the shares.
Taken off at the end: bank and bond debt, staff benefits owed (after tax), less cash above a working balance,
less the part of the Jafra property sale still to be collected.
"""
FX = 19.92          # pesos per dollar, Bank of Mexico, Dec 28, 2026
SHARES = 39.485     # millions
DEBT = 1059.1 + 5910.6
CASH_FREE = 522.2 - 270.0        # 270 kept as working balance [Guess]
BENEFITS = 304.0 * 0.70
PROPERTY_DUE = 100.0             # rough: interest-free payments still due to 2027 [Guess]
CLAIMS = DEBT - CASH_FREE + BENEFITS - PROPERTY_DUE
TAX = 0.36
RENT, EQUIP, DA = 200.0, 280.0, 516.0


def value(home, jafra, tupper, gh, gj, gt, last=0.03, r=0.12, fade=5):
    """home, jafra, tupper: first-year EBITDA. gh, gj, gt: growth a year in years 1-10 (peso, before inflation is taken off)."""
    pv = 0.0
    m = dict(h=0.20, j=0.17, t=0.24)
    h, j, t = home, jafra, tupper
    cash = 0
    for y in range(1, 11):
        if y > 1:
            dh, dj, dt = h * gh, j * gj, t * gt
            extra = 0.15 * (dh / m['h'] + dj / m['j'] + dt / m['t'])
            h, j, t = h + dh, j + dj, t + dt
        else:
            extra = 0
        e = h + j + t
        scale = e / (home + jafra + tupper)
        cash = e - (RENT + EQUIP) * scale - TAX * (e - DA * scale) - extra
        pv += cash / (1 + r) ** y
    end = cash * (1 + last) / (r - last)
    return (pv + end / (1 + r) ** 10 - CLAIMS) / SHARES / FX


def yearly_return(price, **k):
    """Peso return at which the shares are worth today's price."""
    lo, hi = max(k.get('last', .03), -.02) + .005, 0.60
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(r=mid, **k) > price else (lo, mid)
    return lo


CASES = {
    "severe: goes the way of Nu Skin and old Tupperware": (0.10, dict(home=950, jafra=1200, tupper=850, gh=-.08, gj=-.07, gt=-.08, last=-.03)),
    "weak: sellers keep leaving, Tupperware fades": (0.25, dict(home=1000, jafra=1250, tupper=1000, gh=-.03, gj=-.03, gt=-.03, last=0.0)),
    "as now: profit flat in pesos": (0.25, dict(home=1150, jafra=1400, tupper=1300, gh=0, gj=0, gt=0, last=.01)),
    "base: grows with prices less one point": (0.25, dict(home=1150, jafra=1400, tupper=1300, gh=.03, gj=.025, gt=.03, last=.025)),
    "good: sellers return, Tupperware grows": (0.15, dict(home=1250, jafra=1550, tupper=1400, gh=.06, gj=.05, gt=.06, last=.035)),
}
if __name__ == "__main__":
    P = 13.68
    print(f"claims {CLAIMS:,.0f}m pesos = ${CLAIMS/FX:,.0f}M = ${CLAIMS/FX/SHARES:.2f} a share")
    fair = {}
    for r in (.11, .12, .13, .14):
        fair[r] = sum(w * value(r=r, **k) for w, k in CASES.values())
    for n, (w, k) in CASES.items():
        print(f"{n:52s} {w:.0%} ${value(**k):6.2f}  peso return at ${P}: {yearly_return(P, **k):.1%}")
    for r, f in fair.items():
        print(f"rate {r:.0%}: fair ${f:.2f}; less 30% ${f*.7:.2f}; less 40% ${f*.6:.2f}")
    b = CASES["base: grows with prices less one point"][1]
    for d in (-600, -300, 0, 300):
        k = dict(b); k["tupper"] = b["tupper"] + d
        print("Tupperware EBITDA", k["tupper"], round(value(**k), 2))
