"""German American: ROA with and without one-time items against US and Indiana banks, the kept-dollar test, capital after bond losses, stress test and value cases.
USD millions unless noted. Run: python3 industries/banks/GABC/data/roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it)
Net income and ROA: 10-K FY2006-2025 and fourth-quarter releases. Group figures: FDIC totals (same tables as the City Holding and Lakeland studies)."""
import csv, pathlib, statistics as s
# year: net income, ROA % as the company reports it, one-time items after tax (gain +), what. Before 2015 only items with a published amount; tax 37% to 2017, 25% after
Y = {
2008: (12.803, 1.09, (.094 - .3) * .63, "agency system change -0.3; stakes in banks +0.1"),
2009: (12.218, .99, (-.55 - .423) * .63, "special FDIC charge -0.6; stakes in banks -0.4"),
2010: (13.405, 1.01, 0, "merger costs, amount not published"),
2011: (20.249, 1.11, (3.024 - 1.584) * .63, "gains on securities and old stake +3.0; purchase items -1.6"),
2012: (24.055, 1.24, (1.667 + .221) * .63, "bond gains +1.7"),
2013: (25.413, 1.25, (2.429 - .548) * .63, "bond gains +2.4; merger costs -0.5"),
2014: (28.344, 1.31, 1.481 * .63, "bond gains +1.5"),
2015: (30.064, 1.33, 30.064 - 29.6, "bond gains +0.7"),
2016: (35.184, 1.24, 35.184 - 36.7, "River Valley costs -4.3; bond gains +2.0"),
2017: (40.676, 1.35, 40.676 - 38.5, "tax-law gain +2.3 after tax"),
2018: (46.529, 1.38, 46.529 - 49.5, "deal costs -4.6; tax rate cut from here on"),
2019: (59.222, 1.43, 59.222 - 60.9, "deal costs -3.4; bond gains +1.2"),
2020: (62.210, 1.32, 62.210 - 53.4, "pandemic loan fees +8.0; bond gains +4.1 (17.6 set aside for loans left in)"),
2021: (84.137, 1.57, 84.137 - 78.2, "pandemic loan fees +12.2; branch sale, plan and lawsuit costs (reserve release of 6.5 left in)"),
2022: (81.825, 1.26, 81.825 - 94.8, "Citizens Union costs and first-day reserve -14.1 after tax"),
2023: (85.888, 1.42, 85.888 - 85.9, "nothing large"),
2024: (83.811, 1.34, 83.811 - 84.6, "insurance agency sale +27.5, bond sale -27.2, deal costs -1.1, all after tax"),
2025: (112.635, 112.635 / 129.684 * 1.57, 112.635 - 129.684, "Heartland costs and second-day loan reserve"),
}
US = [-.24, -.35, .18, .76, 1.12, 1.13, 1.04, 1.03, .96, 1.01, 1.27, 1.26, 1.04, 1.34, 1.27, 1.12, 1.09, 1.25]   # FDIC, US banks of $1-10B, 2008-25
IN = [-.10, -.18, .49, .87, 1.08, 1.06, 1.01, 1.03, 1.01, .98, 1.28, 1.28, 1.22, 1.33, 1.23, 1.22, 1.17, 1.05]    # FDIC, Indiana banks, 2008-25


