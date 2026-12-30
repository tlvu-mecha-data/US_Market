"""BancFirst: ROA without one-time items against US banks, kept-dollar test, loan-loss history, stress, value cases. USD millions unless noted.
Run: python3 industries/banks/BANF/data/roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it)
Net income, ROA (daily average assets), margin, provisions: 10-K FY2007-25 and 10-Q Sep 2026. Groups: FDIC totals (same tables as the
First Financial and City Holding studies)."""
import csv, pathlib, statistics as s
T0, T1 = 0.37, 0.235   # tax on one-time items before / after the 2018 tax cut [Guess, near the federal plus Oklahoma rate]
# year: net income, reported ROA %, margin %, provision, year-end loans, one-time items before tax (gain +), after tax (gain +), what
Y = {
2007: (None, 1.49, 4.63, None, 2487, 7.8 + 3.1, 0, "private equity gains +7.8; insurance +3.1"),
2008: (44.4, 1.17, 4.05, 10.7, 2758, 6.1 + 1.8 + 1.2, 0, "bond gains +6.1; Visa +1.8; other +1.2"),
2009: (32.6, .78, 3.42, 10.4, 2739, -1.9, 0, "extra FDIC charge -1.9"),
2010: (42.3, .92, 3.37, 3.0, 2812, -1.5, 0, "net -1.5"),
2011: (45.6, .85, 3.20, 4.5, 3013, -.7, 0, "small"),
2012: (51.9, .91, 3.13, 3.1, 3242, 4.5, 0, "gains +4.5"),
2013: (54.3, .93, 3.04, 1.3, 3387, 0, 0, "none found"),
2014: (63.9, 1.00, 3.09, 3.1, 3861, 5.3 + 2.2 + 1.6, 0, "loan reserve method change +5.3; bought-loan income +2.2; securities +1.6"),
2015: (66.2, 1.01, 3.12, 7.7, 4232, 9.3 + 2.3 - 1.0, 0, "securities +9.3; bought-loan income +2.3; deal costs -1.0"),
2016: (70.7, 1.04, 3.25, 11.5, 4400, 1.2, 0, "property sale +1.2"),
2017: (86.4, 1.22, 3.44, 8.5, 4722, 4.4 + 2.7, -4.3 + 2.6, "private equity +4.4; late interest +2.7; tax-law change -4.3 and share-award tax +2.6 after tax"),
2018: (125.8, 1.66, 3.70, 3.8, 4976, -2.6, 0, "deal costs -2.6; lower tax rate from here on"),
2019: (134.9, 1.69, 3.85, 8.3, 5662, -3.1 - 2.3, 0, "Pegasus deal -3.1; tax-credit write-down -2.3"),
2020: (99.6, 1.06, 3.57, 62.6, 6395, 15.6, 0, "pandemic loan income +15.6 (62.6 provision left in)"),
2021: (167.6, 1.54, 3.15, -8.7, 6169, 36.4 + 8.7 + 2.5 + 2.0 + 3.3, 0, "pandemic loan income +36.4; reserve given back +8.7; branch +2.5; Vinita +2.0; workout stake +3.3"),
2022: (193.1, 1.56, 3.29, 10.1, 6944, 12.5 - 4.0 + 3.1 - 1.5 + 2.1, 0, "workout stake +12.5; bonds -4.0; old head office +3.1; deal -1.5; pandemic loan income +2.1"),
2023: (212.5, 1.75, 3.79, 7.5, 7657, 0, 0, "none large"),
2024: (216.4, 1.68, 3.73, 9.0, 8025, 0, 0, "none large"),
2025: (240.6, 1.70, 3.74, 5.7, 8541, 4.5 - 4.4 - 8.2, 0, "Visa +4.5; forced fund sale (Volcker) -4.4; property write-downs -8.2"),
}
ALLUS = {2007: .92, 2008: .13, 2009: -.10, 2010: .65, 2011: .89, 2012: 1.00, 2013: 1.06, 2014: 1.00, 2015: 1.03, 2016: 1.03, 2017: .95, 2018: 1.35, 2019: 1.27,
         2020: .72, 2021: 1.23, 2022: 1.12, 2023: 1.10, 2024: 1.14, 2025: 1.20}
B10 = {2008: -.24, 2009: -.35, 2010: .18, 2011: .76, 2012: 1.12, 2013: 1.13, 2014: 1.04, 2015: 1.03, 2016: .96, 2017: 1.01, 2018: 1.27, 2019: 1.26, 2020: 1.04,
       2021: 1.34, 2022: 1.27, 2023: 1.12, 2024: 1.09, 2025: 1.25}
OK = {2007: 1.39, 2008: 1.20, 2009: .79, 2010: 1.13, 2011: 1.18, 2012: 1.36, 2013: 1.23, 2014: 1.36, 2015: 1.34, 2016: 1.29, 2017: 1.23, 2018: 1.47, 2019: 1.24,
      2020: 1.26, 2021: 1.64, 2022: 1.41, 2023: 1.18, 2024: 1.21, 2025: 1.32}
EPS = dict(zip(range(2015, 2026), (2.09, 2.22, 2.65, 3.76, 4.05, 3.00, 5.03, 5.77, 6.34, 6.44, 7.11)))
DIV = dict(zip(range(2015, 2026), (.70, .74, .80, 1.02, 1.24, 1.32, 1.40, 1.52, 1.66, 1.78, 1.90)))
SHARES, PRICE = 34.07, 98.66            # diluted; Webull close Dec 29, 2026
CET1, RWA = 1815.5, 9771                # core capital before bond losses, Sep 30, 2026, before the Spirit purchase
EARN, ASSETS, LOANS = 14018, 15021, 8726
# margin, fees, costs, loan loss rate, growth 1-5, 6-10, after, spare capital credited
CASES = {"weak": (.0320, 195, 392, .0040, .03, .03, .025, 0), "base": (.0365, 200, 396, .0019, .05, .045, .03, 200),
         "good": (.0385, 205, 398, .0012, .06, .05, .03, 400)}


