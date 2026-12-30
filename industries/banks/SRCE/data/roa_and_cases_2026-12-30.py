"""1st Source: ROA with and without one-time items against US and Indiana banks, losses by kind of loan 2000-26, old bad years replayed on today's loans,
the kept-dollar test, stress test and value cases. USD millions unless noted.
Run: python3 industries/banks/SRCE/data/roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv and losses_by_niche_2026-12-30.csv next to it)
Net income, ROA, charge-offs, balances: 10-K FY2000-2025, 10-Q Sep 2026. Group figures: FDIC totals (same tables as the City Holding, Lakeland and German American studies)."""
import csv, pathlib, statistics as s
HERE = pathlib.Path(__file__)
# year: net income before preferred dividends, ROA % as reported, one-time items before tax (gain +), one-time items after tax, what. Tax 37% to 2017, 23% after
Y = {
2008: (33.386, .76, 11.49 - 10.82 - 1.91, 0, "fund business sold +11.5; preferred stock write-downs -10.8; servicing write-down -1.9"),
2009: (25.490, .57, 2.07 - 1.98, 2.60, "tax benefit +2.6 after tax; servicing recovery +2.1; special FDIC charge -2.0"),
2010: (41.244, .91, 1.62, 0, "venture gain +1.6"),
2011: (48.195, 1.09, 0, .47, "state tax settlement +0.5"),
2012: (49.633, 1.11, 0, 0, "none found"),
2013: (54.958, 1.19, 0, 0, "none found; almost nothing set aside for loans"),
2014: (58.07, 1.21, 1.59 + .96, 3.30, "tax benefit +3.3 after tax; interest recovered +1.6; securities gains +1.0"),
2015: (57.49, 1.15, 3.97, 0, "interest recovered on old problem loans +4.0"),
2016: (57.79, 1.08, 2.1 + 1.80 - .29, 0, "partnership gain +2.1; securities gains +1.8"),
2017: (68.05, 1.21, .2 + 4.34 - 2.54 - 1.31 + 1.08, 2.61, "tax-law gain +2.6 after tax; securities +4.3; gift -2.5; software -1.3"),
2018: (82.41, 1.34, .7 - 1.82 - .35, 1.68, "tax items +1.7 after tax; consulting -1.8; tax rate cut from here on"),
2019: (91.96, 1.41, .7 + 1.31 + .96 + .88, 0, "head office sale +1.3; rent on a repossessed asset +1.0; FDIC credits +0.9"),
2020: (81.44, 1.14, 12.06 + 1.4 + .28 + .55 - .89, 0, "pandemic loan fees +12.1; partnership gains +1.4 (36.0 set aside, 9.2 lost: left in)"),
2021: (118.53, 1.53, 16.84 + 1.7 - 3.0 - .68 - .64 + .81 + .38, 0, "pandemic loan fees +16.8; gift -3.0 (reserve release of 4.3 left in)"),
2022: (120.51, 1.49, 2.70 + 3.9 - .18, -.44, "partnership gains +3.9; pandemic loan fees +2.7"),
2023: (124.93, 1.48, 6.8 - 2.93 - 1.0 + 1.08, 0, "partnership gains +6.8; bond sales -2.9; legal reserve +1.1; gift -1.0"),
2024: (132.62, 1.52, 3.1 - 3.89 - .85 - .86, 0, "bond sales -3.9; partnership gains +3.1; check fraud -0.9; fund write-down -0.9"),
2025: (158.26, 1.76, 5.2 - 8.68 - .77 - 1.0 + 3.0, .74, "bond sales -8.7; partnership gains +5.2; interest recovered +3.0; gift -1.0"),
}
US = [-.24, -.35, .18, .76, 1.12, 1.13, 1.04, 1.03, .96, 1.01, 1.27, 1.26, 1.04, 1.34, 1.27, 1.12, 1.09, 1.25]
IN = [-.10, -.18, .49, .87, 1.08, 1.06, 1.01, 1.03, 1.01, .98, 1.28, 1.28, 1.22, 1.33, 1.23, 1.22, 1.17, 1.05]

