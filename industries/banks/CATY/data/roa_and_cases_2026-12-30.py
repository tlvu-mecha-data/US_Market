"""Cathay General: ROA without one-time items against US banks, normal loan losses, kept-dollar test, stress, value cases. USD millions unless noted.
Run: python3 industries/banks/CATY/data/roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it)
Net income, ROA (daily average assets), margin, provision, charge-offs, loans: company year-end releases and 10-K FY2007-25; 10-Q Sep 2026.
Rivals: peers_fdic_2026-12-30.csv (FDIC call reports, bank level). Groups: FDIC totals, same as in the CSV."""
import csv, pathlib, statistics as s
T0, T1 = 0.42, 0.296   # tax on one-time items before / after the 2018 cut [Guess: federal plus California rate]
# year: net income, reported ROA %, margin %, provision, net charge-offs, year-end loans, one-time before tax, one-time after tax, what
Y = {
2007: (125.5, 1.38, 3.67, 11.0, 6.6, 6684, .8, 0, "small"),
2008: (50.5, .47, 2.95, 106.7, 46.8, 7472, -6.0, 4.6, "securities -6.0 net (Fannie/Freddie preferred -35.3); tax benefit +4.6"),
2009: (-67.4, -.58, 2.62, 307.0, 219.3, 6899, 55.6, 0, "securities +55.6 (loan losses and foreclosed property left in)"),
2010: (11.6, .10, 2.77, 156.9, 126.4, 6869, 18.7 - 14.3 - 3.4, 0, "securities +18.7; early debt repayment -14.3; swaps -3.4"),
2011: (100.2, .94, 3.21, 27.0, 66.2, 7059, 21.1 - 20.2, 0, "securities +21.1; debt repayment -20.2"),
2012: (117.4, 1.11, 3.28, -9.0, 14.7, 7429, 18.0 - 12.1 - 5.8, 0, "securities +18.0; debt repayment -12.1; lawsuit -5.8"),
2013: (123.1, 1.17, 3.33, -3.0, 6.4, 8085, 27.4 - 22.6, 0, "securities +27.4; debt repayment -22.6"),
2014: (137.8, 1.26, 3.35, -10.8, 1.3, 8914, 6.7 - 3.3, 0, "securities +6.7; debt repayment -3.3"),
2015: (161.1, 1.34, 3.39, -11.4, 11.1, 10163, -3.3, 0, "securities -3.3"),
2016: (175.1, 1.31, 3.38, -15.65, 4.3, 11201, 4.9, 0, "securities +4.9"),
2017: (176.0, 1.19, 3.63, -2.5, -6.8, 12870, -2.6 + 5.6 - 4.1 + 1.0, -23.4, "tax-law change -23.4 after tax; purchase gain +5.6; deal costs -4.1; housing funds -2.6"),
2018: (271.9, 1.70, 3.79, -4.5, -3.6, 13996, -2.8 - 2.1, 0, "shares held -2.8; deal costs -2.1; lower tax rate from here on"),
2019: (279.1, 1.61, 3.54, -7.0, -7.8, 15075, 5.7, 0, "shares held +5.7"),
2020: (228.9, 1.22, 3.12, 57.5, 14.2, 15644, -1.1 - .7, 0, "small (57.5 set aside left in)"),
2021: (298.3, 1.52, 3.22, -16.0, 17.6, 16342, -1.4 - 1.4 - .7, 0, "small"),
2022: (360.6, 1.69, 3.63, 14.5, 2.6, 18254, .4 - 4.1, 0, "HSBC branches -4.1"),
2023: (354.1, 1.56, 3.45, 26.0, 17.6, 19548, 18.2 - 3.0 - 11.3, 0, "shares held +18.2; bonds -3.0; extra FDIC charge -11.3"),
2024: (286.0, 1.22, 3.04, 37.5, 29.7, 19376, -7.5 - 2.9 + 1.1, -2.2, "shares held -7.5; FDIC -2.9; bonds +1.1; tax -2.2 after tax"),
2025: (315.1, 1.33, 3.30, 72.6, 35.7, 20147, 7.4, 0, "shares held +7.4"),
}
Q = {2015: 1.98, 2016: 2.19, 2017: 2.17, 2018: 3.33, 2019: 3.48, 2020: 2.87, 2021: 3.80, 2022: 4.83, 2023: 4.86, 2024: 3.95, 2025: 4.54}
D = {2015: .56, 2016: .75, 2017: .87, 2018: 1.03, 2019: 1.24, 2020: 1.24, 2021: 1.27, 2022: 1.36, 2023: 1.36, 2024: 1.36, 2025: 1.36}
SHARES, PRICE = 66.1, 54.18              # diluted (10-Q Sep 2026); Webull close Dec 29, 2026
CET1, RWA = 2717.8, 20132                # core capital before bond losses, Sep 30, 2026
EARN, ASSETS, LOANS, RESERVE = 23871, 24945, 21196, 225   # averages for Q3 2026; loans and reserve at Sep 30, 2026
TAX, NORMAL_LOSS = .22, .0035            # guidance 21.5-22.5%; loss rate explained in research.md
# margin, recurring fees, costs incl. tax-credit write-downs, loan loss rate, growth 1-5, 6-10, after, spare capital credited
CASES = {"weak": (.0310, 75, 378, .0055, .03, .03, .025, 0), "base": (.0340, 78, 371, .0035, .04, .035, .03, 200),
         "good": (.0355, 82, 371, .0025, .05, .04, .03, 350)}
