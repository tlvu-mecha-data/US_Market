"""Home BancShares: ROA without one-time items and at an even loan-loss charge, loan-loss history, kept-dollar test, stress, value cases.
USD millions unless noted. Run: python3 industries/banks/HOMB/data/roa_and_cases_2026-12-30.py  (writes roa_clean_2026-12-30.csv next to it)
Sources: 10-K FY2007-25, fourth-quarter releases, 10-Q Sep 2026. Bank groups: FDIC totals, same tables as the City Holding, First Financial and
BancFirst studies."""
import csv, pathlib, statistics as s
# year: net income, average assets, provision (all), net charge-offs, year-end loans
Y = {2008: (10.1, 2584.9, 27.0, 19.4, 1956.2), 2009: (26.8, 2607.0, 11.2, 8.6, 1950.3), 2010: (17.6, 3225.2, 72.9, 62.5, 2462.9),
     2011: (54.7, 3658.3, 3.5, 4.7, 2241.8), 2012: (63.0, 3978.7, 2.8, 10.2, 2716.1), 2013: (66.5, 4654.2, 5.2, 15.5, 4477.0), 2014: (113.1, 6952.4, 22.7, 10.3, 5057.5),
     2015: (138.2, 8211.0, 25.2, 12.4, 6641.6), 2016: (177.1, 9568.9, 18.6, 7.8, 7387.7), 2017: (135.1, 11499.1, 44.3, 14.0, 10331.2), 2018: (300.4, 14567.2, 4.3, 5.8, 11071.9),
     2019: (289.5, 15028.5, 1.3, 8.0, 10869.7), 2020: (214.4, 16137.3, 129.3, 12.4, 11220.7), 2021: (319.0, 17459.0, -4.8, 8.8, 9836.1), 2022: (305.3, 22553.3, 63.6, 14.0, 14409.5),
     2023: (392.9, 22217.9, 12.1, 13.4, 14424.7), 2024: (402.2, 22754.4, 48.1, 60.8, 14764.5), 2025: (475.4, 22690.0, 20.9, 2.4, 15687.0)}