# net charge-offs, $000 to 2013 and $M after: business (with farms and solar), auto and light truck, heavy truck, aircraft, construction equipment, property and homes, consumer
KINDS = ["business, farm, solar", "auto and light truck", "heavy truck", "aircraft", "construction equipment", "property and homes", "consumer"]
NCO = {2001: (4588, 682, 0, 5492, 633, 215, 1751), 2002: (1065, 5764, 771, 26642, 1861, 314, 1646), 2003: (668, 1607, 69, 5179, 4464, 333, 1037),
2004: (4792, 1131, 338, -875, 139, 349, 728), 2005: (170, -510, -159, 169, -1065, 78, 437), 2006: (-556, -90, -59, -2486, -635, 98, 887),
2007: (-515, 1324, 505, -1401, 780, 187, 1233), 2008: (403, -96, 676, -1768, 1556, 708, 1995), 2009: (5616, 2440, 2066, 6829, 1032, 2717, 1941),
2010: (2388, 934, 1829, 5871, 2027, 6553, 967), 2011: (-256, 171, -2, 3717, 545, 3000, 1184), 2012: (40, 2572, -192, -111, -148, 799, 1125),
2013: (70, 30, -348, 424, -235, -155, 792)}
NCO = {y: [v / 1000 for v in r] for y, r in NCO.items()}
late = [(4.1, 2.6, 0, 1.4, 0, .4, .2, 2.1, .6, 4.1, 9.4, 1.49), (-1.2, -.4, -.2, -.4, 3.2, .9, 6.6, 6.5, -.3, -4.9, -2.5, .56), (-.1, 0, 0, 0, 0, 1.1, 0, 0, 0, 0, 0, 0),
(-.2, -.6, 5.6, 1.6, 9.7, 1.9, -.9, -.7, -.8, -1.0, -1.2, -.08), (-.5, -.4, -.3, -.1, .2, .1, 2.7, .4, 1.1, -1.6, -.4, .98),
(-.3, -2.5, -.2, -.5, 0, -.1, 0, .2, .6, 0, -.7, -.01), (.5, .4, .6, .6, .6, .8, .6, .4, .3, 1.0, 1.1, 1.26)]
for i, y in enumerate(range(2014, 2026)): NCO[y] = [k[i] for k in late]
B = {2000: (496, 259, 60, 508, 272, 593, 128), 2001: (460, 213, 131, 515, 328, 587, 128), 2002: (428, 248, 197, 324, 303, 568, 111), 2003: (403, 269, 222, 489, 220, 534, 95),
2004: (425, 264, 268, 444, 197, 583, 99), 2005: (453, 311, 302, 460, 224, 601, 112), 2006: (478, 318, 342, 499, 306, 632, 128), 2007: (594, 305, 300, 587, 378, 882, 145),
2008: (643, 354, 243, 632, 376, 919, 131), 2009: (546, 350, 205, 617, 313, 952, 110), 2010: (530, 397, 163, 614, 286, 986, 95), 2011: (546, 436, 160, 621, 261, 969, 98),
2012: (639, 438, 172, 696, 279, 994, 109), 2013: (679, 392, 238, 738, 333, 1045, 124), 2014: (711, 398, 247, 728, 400, 1063, 143), 2015: (745, 425, 278, 778, 456, 1190, 122),
2016: (812, 412, 295, 802, 496, 1241, 130), 2017: (930, 497, 297, 845, 563, 1268, 128), 2018: (1073, 560, 284, 803, 645, 1334, 137), 2019: (1133, 589, 295, 784, 705, 1440, 139),
2020: (1479, 542, 279, 861, 715, 1481, 131), 2021: (1267, 604, 260, 898, 754, 1430, 133), 2022: (1193, 808, 314, 1078, 939, 1529, 151), 2023: (1166, 967, 312, 1078, 1085, 1768, 143),
2024: (1260, 948, 290, 1124, 1204, 1895, 133), 2025: (1450, 888, 270, 1087, 1221, 2011, 120)}
NOW = (855.4 + 797.9, 817.9, 299.8, 1096.4, 1280.5, 1318.0 + 768.4, 106.7)       # Sep 2026
SET_ASIDE = dict(zip(range(2001, 2026), [25.745, 39.657, 17.361, .229, -5.855, -2.736, 7.534, 16.648, 31.101, 19.207, 3.129, 5.752, .772,
                                         3.7, 2.2, 5.8, 9.0, 19.5, 15.8, 36.0, -4.3, 13.2, 5.9, 12.5, 12.56]))


