"""Westamerica: ROA without one-time items against US banks of $1-10B, and the value cases. USD millions unless noted.
Run: python3 industries/banks/WABC/data/roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it)
Net income and ROA: 10-K FY2006-2025. Peer group: FDIC totals (same table as the City Holding study)."""
import csv, pathlib, statistics as s
T0, T1 = 0.42, 0.2956   # tax on one-time items before / after the 2018 tax cut (federal + California; the second is what the 10-Q uses)
# year: net income, reported ROA %, one-time items before tax (gain +), one-time items after tax (gain +), what
Y = {
2006: (98.8, 2.01, 0, 0, "none found"),
2007: (89.8, 1.93, -2.3, 1.5, "Visa case -2.3; life insurance and tax refund +1.5 after tax"),
2008: (59.8, 1.42, -62.7 + 5.7 + 2.3, 1.0, "Fannie/Freddie and other stock losses -62.7; Visa +8.0; tax +1.0"),
2009: (125.4, 2.39, 48.8, 0.6, "gain on buying failed County Bank +48.8"),
2010: (94.6, 1.95, 0.1, 0, "small"),
2011: (87.9, 1.78, -2.1 + 3.7, 0, "lawsuits -2.1; income from bought loans +3.7"),
2012: (81.1, 1.64, -1.3 + 4.0, 0, "bond sale loss -1.3; income from bought loans +4.0"),
2013: (67.2, 1.38, 4.0, 0, "income from bought loans about +4.0 [Guess: net figure not published]"),
2014: (60.6, 1.22, 4.0, 0, "income from bought loans about +4.0 [Guess: net figure not published]"),
2015: (58.8, 1.16, 3.4, 0, "income from bought loans +3.4"),
2016: (58.9, 1.12, 3.2 + 2.9, 0, "reserve release +3.2; income from bought loans +2.9"),
2017: (50.0, 0.92, 7.955 - 5.542 + 1.9 - 0.625, -12.3 + 0.7, "tax-law change -12.3 after tax; stock gain +8.0; customer refunds -5.5; reserve release +1.9"),
2018: (71.6, 1.27, -3.5, 0.585, "lawsuit settlement -3.5; life insurance +0.6"),
2019: (80.4, 1.44, -0.553 + 0.217, 0.433, "small"),
2020: (80.4, 1.30, 3.5 + 6.5, 0, "branch sale +3.5; pandemic loan income +6.5 (COVID reserve of 4.3 left in)"),
2021: (86.5, 1.23, 2.8 + 7.6, 0, "pandemic loan income +7.6; early repayment fees on bonds +2.8"),
2022: (122.0, 1.65, 1.2 + 2.4, 0.93, "payment network refund +1.2; pandemic loan income +2.4; life insurance +0.9"),
2023: (161.8, 2.35, 1.15 - 0.125, 0.279 - 0.492, "reserve release +1.2"),
2024: (138.6, 2.15, 1.4, 0.202, "asset sale +1.4"),
2025: (116.2, 1.91, 0.55, 0.208 - 0.628, "reserve release +0.6; tax true-up -0.6"),
}
PEER = {2008: (-3.555836, 1507.7413), 2009: (-5.294032, 1496.217211), 2010: (2.645928, 1461.590755), 2011: (10.959066, 1440.628758),
2012: (16.654933, 1493.302926), 2013: (17.040205, 1512.008835), 2014: (16.999781, 1632.595206), 2015: (17.997867, 1739.491712),
2016: (17.314672, 1809.990346), 2017: (18.391177, 1815.632275), 2018: (22.683263, 1792.160996), 2019: (22.474383, 1790.445835),
2020: (21.984235, 2106.375937), 2021: (30.472717, 2266.165284), 2022: (29.545389, 2335.592519), 2023: (27.106326, 2410.851148),
2024: (27.069647, 2494.445562), 2025: (32.466222, 2588.482555)}     # FDIC, US banks of $1-10B: net income, year-end assets, $ billions
CA = {2006: (4.237945, 350.267), 2007: (2.666019, 377.170), 2008: (-.796888, 408.004), 2009: (-.823721, 408.312), 2010: (2.038274, 430.592), 2011: (4.212106, 449.684),
2012: (4.70768, 466.045), 2013: (5.107746, 510.563), 2014: (5.283575, 588.420), 2015: (4.765781, 641.646), 2016: (5.857369, 699.555), 2017: (5.881947, 738.506),
2018: (9.082835, 783.133), 2019: (7.474764, 843.934), 2020: (4.570578, 997.570), 2021: (11.714934, 1207.596), 2022: (9.853925, 1154.368), 2023: (.413928, 515.536),
2024: (4.844544, 508.305), 2025: (5.466066, 519.861)}               # FDIC, commercial banks based in California (2023: three failures)