WEIGHT = {"weak": .25, "base": .60, "good": .15}   # [Guess], same weights as BANF


def value(profit, capital, g1, g2, gt, r):
    """Each year the bank keeps growth x capital and pays out the rest."""
    v, e, c = 0.0, profit, capital
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g
        v += (e - g * c) / (1 + r) ** t
        c *= 1 + g
    return (v + (e * (1 + gt) - gt * c) / (r - gt) / (1 + r) ** 10) / SHARES


def solve(price, f):
    lo, hi = .04, .30
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > price else (lo, m)
    return lo


if __name__ == "__main__":
    here = pathlib.Path(__file__)
    peers = list(csv.DictReader(here.with_name("peers_fdic_2026-12-30.csv").open()))
    grp = {}
    for p in peers:
        if p["level"] == "group": grp.setdefault(p["name"], {})[int(p["year"])] = float(p["roa_pct"] or "nan")
    names = list(grp); print(names)
    us = next(grp[n] for n in names if "ll" in n and "insured" in n.lower()); size = next(grp[n] for n in names if "10" in n and "100" in n); ca = next(grp[n] for n in names if "alif" in n)
    rows = []
    for y, (ni, roa, nim, prov, nco, loans, pre, aft, why) in Y.items():
        a, t = ni / roa * 100, (T0 if y < 2018 else T1)
        clean = ni - pre * (1 - t) - aft
        through = clean + (prov - NORMAL_LOSS * loans) * (1 - t)
        rows.append([y, ni, roa, round(clean, 1), round(clean / a * 100, 2), round(through / a * 100, 2), nim, prov, nco, round(prov / loans * 100, 2),
                     round(us[y], 2), round(size[y], 2), round(ca[y], 2), why])
    with here.with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "net_income", "roa_reported_pct", "net_income_without_one_time", "roa_without_one_time_pct", "roa_with_normal_loan_losses_pct", "margin_pct",
                    "set_aside", "net_charge_offs", "set_aside_pct_of_loans", "us_insured_banks_roa_pct", "us_banks_10_100bn_roa_pct", "california_banks_roa_pct", "one_time_items_pre_tax_unless_noted"])
        w.writerows(rows)
    for r in rows: print(r[:13])
    for a, b in ((2008, 2012), (2013, 2015), (2016, 2025), (2018, 2025), (2021, 2025), (2008, 2025)):
        q = [r for r in rows if a <= r[0] <= b]
        print(a, b, "reported %.2f mid %.2f | clean %.2f mid %.2f min %.2f max %.2f | normal losses %.2f | US %.2f | 10-100bn %.2f | California %.2f" % (
            s.mean(r[2] for r in q), s.median(r[2] for r in q), s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), max(r[4] for r in q),
            s.mean(r[5] for r in q), s.mean(r[10] for r in q), s.mean(r[11] for r in q), s.mean(r[12] for r in q)))
    z = [Y[y] for y in range(2008, 2026)]
    print("2008-25 set aside %.0f = %.2f%% of loans weighted, %.2f%% simple; charged off %.0f = %.2f%% weighted, %.2f%% simple" % (
        sum(r[3] for r in z), sum(r[3] for r in z) / sum(r[5] for r in z) * 100, s.mean(r[3] / r[5] for r in z) * 100,
        sum(r[4] for r in z), sum(r[4] for r in z) / sum(r[5] for r in z) * 100, s.mean(r[4] / r[5] for r in z) * 100))
    z = [Y[y] for y in range(2012, 2022)]; print("2012-21 set aside in total %.1f, charged off %.1f" % (sum(r[3] for r in z), sum(r[4] for r in z)))
    # 2008-12 losses by kind on end-2007 loans, applied to today's loans (land 237.5 is the June 2008 figure)
    kinds = {"construction and land": (180.1 + 48.7, 802.4 + 237.5, 331), "business": (112.3, 1432.7, 3945), "property and homes": (132.2, 3762.7 - 237.5 + 555.7 + 108, LOANS - 331 - 3945)}
    tot = 0
    for k, (l, b, now) in kinds.items(): tot += l / b * now; print(f"  {k}: lost {l / b:.1%} in 2008-12, today {l / b * now:.0f}")
    print(f"2008-12 repeated on today's loans: {tot:.0f} = {tot / LOANS:.1%} (then 7.1%); worst year (46% of it) {tot * 219.3 / 473.5:.0f}")
    earned = sum(Q[y] for y in range(2015, 2025)); paid = sum(D[y] for y in range(2015, 2025))
    e15 = 1.98 * (1 - TAX) / (1 - .271)
    for end, e in (("2025", 4.54), ("last 12 months", 5.42)): print(f"kept-dollar test: earned {earned:.2f}, paid {paid:.2f}, kept {earned - paid:.2f}; to {end}: {(e - 1.98) / (earned - paid):.1%}")
    fair = {}; funcs = {}
    for n, (m, fee, cost, ll, g1, g2, gt, spare) in CASES.items():
        before = (EARN - spare) * m + fee - cost
        ni = (before - LOANS * ll) * (1 - TAX)
        f = lambda r, ni=ni, spare=spare, g1=g1, g2=g2, gt=gt: value(ni, CET1 - spare, g1, g2, gt, r) + spare / SHARES
        fair[n] = f(.10); funcs[n] = f
        if n == "base": print(f"kept-dollar test on normal profit: {(ni / SHARES - 1.98) / (earned - paid):.1%}; 2015 at today's tax {e15:.2f}: {(ni / SHARES - e15) / (earned - paid):.1%}")
        print(f"{n}: before losses {before:.1f}, losses {LOANS * ll:.1f}, profit {ni:.1f}, EPS {ni / SHARES:.2f}, ROA {ni / (ASSETS - spare):.2%}, on capital {ni / (CET1 - spare):.1%} | "
              f"9% {f(.09):.2f}, 10% {f(.10):.2f}, 10.5% {f(.105):.2f}, 11% {f(.11):.2f} | spare per share {spare / SHARES:.2f} | {f(.10) / (ni / SHARES):.1f}x | return at {PRICE}: {solve(PRICE, f):.1%}")
        if n == "base":
            for rate, what in ((.0445, "2009-size year"), (.02, "2% of loans"), (.0037, "2020-size")):
                x = (before - LOANS * rate) * (1 - TAX); print(f"   {what}: set aside {LOANS * rate:.0f}, profit {x:.0f}, EPS {x / SHARES:.2f}, core ratio {(CET1 + min(x, 0)) / RWA:.1%}")
            three = sum(Y[y][3] for y in (2008, 2009, 2010)) / Y[2008][5]; print(f"   2008-10 set aside {three:.1%} of loans = {three * LOANS:.0f} on today's loans, against {3 * before:.0f} in three years before losses")
            print(f"   stress 10% x 30%: {LOANS * .03:.0f} against {before:.0f} before losses, reserve already set aside {RESERVE}")
            print(f"   no spare capital credited: {value(ni + spare * m * (1 - TAX), CET1, g1, g2, gt, .10):.2f}")
            for mm in (.030, .032, .036): x = ((EARN - spare) * mm + fee - cost - LOANS * ll) * (1 - TAX); print(f"   margin {mm:.2%}: EPS {x / SHARES:.2f}, ROA {x / (ASSETS - spare):.2%}")
    w = lambda r: sum(WEIGHT[n] * funcs[n](r) for n in funcs)
    print(f"weighted: 9% {w(.09):.2f}, 10% {w(.10):.2f}, 10.5% {w(.105):.2f}, 11% {w(.11):.2f}; 30% below {w(.10) * .7:.2f}; return at {PRICE}: {solve(PRICE, w):.1%}, at the buy price {solve(w(.10) * .7, w):.1%}")
