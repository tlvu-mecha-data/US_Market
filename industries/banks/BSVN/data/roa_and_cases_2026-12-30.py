"""Bank7: ROA without one-time items and with a normal loan-loss charge, kept-dollar test, stress, value cases for the COMBINED company
(Bank7 plus Century Bank, bought Nov 1, 2026). USD millions unless noted.
Run: python3 industries/banks/BSVN/data/roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it)
Sources: prospectus Sept 2018, 10-K FY2018-25, 10-Q Sep 2026, 8-K/A Dec 15 2026 (pro forma), FDIC call reports (certificates 4147, 28362)."""
import csv, pathlib, statistics as s
# year: net income as reported, tax paid, average assets, provision, average loans, one-time items before tax (gain +), what
# to 2018 the bank paid no company income tax: taxed here at 40% to 2017 (prospectus method) and 25% in 2018
Y = {
2008: (1.0, 0, 93, .3, 74, 0, "bank only, FDIC"), 2009: (1.3, 0, 109, .3, 82, 0, "bank only, FDIC"), 2010: (2.0, 0, 125, .8, 98, 0, "bank only, FDIC"),
2011: (15.9, 0, 183, .7, 143, 12.1, "bank only, FDIC; gain on a failed bank bought from the FDIC, about +12.1 [estimate]"),
2012: (6.8, 0, 244, .9, 206, 0, "bank only, FDIC"),
2013: (9.6, 0, 309.6, 1.1, 262, 0, ""), 2014: (10.4, 0, 431, 1.2, 337, 0, ""), 2015: (13.8, 0, 502, 2.6, 423, 0, ""), 2016: (16.8, 0, 588, 1.6, 481, 0, ""),
2017: (23.8, 0, 657, 1.2, 533, 0, ""), 2018: (25.0, .8, 737, .2, 583, 0, "taxed at 25%"),
2019: (8.2, 6.8, 798.5, 0, 655, -11.8, "shares given to managers by the family -11.8, not tax-deductible"),
2020: (19.3, 6.6, 949, 5.4, 774, 1.4, "pandemic loan fees +1.4"), 2021: (23.2, 7.8, 1048, 4.2, 935, 2.3, "pandemic loan fees +2.3"),
2022: (29.6, 9.6, 1467, 4.5, 1152, 0, ""), 2023: (28.3, 8.9, 1687.8, 21.1, 1318, 1.2, "oil wells +1.2"),
2024: (45.7, 14.7, 1722.6, 0, 1380, 3.6, "oil wells +3.6"), 2025: (43.1, 13.7, 1820.2, .7, 1505, .6, "oil wells about +0.6"),
2026: (30.6, 9.9, 1885 * .75, 0, 1622 * .75, -1.7 - 1.0, "nine months, yearly rate; oil wells -1.7, deal costs -1.0"),
}
US = {2008: .13, 2009: -.10, 2010: .65, 2011: .89, 2012: 1.00, 2013: 1.06, 2014: 1.00, 2015: 1.03, 2016: 1.03, 2017: .95, 2018: 1.35, 2019: 1.27, 2020: .72, 2021: 1.23,
      2022: 1.12, 2023: 1.10, 2024: 1.14, 2025: 1.20}
OK = {2008: 1.20, 2009: .79, 2010: 1.13, 2011: 1.18, 2012: 1.36, 2013: 1.23, 2014: 1.36, 2015: 1.34, 2016: 1.29, 2017: 1.23, 2018: 1.47, 2019: 1.24, 2020: 1.26, 2021: 1.64,
      2022: 1.41, 2023: 1.18, 2024: 1.21, 2025: 1.32}
NORMAL = .0040           # yearly loan-loss charge we call normal: average set aside 2008-25 is 0.43% of loans, written off 0.20% [Guess]
# --- combined company, Sep 30, 2026 pro forma ---
SHARES, PRICE = 10.87, 51.05       # 10.757 shares plus about 0.11 for options and share awards
LOANS, EARN, ASSETS = 2516, 3030, 3232   # assets without goodwill and intangibles
TANGIBLE, RWA = 240.8, 2841        # RWA is our estimate: Bank7 265/15.17%, Century 131/11.98%
CORE = TANGIBLE + 3.2 + 39.6 * .2433     # before bond losses, after the tax effect of intangibles
NEED, TAX = .11, .235              # core capital we ask for: about what the bank itself held in 2022-23
# margin, fees, costs, loan-loss rate, growth 1-5, 6-10, after
CASES = {"weak": (.0430, 12.0, 81.0, .0075, .03, .03, .025), "base": (.0465, 12.5, 77.5, .0040, .05, .045, .03), "good": (.0485, 13.0, 73.5, .0025, .07, .05, .03)}
WEIGHT = {"weak": .30, "base": .55, "good": .15}   # [Guess]