def value(profit, shares, capital, g1, g2, gt, r, extra_income, life, tax, spare, other):
    """Same payout method as the second look at LKFN and FFIN: growth is paid for on capital before bond losses.
    extra_income = yearly income before tax still to come from old bonds, net of dearer deposits. spare, other = $M paid out / held on top."""
    v, e, c = 0.0, profit, capital
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g
        x = extra_income * (1 - tax) * min(t / life, 1)
        v += (e + x - g * c) / (1 + r) ** t
        c *= 1 + g
    v += (e * (1 + gt) + extra_income * (1 - tax) - gt * c) / (r - gt) / (1 + r) ** 10
    return (v + spare + other) / shares, v / shares


def solve(price, f):
    lo, hi = .04, .30
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > price else (lo, m)
    return lo


SHARES = 23.15           # 23.10 at Oct 30, 2026 plus options in the money
CET1 = 789.7 + 202.8 - 121.7                 # core capital before bond losses, Sep 2026
RWA = CET1 / .2399
LOSS = 202.8 + 38.5 * (1 - T1)               # all bond losses after tax, booked and not booked
VISA = 211 * 1.54 * 446.89 / 1000            # class B shares, before tax, Visa close of Dec 29, 2026
LOANS, CORP = 658, 2604
EARN = 5594              # earning assets, average Q3 2026
# margin, fees, costs, loan loss rate, corporate bond loss rate, growth 1-5, 6-10, after, extra bond income, spare capital paid out, Visa share counted
CASES = {"weak": (.0315, 40, 107, .0045, .0025, 0, 0, .01, 0, 50, .5),
         "base": (.0360, 42, 105.5, .0031, .0013, .01, .01, .015, 15, 100, .7),
         "good": (.0385, 42.5, 105, .0020, .0008, .015, .02, .02, 30, 150, .9)}

if __name__ == "__main__":
    rows = []
    for y, (ni, roa, pre, aft, why) in Y.items():
        a = ni / roa * 100
        clean = ni - pre * (1 - (T0 if y < 2018 else T1)) - aft
        p = PEER.get(y); c = CA[y]
        rows.append([y, ni, roa, round(clean, 1), round(clean / a * 100, 2), round(p[0] / p[1] * 100, 2) if p else "", round(c[0] / c[1] * 100, 2), why])
    with pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "net_income", "roa_reported_pct", "net_income_without_one_time", "roa_without_one_time_pct", "banks_1_10bn_roa_pct", "california_banks_roa_pct", "one_time_items_pre_tax_unless_noted"])
        w.writerows(rows)
    for r in rows: print(r[:7])
    for a, b in ((2008, 2012), (2008, 2025), (2013, 2021), (2016, 2021), (2016, 2025)):
        q = [r for r in rows if a <= r[0] <= b]
        print(a, b, "reported %.2f mid %.2f | clean %.2f mid %.2f min %.2f max %.2f | group %.2f | California %.2f" % (s.mean(r[2] for r in q), s.median(r[2] for r in q),
              s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), max(r[4] for r in q), s.mean(r[5] for r in q), s.mean(r[6] for r in q)))
    after = CET1 - LOSS
    print(f"core capital {CET1:.0f}, risk-weighted {RWA:.0f}, bond losses after tax {LOSS:.0f} -> {after:.0f} = {after / RWA:.1%}; spare over 13%: {after - .13 * RWA:.0f}, over 14%: {after - .14 * RWA:.0f}; Visa {VISA:.0f} before tax, {VISA * (1 - T1):.0f} after")
    for n, (m, fee, cost, ll, bl, g1, g2, gt, x, spare, v) in CASES.items():
        ea = EARN - spare
        pre = ea * m - .7 + fee - cost
        loss = LOANS * ll + CORP * bl
        ni = (pre - loss) * (1 - .26)
        assets = 5998 - spare
        for r in (.09, .10, .105, .11):
            t, core = value(ni, SHARES, CET1 - spare, g1, g2, gt, r, x, 6, .26, spare, VISA * (1 - T1) * v)
            if r == .10: keep = (t, core)
            if r != .10: print(f"   {n} at {r:.1%}: {t:.2f}")
        f = lambda r: value(ni, SHARES, CET1 - spare, g1, g2, gt, r, x, 6, .26, spare, VISA * (1 - T1) * v)[0]
        nox = value(ni, SHARES, CET1 - spare, g1, g2, gt, .10, 0, 6, .26, spare, VISA * (1 - T1) * v)[0]
        print(f"{n}: before losses {pre:.1f}, losses {loss:.1f}, profit {ni:.1f}, EPS {ni / SHARES:.2f}, ROA {ni / assets:.2%} -> bank {keep[1]:.2f} + spare {spare / SHARES:.2f} + Visa {VISA * (1 - T1) * v / SHARES:.2f} = {keep[0]:.2f}; no bond income {nox:.2f}; return at 52.66 {solve(52.66, f):.1%}")
    print("stress: 10% of loans, 30% lost:", LOANS * .03)