def value(profit, shares, capital, g1, g2, gt, r, short, life, share, tax, cut, cut_year):
    """Same payout method as the LKFN, FFIN and GABC studies: growth is paid for on capital before bond losses.
    short = $M a year the old bonds earn below today's rates, coming back over `life` years; share = part of it counted.
    cut = yearly profit lost after tax once assets pass $10B (debit-card fee cap and closer supervision), from cut_year on."""
    v, e, c = 0.0, profit, capital
    ex = lambda t: short * share * (1 - tax) * (1 - (1 - 1 / life) ** t)
    k = lambda t: cut * (1 + g1) ** min(t, 5) * (1 + g2) ** max(t - 5, 0) if t >= cut_year else 0
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g
        v += (e - k(t) + ex(t) - g * c) / (1 + r) ** t
        c *= 1 + g
    v += ((e - k(10)) * (1 + gt) + ex(11) - gt * c) / (r - gt) / (1 + r) ** 10
    return v / shares


PRICE, SHARES, EARN, LOANS, ASSETS, TAX = 75.84, 24.4, 8867, 7341.1, 9342.4, .227   # shares: 24.085 out + about 0.32 unvested awards that share in profit
CAP = 1319.6 - 83.9 + 76.1                # tangible common equity before bond losses, Sep 2026
RWA, CORE = 8250.1, 1316.3
SHORT, LIFE, CUT = 25, 5, 8.7            # bonds: 1,606 at cost, 98 below cost, 3.4 years' duration, so roughly 25 a year short [our estimate]; $10B: 45% of 18.5 card income and 3.0 of costs, after tax [our estimate]
# margin, fees, costs, loan losses, growth 1-5, 6-10, after, part of bond income counted, year the $10B line starts to cost
CASES = {"weak": (.0350, 91, 226, .0055, .02, .02, .02, 0, 4),
         "base": (.0385, 94.2, 223, .0035, .04, .04, .03, .5, 4),
         "good": (.0415, 98, 222, .0022, .055, .05, .03, 1, 4)}