def value(profit, shares, capital, g1, g2, gt, r, short, life, share, tax, cut, cut_year):
    """Same payout method as the second look at LKFN and FFIN: growth is paid for on capital before bond losses.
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


PRICE, SHARES, EARN, LOANS, ASSETS, TAX = 41.58, 37.65, 7646, 5998.4, 8411.3, .205
CAP = 751.8 + 250.8                      # tangible equity before bond losses, Sep 2026
SHORT, LIFE = 27, 11                     # bonds: about 1,700 at cost earning about 1.6 points under today's rates [our estimate]
# margin, fees, costs, loan losses, growth 1-5, 6-10, after, part of bond income counted, year the $10B line starts to cost
CASES = {"weak": (.0370, 71, 211, .0035, .02, .02, .02, 0, 3),
         "base": (.0405, 73.5, 210, .0023, .04, .04, .03, .5, 5),
         "good": (.0425, 75, 209, .0015, .055, .05, .03, 1, 6)}

if __name__ == "__main__":
    rows = []
    for i, (y, (ni, roa, one, why)) in enumerate(Y.items()):
        rows.append([y, ni, round(roa, 2), round(ni - one, 1), round((ni - one) / (ni / roa * 100) * 100, 2), US[i], IN[i], why])
    with pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "net_income", "roa_reported_pct", "net_income_without_one_time", "roa_without_one_time_pct", "banks_1_10bn_roa_pct", "indiana_banks_roa_pct", "one_time_items_pre_tax_unless_noted"])
        w.writerows(rows)
    for r in rows: print(r[:7])
    for a, b in ((2008, 2012), (2008, 2025), (2016, 2025)):
        q = [r for r in rows if a <= r[0] <= b]
        print(a, b, "reported %.2f mid %.2f min %.2f | clean %.2f mid %.2f min %.2f | US %.2f | Indiana %.2f" % (s.mean(r[2] for r in q), s.median(r[2] for r in q), min(r[2] for r in q),
              s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), s.mean(r[5] for r in q), s.mean(r[6] for r in q)))
    eps = [1.51, 1.57, 1.77, 1.99, 2.29, 2.34, 3.17, 2.78, 2.91, 2.83, 3.06]; dps = [.45, .48, .52, .60, .68, .76, .84, .92, 1.00, 1.08]
    kept = sum(eps[:10]) - sum(dps)
    print("kept 2015-24 %.2f of %.2f; gain to 2025 %.2f = %.0f cents; to last 12 months (3.88) %.0f; to our normal year (3.24) %.0f" % (kept, sum(eps[:10]), 3.06 - 1.51, 155 / kept, (3.88 - 1.51) / kept * 100, (3.24 - 1.51) / kept * 100))
    rwa = 7076; cet, tot = .1426 * rwa, .1574 * rwa
    print("core capital %.1f%%, after all bond losses %.1f%%; total %.1f%% -> %.1f%%" % (cet / rwa * 100, (cet - 250.8) / rwa * 100, tot / rwa * 100, (tot - 250.8) / rwa * 100))
    print("stress: 10%% of loans, 30%% lost = %.0f, against profit before losses: last 12 months %.0f, normal %.0f, reserve 79.3" % (LOANS * .03, 322.3 + 72.0 - 205.8, EARN * .0405 - 5.9 + 73.5 - 210))
    for n, (m, fee, cost, ll, g1, g2, gt, sh, cy) in CASES.items():
        pre = EARN * m - 5.9 + fee - cost              # 5.9 = tax-equivalent part of the margin
        ni = (pre - LOANS * ll) * (1 - TAX)
        F = lambda r, S=sh, cut=7.5: value(ni, SHARES, CAP, g1, g2, gt, r, SHORT, LIFE, S, TAX, cut, cy)
        lo, hi = .04, .3
        for _ in range(80):
            x = (lo + hi) / 2; lo, hi = (x, hi) if F(x) > PRICE else (lo, x)
        print(f"{n}: before losses {pre:.1f}, losses {LOANS * ll:.1f}, profit {ni:.1f}, EPS {ni / SHARES:.2f}, ROA {ni / ASSETS:.2%}, on capital {ni / CAP:.1%}, on equity {ni / 1153.9:.1%} | value at 9/10/10.5/11%:",
              *(f"{F(r):.2f}" for r in (.09, .10, .105, .11)), f"| no bond income {F(.10, 0):.2f}, no $10B cost {F(.10, sh, 0):.2f}, return at {PRICE} {lo:.1%}")