CLEAN_OLD = {2008: .43, 2009: 1.06, 2010: -.05, 2011: 1.31, 2012: 1.47, 2013: 1.55, 2014: 1.65}  # without failed-bank gains and extras, merger costs, securities; provisions left in
# from 2015: profit before tax, one-time items before tax (gain +, provisions not included), first-day provision on bought loans, purchase-loan income, tax on items, after-tax items, average loans, what
D = {
2015: (218.5, 1.6 - 4.8 - 9.4, 0, 48.4, .39225, 0, 5732.3, "failed-bank gain +1.6; deal costs -4.8; FDIC loss-share cost -9.4"),
2016: (282.6, -.4 - 3.8 - .8 + .7, 0, 42.2, .39225, 0, 6986.8, "loss-share exit -3.8; others -0.5"),
2017: (271.1, 3.8 - 25.7 - .6 + 2.1, 0, 35.7, .39225, -36.9, 8403.2, "deal costs -25.7; purchase gain +3.8; tax-law change -36.9 after tax. Irma: 32.9 set aside"),
2018: (395.5, -6.0 - .5, 0, 41.5, .26135, 0, 10618.8, "deal costs -6.0. Lower tax rate from here on"),
2019: (385.6, -.9 + 3.0 + 2.3 - 1.5, 0, 35.9, .26135, -3.7, 10961.6, "special dividend +3.0; FDIC credit +2.3; insurance tax -3.7 after tax"),
2020: (277.7, 19.0 + 5.4, 9.3, 27.4, .245, 0, 11504.1, "pandemic loan income about +19; special dividends +10.2; others -4.8"),
2021: (416.8, 35.9 + 18.3, 0, 20.2, .245, 0, 10375.5, "pandemic loan income about +36; special dividends +12.5; shares +7.2; old losses recovered +5.1"),
2022: (394.6, -49.6 - 1.3 + 1.4 - 2.1 + 10.0 + 6.7 - .2, 58.6, 16.3, .245, 0, 12941.0, "Happy deal costs -49.6 and first-day reserve -58.6; lawsuit +10.0; old losses recovered +6.7"),
2023: (511.9, -13.0 + 3.1 - 1.1 + 3.5, 0, 10.6, .245, 0, 14314.7, "special FDIC charge -13.0; others +5.5"),
2024: (522.3, -2.3 + .3 + 2.1 + 3.0, 0, 8.1, .245, -2.0, 14675.0, "small; hurricanes: 33.4 set aside"),
2025: (611.8, 14.6, 0, 5.1, .245, 0, 15169.9, "special equity income +7.4; shares +2.4; old losses +2.0; debt gain +1.9; others +0.9"),
}
ALLUS = {2008: .13, 2009: -.10, 2010: .65, 2011: .89, 2012: 1.00, 2013: 1.06, 2014: 1.00, 2015: 1.03, 2016: 1.03, 2017: .95, 2018: 1.35, 2019: 1.27, 2020: .72, 2021: 1.23, 2022: 1.12, 2023: 1.10, 2024: 1.14, 2025: 1.20}
EPS = dict(zip(range(2015, 2026), (1.01, 1.26, .89, 1.73, 1.73, 1.30, 1.94, 1.57, 1.94, 2.01, 2.41)))
DIV = dict(zip(range(2015, 2026), (.275, .3425, .40, .46, .51, .53, .56, .66, .72, .75, .805)))
SHARES, PRICE = 200.05, 25.62           # diluted; Webull close Dec 29, 2026
CET1, RWA = 3287.3, 19693.6             # core capital before bond losses, Sep 30, 2026
BONDS = 233.8 + (1252.3 - 1093.4) * (1 - .2435)   # after-tax bond losses: in equity, plus bonds held to maturity
EARN, ASSETS, LOANS, TAX = 21429, 24220, 16911, .226
# margin on earning assets, fees, costs, loan loss rate, growth 1-5, 6-10, after, spare capital credited
CASES = {"weak": (.0385, 178, 490, .0075, .025, .025, .025, 0), "base": (.0430, 184, 484, .0049, .04, .04, .03, 400), "good": (.0450, 190, 484, .0025, .055, .05, .03, 570)}
WEIGHT = {"weak": .25, "base": .60, "good": .15}   # [Guess], the same as in the BancFirst study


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
    years = sorted(Y)
    prov = {y: Y[y][2] / Y[y][4] for y in years}; nco = {y: Y[y][3] / Y[y][4] for y in years}
    even = s.mean(prov.values())
    print("set aside, average of the yearly rates 2008-25: %.3f%%; weighted by loans %.3f%% | charged off %.3f%%; weighted %.3f%%" % (
        even * 100, sum(Y[y][2] for y in years) / sum(Y[y][4] for y in years) * 100, s.mean(nco.values()) * 100, sum(Y[y][3] for y in years) / sum(Y[y][4] for y in years) * 100))
    rows = []
    for y in years:
        ni, a, p, c, l = Y[y]; row = [y, ni, round(ni / a * 100, 2), None, None, None, round(prov[y] * 100, 2), round(nco[y] * 100, 2), ALLUS[y], ""]
        if y in D:
            pre, one, first, acc, t, aft, al, why = D[y]
            clean = ni - (one - first) * (1 - t) - aft
            strict = clean - acc * (1 - t)
            flat = strict + (p - first - even * al) * (1 - t)
            row[3:6] = [round(x / a * 100, 2) for x in (clean, strict, flat)]; row[9] = why
        else:
            row[3] = CLEAN_OLD[y]
        rows.append(row); print(row[:9])
    with pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "net_income", "roa_reported_pct", "roa_without_one_time_pct", "roa_also_without_purchase_loan_income_pct", "roa_also_with_even_loss_charge_pct", "set_aside_pct_of_loans",
                    "charged_off_pct_of_loans", "us_commercial_banks_roa_pct", "one_time_items_pre_tax_unless_noted"])
        w.writerows(rows)
    for a, b in ((2008, 2012), (2013, 2015), (2016, 2025), (2021, 2025)):
        q = [r for r in rows if a <= r[0] <= b]
        print(a, b, "reported %.2f mid %.2f min %.2f | one-time out %.2f" % (s.mean(r[2] for r in q), s.median(r[2] for r in q), min(r[2] for r in q), s.mean(r[3] for r in q)),
              "| no purchase income %.2f mid %.2f min %.2f | even losses %.2f min %.2f" % (s.mean(r[4] for r in q), s.median(r[4] for r in q), min(r[4] for r in q), s.mean(r[5] for r in q), min(r[5] for r in q)) if a >= 2016 else "",
              "| US %.2f" % s.mean(r[8] for r in q))
    earned = sum(EPS[y] for y in range(2015, 2025)); paid = sum(DIV[y] for y in range(2015, 2025)); kept = earned - paid
    e15 = 1.01 * (1 - TAX) / (1 - 80.292 / 218.491)
    print(f"kept-dollar test: earned {earned:.2f}, paid {paid:.2f}, kept {kept:.2f}; to 2025 {(2.41 - 1.01) / kept:.1%}; last 12 months {(2.44 - 1.01) / kept:.1%}; at today's tax {(2.41 - e15) / kept:.1%}")
    k5 = sum(EPS[y] - DIV[y] for y in range(2019, 2025)); print(f"from 2019: {(2.41 - 1.73) / k5:.1%}")
    print(f"core capital {CET1 / RWA:.2%}; spare over 12% {CET1 - .12 * RWA:.0f}; after-tax bond losses {BONDS:.0f} = {BONDS / SHARES:.2f} a share; spare after them {CET1 - .12 * RWA - BONDS:.0f}; ratio after them {(CET1 - BONDS) / RWA:.1%}")
    funcs = {}
    for n, (m, fee, cost, ll, g1, g2, gt, spare) in CASES.items():
        before = (EARN - spare) * m + fee - cost; ni = (before - LOANS * ll) * (1 - TAX)
        f = lambda r, ni=ni, spare=spare, g1=g1, g2=g2, gt=gt: value(ni, CET1 - spare, g1, g2, gt, r) + spare / SHARES
        funcs[n] = f
        print(f"{n}: interest income {(EARN - spare) * m:.0f}, before losses {before:.0f}, losses {LOANS * ll:.0f}, profit {ni:.0f}, EPS {ni / SHARES:.2f}, ROA {ni / (ASSETS - spare):.2%}, on core capital {ni / (CET1 - spare):.1%} | "
              f"9% {f(.09):.2f}, 10% {f(.10):.2f}, 11% {f(.11):.2f} | spare a share {spare / SHARES:.2f} | {f(.10) / (ni / SHARES):.1f}x | return at {PRICE}: {solve(PRICE, f):.1%}")
        if n == "base":
            for rate, what in ((.0296, "2010 again"), (.0114, "0.0114: pandemic-size year"), (.0036, "charge-offs only, 0.36%")):
                bad = (before - LOANS * rate) * (1 - TAX); print(f"   {what}: {LOANS * rate:.0f} set aside, EPS {bad / SHARES:.2f}, ROA {bad / ASSETS:.2%}")
            print(f"   three bad years like 2008-10 (4.6% of loans): {LOANS * .046:.0f} against {3 * before:.0f} before losses")
            print(f"   stress 10% x 30%: {LOANS * .03:.0f} against {before:.0f} before losses")
            print(f"   no spare capital credited: {value((EARN * m + fee - cost - LOANS * ll) * (1 - TAX), CET1, g1, g2, gt, .10):.2f}; growth 3%: {value(ni, CET1 - spare, .03, .03, .03, .10) + spare / SHARES:.2f}; 5%: {value(ni, CET1 - spare, .05, .05, .03, .10) + spare / SHARES:.2f}")
            print(f"   margin 0.10 point: {EARN * .001 * (1 - TAX) / SHARES:.3f} a share; rates 2 points lower (-9.9% of 968 interest income): {968 * .099 * (1 - TAX) / SHARES:.2f} a share; biggest borrower, half lost: {289.1 / 2 * (1 - TAX) / SHARES:.2f}")
    w = lambda r: sum(WEIGHT[n] * funcs[n](r) for n in funcs)
    print(f"weighted: 9% {w(.09):.2f}, 10% {w(.10):.2f}, 11% {w(.11):.2f}; 30% below {w(.10) * .7:.2f}; 25% below {w(.10) * .75:.2f}; return at {PRICE}: {solve(PRICE, w):.1%}, at the buy price {solve(w(.10) * .7, w):.1%}")