if __name__ == "__main__":
    rows = []
    for i, (y, (ni, roa, pre, post, why)) in enumerate(Y.items()):
        t = .37 if y < 2018 else .23
        clean = ni - pre * (1 - t) - post
        rows.append([y, round(ni, 1), roa, round(clean, 1), round(clean / ni * roa, 2), US[i], IN[i], why])
    with HERE.with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "net_income", "roa_reported_pct", "net_income_without_one_time", "roa_without_one_time_pct", "banks_1_10bn_roa_pct", "indiana_banks_roa_pct", "one_time_items_pre_tax_unless_noted"])
        w.writerows(rows)
    for r in rows: print(r[:7])
    for a, b in ((2008, 2012), (2008, 2025), (2016, 2025)):
        q = [r for r in rows if a <= r[0] <= b]
        print(a, b, "reported %.2f mid %.2f min %.2f | clean %.2f mid %.2f min %.2f | US %.2f | Indiana %.2f" % (s.mean(r[2] for r in q), s.median(r[2] for r in q), min(r[2] for r in q),
              s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), s.mean(r[5] for r in q), s.mean(r[6] for r in q)))
    # losses by kind
    rate = {y: [NCO[y][k] / ((B[y][k] + B[y - 1][k]) / 2) for k in range(7)] for y in NCO}
    with HERE.with_name("losses_by_niche_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f); w.writerow(["year"] + [k + " lost $M" for k in KINDS] + [k + " % of average loans" for k in KINDS])
        for y in NCO: w.writerow([y] + [round(v, 2) for v in NCO[y]] + [round(v * 100, 2) for v in rate[y]])
    span = lambda a, b, k: sum(NCO[y][k] for y in range(a, b + 1)) / sum((B[y][k] + B[y - 1][k]) / 2 for y in range(a, b + 1)) * 100
    for k, n in enumerate(KINDS):
        print(f"{n:24s} 2001-03 {span(2001, 2003, k):5.2f}  2008-11 {span(2008, 2011, k):5.2f}  2014-25 {span(2014, 2025, k):5.2f}  2001-25 {span(2001, 2025, k):5.2f}  worst {max((rate[y][k] * 100, y) for y in rate)}")
    avg = {y: sum(B[y][k] + B[y - 1][k] for k in range(7)) / 2 for y in NCO}
    for a, b in ((2001, 2025), (2008, 2025), (2014, 2025)):
        print(a, b, "lost %.2f%%, set aside %.2f%% weighted, %.2f%% simple" % (sum(sum(NCO[y]) for y in range(a, b + 1)) / sum(avg[y] for y in range(a, b + 1)) * 100,
              sum(SET_ASIDE[y] for y in range(a, b + 1)) / sum(avg[y] for y in range(a, b + 1)) * 100, s.mean(SET_ASIDE[y] / avg[y] for y in range(a, b + 1)) * 100))
    print("today's loans at 2001-25 average rates: %.1f = %.2f%%" % (sum(NOW[k] * span(2001, 2025, k) / 100 for k in range(7)), sum(NOW[k] * span(2001, 2025, k) for k in range(7)) / sum(NOW)))
    for y in (2002, 2009, 2010, 2018): print(f"replay {y} on today's loans: {sum(NOW[k] * rate[y][k] for k in range(7)):.0f}M = {sum(NOW[k] * rate[y][k] for k in range(7)) / sum(NOW):.2%}", [round(NOW[k] * rate[y][k], 1) for k in range(7)])
    print("three years 2001-03 replayed: %.0f, of it aircraft %.0f; 2008-11: %.0f" % (sum(NOW[k] * sum(rate[y][k] for y in (2001, 2002, 2003)) for k in range(7)), NOW[3] * sum(rate[y][3] for y in (2001, 2002, 2003)), sum(NOW[k] * sum(rate[y][k] for y in range(2008, 2012)) for k in range(7))))
    eps = [2.17, 2.22, 2.60, 3.16, 3.57, 3.17, 4.70, 4.84, 5.03, 5.36]; dps = [.671, .72, .76, .96, 1.10, 1.13, 1.21, 1.26, 1.30, 1.40]
    kept = sum(eps) - sum(dps)
    print("kept 2015-24 %.2f of %.2f; to 2025 (6.41) %.0f cents; last 12 months (7.29) %.0f; normal %.0f" % (kept, sum(eps), (6.41 - 2.17) / kept * 100, (7.29 - 2.17) / kept * 100, (5.90 - 2.17) / kept * 100))
    print("core capital %.2f%%, after bond losses %.2f%%; above 12%%: %.0f = $%.2f a share" % (CORE / RWA * 100, (CORE - 76.1) / RWA * 100, CORE - .12 * RWA, (CORE - .12 * RWA) / SHARES))
    print("stress: 10%% of loans, 30%% lost = %.0f, against profit before losses: last 12 months %.0f, normal %.0f, reserve 167" % (LOANS * .03, 372.2 + 99.9 - 3.03 - 221.3, EARN * .0385 - .6 + 94.2 - 223))
    for n, (m, fee, cost, ll, g1, g2, gt, sh, cy) in CASES.items():
        pre = EARN * m - .6 + fee - cost              # 0.6 = tax-equivalent part of the margin
        ni = (pre - LOANS * ll) * (1 - TAX)
        F = lambda r, S=sh, cut=CUT, c=CAP, p=ni: value(p, SHARES, c, g1, g2, gt, r, SHORT, LIFE, S, TAX, cut, cy)
        lo, hi = .04, .3
        for _ in range(80):
            x = (lo + hi) / 2; lo, hi = (x, hi) if F(x) > PRICE else (lo, x)
        print(f"{n}: before losses {pre:.1f}, losses {LOANS * ll:.1f}, profit {ni:.1f}, EPS {ni / SHARES:.2f}, ROA {ni / ASSETS:.2%}, on capital {ni / CAP:.1%}, on equity {ni / 1319.6:.1%} | value at 9/10/10.5/11%:",
              *(f"{F(r):.2f}" for r in (.09, .10, .105, .11)), f"| no bond income {F(.10, 0):.2f}, no $10B cost {F(.10, sh, 0):.2f}, return at {PRICE} {lo:.1%}")
        if n == "base":
            for price in (68, 60, 55, 50):
                lo, hi = .04, .3
                for _ in range(80):
                    x = (lo + hi) / 2; lo, hi = (x, hi) if F(x) > price else (lo, x)
                print("   return at", price, f"{lo:.1%}")
            spare = CORE - .12 * RWA
            print("   if core capital above 12%% were paid out now (its money earning 4.3%% before tax): %.2f" % (spare / SHARES + F(.10, c=CAP - spare, p=ni - spare * .043 * (1 - TAX))))
            print("   simple bank formula: %.2f" % ((ni / 1319.6 - .03) / .07 * 1319.6 / SHARES))