def value(e, c, g1, g2, gt, r, short):
    """Each year the bank keeps growth x needed capital and pays out the rest; the capital it lacks today is filled first."""
    v = -short
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g; v += (e - g * c) / (1 + r) ** t; c *= 1 + g
    return (v + (e * (1 + gt) - gt * c) / (r - gt) / (1 + r) ** 10) / SHARES


def solve(price, f):
    lo, hi = .04, .40
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) > price else (lo, m)
    return lo


if __name__ == "__main__":
    rows = []
    for y, (ni, tax, aa, prov, al, one, why) in Y.items():
        pre = ni + tax; t = .40 if y <= 2017 else .25 if y == 2018 else .245
        clean = (pre - one) * (1 - t)
        norm = (pre - one + prov - NORMAL * al) * (1 - t)
        rows.append([y, ni, round(ni / aa * 100, 2), round(pre / aa * 100, 2), round(clean / aa * 100, 2), round(norm / aa * 100, 2), round(prov / al * 100, 2), US.get(y, ""), OK.get(y, ""), why])
    with pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f); w.writerow(["year", "net_income", "roa_reported_pct", "roa_pretax_pct", "roa_taxed_without_one_time_pct", "roa_taxed_with_normal_losses_pct", "set_aside_pct_of_loans", "us_banks_roa_pct", "oklahoma_banks_roa_pct", "notes"]); w.writerows(rows)
    for r in rows: print(r)
    for a, b in ((2008, 2012), (2013, 2017), (2016, 2025), (2019, 2025), (2021, 2025)):
        q = [r for r in rows if a <= r[0] <= b]
        print(a, b, "clean avg %.2f mid %.2f min %.2f | normal losses avg %.2f mid %.2f min %.2f | US %.2f OK %.2f | set aside %.2f" % (
            s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), s.mean(r[5] for r in q), s.median(r[5] for r in q), min(r[5] for r in q), s.mean(r[7] for r in q), s.mean(r[8] for r in q), s.mean(r[6] for r in q)))
    print("core capital %.0f = %.1f%% of risk assets; wanted %.0f, short %.0f ($%.2f a share)" % (CORE, CORE / RWA * 100, NEED * RWA, NEED * RWA - CORE, (NEED * RWA - CORE) / SHARES))
    fs = {}
    for n, (m, fee, cost, ll, g1, g2, gt) in CASES.items():
        before = EARN * m + fee - cost; ni = (before - LOANS * ll) * (1 - TAX)
        fs[n] = lambda r, ni=ni, g1=g1, g2=g2, gt=gt: value(ni, NEED * RWA, g1, g2, gt, r, NEED * RWA - CORE)
        f = fs[n]
        print(f"{n}: income {EARN*m:.1f}, before losses {before:.1f}, losses {LOANS*ll:.1f}, profit {ni:.1f}, EPS {ni/SHARES:.2f}, ROA {ni/ASSETS:.2%}, on tangible {ni/TANGIBLE:.1%} | 9% {f(.09):.2f} 10% {f(.10):.2f} 11% {f(.11):.2f} | {f(.10)/(ni/SHARES):.1f}x | return at {PRICE} {solve(PRICE, f):.1%}")
        if n == "base":
            for rate, what in ((.0125, "2023 again"), (.03, "3% lost"),): b = (before - LOANS * rate) * (1 - TAX); print(f"   {what}: set aside {LOANS*rate:.0f}, EPS {b/SHARES:.2f}, ROA {b/ASSETS:.2%}")
            print(f"   stress 10% x 30% {LOANS*.03:.0f} against {before:.0f}; no capital catch-up {value(ni, CORE, g1, g2, gt, .10, 0):.2f}")
    w = lambda r: sum(WEIGHT[n] * fs[n](r) for n in fs)
    print(f"weighted 9% {w(.09):.2f} 10% {w(.10):.2f} 11% {w(.11):.2f}; 35% below {w(.10)*.65:.2f}; 30% below {w(.10)*.7:.2f}; return at price {solve(PRICE, w):.1%}, at 35% below {solve(w(.10)*.65, w):.1%}")
    # Bank7 alone, before the deal
    b7 = (1870 * .048 + 3.9 - 38 - 1636 * NORMAL) * .757; print(f"Bank7 alone, normal: {b7:.1f}, EPS {b7/9.64:.2f}, ROA {b7/1950:.2%}")
    need7 = NEED * 1755; print(f"   Bank7 alone, base growth, same capital rule: {value(b7, need7, .05, .045, .03, .10, need7 - 265) * SHARES / 9.64:.2f} a share")
    base = (EARN * .0465 + 12.5 - 77.5 - LOANS * .004) * (1 - TAX); print(f"   Century adds {base - b7:.1f} on 149.4 paid = {(base - b7) / 149.4:.1%}")
    print("kept-dollar test, profit per share 2019 to 2025: without one-time items %.1f%%, with normal losses %.1f%%" % ((4.43 - 1.99) / (15.71 - 3.12) * 100, (4.01 - 1.80) / (15.71 - 3.12) * 100))
