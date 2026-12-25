"""Steps and cases in research.md section 7. Run from the repo root: python3 industries/insurance/ACGL/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

PRICE = 103.32
SHARES = 326.4   # outstanding, Sep 30, 2026
DILUTED = 333    # outstanding plus the usual ~2% dilution


def run(name, book, roe, keep, exit_pb, mos=0.30, **two_stage):
    d = {"ticker": "ACGL", "type": "financial", "risk": "medium", "market": {"price": PRICE}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20, **two_stage)}
    r = v.value_financial(d)[0]
    print(f"{name:42s} EPS {book*roe:5.2f} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")


def eps(name, ins, re, mtg, nii, funds, affiliates=130, corp=60, interest=225, amort=100, tax=0.16, pref=40):
    """ins/re/mtg = (premium earned, combined ratio). USD millions."""
    uw = [p * (1 - c) for p, c in (ins, re, mtg)]
    pre = sum(uw) + nii + funds + affiliates - corp - interest - amort
    net = pre * (1 - tax) - pref
    print(f"{name:12s} underwriting {[round(u) for u in uw]} = {sum(uw):.0f}  pre-tax {pre:.0f}  to common {net:.0f}  EPS {net/DILUTED:.2f}")
    return net / DILUTED


# Averages of the yearly combined ratios and storm points, 2016-2025
ins = [97.1, 109.1, 101.3, 101.5, 104.5, 96.7, 95.0, 91.7, 94.8, 95.2]
rei = [78.6, 99.9, 94.5, 94.9, 99.5, 94.2, 92.2, 81.4, 83.2, 80.8]
mtg = [51.4, 36.0, 28.9, 24.9, 59.0, 27.1, -7.7, 9.3, 12.6, 14.6]
cat_i = [2.2, 10.3, 3.4, 1.4, 9.5, 5.6, 5.2, 2.7, 4.6, 4.4]
cat_r = [4.1, 16.0, 10.1, 5.7, 20.1, 16.5, 13.9, 6.8, 11.8, 8.5]
for n, x in (("insurance CR", ins), ("reinsurance CR", rei), ("mortgage CR", mtg), ("insurance storms", cat_i), ("reinsurance storms", cat_r)):
    print(n, "10-year average", round(sum(x) / 10, 1))
# Reinsurance today: 77.2 reported, 5.3 storms, releases 382 of 5,458 premium
print("reinsurance 9M26 with average storms, no releases:", round(77.2 - 5.3 + 382 / 5458 * 100 + 11.4, 1))
print("mortgage 9M26 without releases:", round(23.4 + 141 / 839 * 100, 1))

soft = eps("soft", (7500, .99), (6000, .94), (1080, .35), 1600, 450)
norm = eps("average", (7600, .965), (6800, .89), (1110, .32), 1700, 525)
hard = eps("strong", (7700, .95), (7500, .82), (1150, .22), 1750, 600)
mix = 0.4 * soft + 0.6 * norm
print("next five years: two soft, three average:", round(mix, 2))

common = 22162
book = common / SHARES
dta = 835 / SHARES          # goodwill/intangible part of the deferred tax asset, FY2025 10-K
base = round(book - dta, 2)
print("common book/share", round(book, 2), " less tax credit asset", round(dta, 2), "=", base, " tangible", round((common - 1133) / SHARES, 2))
print("normal ROE on that book:", f"{mix/base:.1%}")

run("old file", 70.44, 0.15, 0.70, 1.6, eps_normalized=10.5, growth_1_5=0.07)
run("preferred out of book", 67.90, 0.15, 0.70, 1.6, eps_normalized=10.12, growth_1_5=0.07)
run("Bermuda tax asset out", base, 0.15, 0.70, 1.6, eps_normalized=round(base * .15, 2), growth_1_5=0.07)
run("normal ROE 13%, one-stage", base, 0.13, 0.70, 1.6)
run("keep 40%", base, 0.13, 0.40, 1.6)
run("exit 1.4x = base", base, 0.13, 0.40, 1.4)
run("bear", round(book - 4.0, 2), 0.10, 0.40, 1.1)
run("bull", 67.90, 0.16, 0.40, 1.6)
run("base, exit 1.2x", base, 0.13, 0.40, 1.2)
run("base, ROE 15%, exit 1.5x", base, 0.15, 0.40, 1.5)

# ROE per share on start-of-year common book
B = {2015: 15.88, 2016: 18.40, 2017: 20.30, 2018: 21.52, 2019: 26.42, 2020: 30.31, 2021: 33.56, 2022: 32.62, 2023: 46.94, 2024: 53.11, 2025: 65.11}
E = {2016: 1.78, 2017: 1.36, 2018: 1.73, 2019: 3.87, 2020: 3.32, 2021: 5.23, 2022: 3.80, 2023: 11.62, 2024: 11.19, 2025: 11.60}
roe = {y: E[y] / B[y - 1] for y in E}
x23 = (11.62 - 1179 / 378.8)
print({y: f"{r:.1%}" for y, r in roe.items()}, "average", f"{sum(roe.values())/10:.1%}")
r2 = dict(roe); r2[2023] = x23 / B[2022]
print("2023 without the tax credit: EPS", round(x23, 2), f"{r2[2023]:.1%}", "average", f"{sum(r2.values())/10:.1%}",
      " 2016-22 average", f"{sum(roe[y] for y in range(2016, 2023))/7:.1%}")
print("5-year average reported", f"{sum(roe[y] for y in range(2021, 2026))/5:.1%}", "without credit", f"{sum(r2[y] for y in range(2021, 2026))/5:.1%}")
print("book growth 2015-25:", f"{(65.11/15.88)**.1-1:.1%}", "with the $5 payout:", f"{(70.11/15.88)**.1-1:.1%}", " without the tax credit left:", f"{((70.11-3.1)/15.88)**.1-1:.1%}")

# Kept-dollar test, per share (profits kept 2017-2025, less the $5 special payout)
kept = sum(E[y] for y in range(2017, 2026)) - 5
print("kept per share 2017-25", round(kept, 2), " to 2025:", round((11.60 - 1.78) / kept, 3), " to normal:", round((mix - 1.78) / kept, 3))
# Company level: buybacks taken out, UGC shares added, operating profit
ni = {2016: 665, 2017: 567, 2018: 714, 2019: 1595, 2020: 1364, 2021: 2093, 2022: 1436, 2023: 4403, 2024: 4272, 2025: 4359}
back = 283 + 3 + 83 + 1234 + 586 + 24 + 1900 + 1900   # 2016 not checked
k = sum(ni.values()) - back + 1100
print("company kept 2016-25 plus UGC shares:", k, " operating profit 577->3,700:", round((3700 - 577) / k, 3), " to normal:", round((mix * DILUTED - 577) / k, 3))
print("returned 2021-Sep26 / profit:", f"{(1234+586+0+1924+1900+3400)/(2093+1436+4403+4272+4359+3109):.0%}")

# Price to common book at year end (Webull closes adjusted for the $5 payout; undone with 74.27 / 70.62)
f = 74.27 / 70.623
px = {2015: 22.378 * f, 2016: 27.132 * f, 2017: 28.841 * f, 2018: 24.971 * f, 2019: 40.622 * f, 2020: 33.719 * f, 2021: 42.267 * f, 2022: 59.697 * f, 2023: 74.27, 2024: 92.35, 2025: 95.92}
pb = {y: round(px[y] / B[y], 2) for y in px}
print("P/B", pb, "average", round(sum(pb.values()) / 11, 2), "now", round(PRICE / book, 2))
print("exit 1.4x on our book =", round(1.4 * base / book, 2), "x common book, P/E", round(1.4 / .13, 1))

# Stress: one-in-250 Florida storm, housing scenario, funds and shares down 25%
storm, housing, assets = 1900, 1200, .25 * (7126 + 2400)
hit = storm + housing + assets
print("storm % of common equity", f"{storm/common:.1%}", " housing", f"{housing/common:.1%}", " all three", round(hit), f"{hit/common:.1%}",
      " after a normal year's pre-tax profit", round(hit - 3500))
print("reserves short by the 1-in-10 case:", f"{4500/common:.1%} of common equity before tax,", round(4500 * .85 / SHARES, 2), "a share after tax")