def value(profit, capital, g1, g2, gt, r):
    """Each year the bank keeps growth x capital and pays out the rest."""
    v, e, c = 0.0, profit, capital
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        e *= 1 + g
        v += (e - g * c) / (1 + r) ** t
        c *= 1 + g
    return (v + (e * (1 + gt) - gt * c) / (r - gt) / (1 + r) ** 10) / SHARES


WEIGHT = {"weak": .25, "base": .60, "good": .15}   # [Guess]: rates were near zero in ten of the last eighteen years


def solve(price, f):
    lo, hi = .04, .30
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > price else (lo, m)
    return lo


if __name__ == "__main__":
    rows = []
    for y, (ni, roa, nim, prov, loans, pre, aft, why) in Y.items():
        if ni is None: continue
        a = ni / roa * 100
        clean = ni - pre * (1 - (T0 if y < 2018 else T1)) - aft
        rows.append([y, ni, roa, round(clean, 1), round(clean / a * 100, 2), nim, round(prov / loans * 100, 2), ALLUS[y], B10[y], OK[y], why])
    with pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "net_income", "roa_reported_pct", "net_income_without_one_time", "roa_without_one_time_pct", "margin_pct", "set_aside_pct_of_loans",
                    "us_commercial_banks_roa_pct", "banks_1_10bn_roa_pct", "oklahoma_banks_roa_pct", "one_time_items_pre_tax_unless_noted"])
        w.writerows(rows)
    for r in rows: print(r[:10])
    for a, b in ((2008, 2012), (2009, 2016), (2013, 2015), (2016, 2025), (2018, 2025), (2021, 2025), (2008, 2025)):
        q = [r for r in rows if a <= r[0] <= b]
        print(a, b, "reported %.2f mid %.2f | clean %.2f mid %.2f min %.2f max %.2f | US %.2f | 1-10bn %.2f | Oklahoma %.2f | set aside %.3f%%" % (
            s.mean(r[2] for r in q), s.median(r[2] for r in q), s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), max(r[4] for r in q),
            s.mean(r[7] for r in q), s.mean(r[8] for r in q), s.mean(r[9] for r in q), s.mean(r[6] for r in q)))
    earned = sum(EPS[y] for y in range(2015, 2025)); paid = sum(DIV[y] for y in range(2015, 2025))
    for end, e in (("2025", 7.11), ("last 12 months", 7.54), ("normal", None)):
        if e: print(f"kept-dollar test: earned {earned:.2f}, paid {paid:.2f}, kept {earned - paid:.2f}; to {end}: {(e - 2.09) / (earned - paid):.1%}")
    # without the 2018 tax cut: 2015 at today's tax rate
    e15 = 2.09 * (1 - .217) / (1 - .335); print(f"2015 profit per share at today's tax {e15:.2f}: {(7.11 - e15) / (earned - paid):.1%}")
    print(f"spare core capital over 12%: {CET1 - .12 * RWA:.0f}, over 14%: {CET1 - .14 * RWA:.0f}")
    fair = {}; funcs = {}
    for n, (m, fee, cost, ll, g1, g2, gt, spare) in CASES.items():
        before = (EARN - spare) * m + fee - cost
        ni = (before - LOANS * ll) * (1 - .217)
        f = lambda r, ni=ni, spare=spare, g1=g1, g2=g2, gt=gt: value(ni, CET1 - spare, g1, g2, gt, r) + spare / SHARES
        fair[n] = f(.10); funcs[n] = f
        print(f"{n}: before losses {before:.1f}, losses {LOANS * ll:.1f}, profit {ni:.1f}, EPS {ni / SHARES:.2f}, ROA {ni / (ASSETS - spare):.2%}, on capital {ni / (CET1 - spare):.1%} | "
              f"9% {f(.09):.2f}, 10% {f(.10):.2f}, 10.5% {f(.105):.2f}, 11% {f(.11):.2f} | per share spare {spare / SHARES:.2f} | {f(.10) / (ni / SHARES):.1f}x | return at {PRICE}: {solve(PRICE, f):.1%}")
        if n == "base":
            for rate, what in ((.0098, "2020-size loss year"), (.02, "2% of loans lost")):
                bad = (before - LOANS * rate) * (1 - .217); print(f"   {what}: {LOANS * rate:.0f} set aside, EPS {bad / SHARES:.2f}, ROA {bad / ASSETS:.2%}")
            low = (EARN * .0315 + fee - cost - LOANS * ll) * (1 - .217); print(f"   2021 margin 3.15%: EPS {low / SHARES:.2f}, ROA {low / ASSETS:.2%}")
            print(f"   no spare capital credited: {value((EARN * m + fee - cost - LOANS * ll) * .783, CET1, g1, g2, gt, .10):.2f}")
            print(f"   stress 10% x 30%: {LOANS * .03:.0f} against {before:.0f} before losses")
    w = lambda r: sum(WEIGHT[n] * funcs[n](r) for n in funcs)
    print(f"weighted: 9% {w(.09):.2f}, 10% {w(.10):.2f}, 11% {w(.11):.2f}; 30% below {w(.10) * .7:.2f}; return at {PRICE}: {solve(PRICE, w):.1%}, at the buy price {solve(w(.10) * .7, w):.1%}")
    print(f"five years: price goes to {w(.10) * 1.05 ** 5:.0f} from {PRICE}, dividends about {sum(2.08 * 1.06 ** t for t in range(1, 6)):.1f}")
