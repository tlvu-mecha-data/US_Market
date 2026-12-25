"""Steps and cases in research.md section 7. Run from the repo root: python3 industries/consumer_finance/ALLY/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

PRICE = 38.25
SHARES = 300.5   # outstanding, Sep 30, 2026
DILUTED = 305    # normal year, between 300.5M outstanding and the 308.1M diluted average


def run(name, book, roe, keep, exit_pb, mos=0.35):
    d = {"ticker": "ALLY", "type": "financial", "risk": "medium-high", "market": {"price": PRICE}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)}
    r = v.value_financial(d)[0]
    print(f"{name:34s} EPS {book*roe:5.2f} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")


def eps(nii, other, costs, losses, tax=0.22, pref=140):
    """Normal profit per share from its parts, USD millions."""
    return ((nii + other - costs - losses) * (1 - tax) - pref) / DILUTED


# Tangible common book, Sep 30, 2026
common = 14970 - 1976
tang = common - 187
print("common book/share", round(common / SHARES, 2), " tangible", round(tang / SHARES, 2))
adj = 41.00  # company: also takes off the bond discount left on old debt, after tax
book = round(adj - (4218 - 3968) * 0.79 / SHARES, 2)
print("company adjusted 41.00, less bond losses not in the books:", book)

print("normal EPS, base", round(eps(6850, 2200, 5100, 1980), 2))
print("normal EPS, bear", round(eps(6500, 2150, 5150, 2300), 2))
print("normal EPS, bull", round(eps(7250, 2250, 5100, 1850), 2))
print("normal EPS, margin of 2023-25 (3.35%)", round(eps(6340, 2200, 5100, 1980), 2))

run("old inputs", 41.00, 0.12, 0.60, 1.1)
run("book less hidden bond losses", book, 0.12, 0.60, 1.1)
run("normal ROE 11.3%", book, 0.113, 0.60, 1.1)
run("keep 45%", book, 0.113, 0.45, 1.1)
run("exit 1.0x = base", book, 0.113, 0.45, 1.0)
run("exit 0.9x ", book, 0.113, 0.45, 0.9)
run("ten-year ROE without the boom, 9%", book, 0.09, 0.45, 0.9)
bear_book = book - 3682 * 0.18 * 0.78 / SHARES   # the 10-K's milder downside: reserve +18%
print("bear book", round(bear_book, 2))
run("bear", bear_book, 0.07, 0.40, 0.7)
run("bull", book, 0.15, 0.40, 1.2)

# ROE on start-of-year common equity, and without the 2021-22 boom
eq = {2015: 12743, 2016: 13317, 2017: 13494, 2018: 13268, 2019: 14416, 2020: 14703, 2021: 14726, 2022: 10535, 2023: 11379, 2024: 11579, 2025: 13174}
ni = {2016: 1037, 2017: 929, 2018: 1263, 2019: 1715, 2020: 1085, 2021: 3003, 2022: 1604, 2023: 847, 2024: 558, 2025: 742}
roe = {y: ni[y] / eq[y - 1] for y in ni}
print({y: f"{r:.1%}" for y, r in roe.items()}, "average", f"{sum(roe.values())/10:.1%}")
# Boom: car-loan losses under 1.3% of ~$75B-81B, lease gains above $600 a car, investment gains 2021
b21 = (0.013 - 0.003) * 75000 + (2693 - 600) * 127708 / 1e6 + 285
b22 = (0.013 - 0.010) * 81000 + (1533 - 600) * 110634 / 1e6
print("boom pre-tax 2021, 2022:", round(b21), round(b22))
adj_ni = dict(ni); adj_ni[2021] -= b21 * 0.78; adj_ni[2022] -= b22 * 0.78
r2 = {y: adj_ni[y] / eq[y - 1] for y in ni}
print("2021, 2022 without it:", f"{r2[2021]:.1%} {r2[2022]:.1%}", "ten-year average", f"{sum(r2.values())/10:.1%}")

# Kept-dollar test per share
E = {2016: 2.15, 2017: 2.04, 2018: 2.95, 2019: 4.34, 2020: 2.88, 2021: 8.22, 2022: 5.03, 2023: 2.78, 2024: 1.80, 2025: 2.37}
D = {2016: .16, 2017: .40, 2018: .56, 2019: .68, 2020: .76, 2021: .88, 2022: 1.2, 2023: 1.2, 2024: 1.2, 2025: 1.2}
kept = sum(E[y] - D[y] for y in range(2017, 2026))
print("kept 2017-25 per share", round(kept, 2), "to 2025:", round((2.37 - 2.15) / kept, 3), "to last 12m:", round((4.37 - 2.15) / kept, 3), "to normal:", round((4.56 - 2.15) / kept, 3))

# Buybacks
bb = [(326, 17.043), (753, 34.122), (939, 35.068), (1039, 34.729), (106, 3.937), (1994, 40.018), (1650, 41.778), (33, 1.1), (38, 1.0), (59, 1.47), (469, 11.0)]
print("buybacks $M, shares M, average:", sum(a for a, _ in bb), round(sum(s for _, s in bb), 1), round(sum(a for a, _ in bb) / sum(s for _, s in bb), 2))
print("2021-22:", 1994 + 1650, round(40.018 + 41.778, 1), round(3644 / 81.796, 2), " 2016H2-2020:", round(sum(a for a, _ in bb[:5]) / sum(s for _, s in bb[:5]), 2))

# Stress gate
print("stress loss", round(147959 * .03), "pre-provision profit", 6850 + 2200 - 5100, "reserve 3682")
# Price to common book at year end (Webull's dividend-adjusted closes, with later dividends added back; approximate)
px = {2025: 43.95, 2024: 33.83, 2023: 31.80, 2022: 21.31, 2021: 40.13, 2020: 29.50, 2019: 24.47, 2018: 17.74, 2017: 22.36, 2016: 14.33}
bk = {2016: 28.52, 2017: 30.87, 2018: 32.77, 2019: 38.51, 2020: 39.24, 2021: 43.58, 2022: 35.20, 2023: 37.62, 2024: 37.91, 2025: 42.70}
f = 1 - 1.20 / 41
out = {}
for y in range(2025, 2015, -1):
    p = px[y] / f
    out[y] = (round(p, 1), round(p / bk[y], 2))
    f *= 1 - D[y] / p
print(out, "average", round(sum(x[1] for x in out.values()) / 10, 2), "now", round(PRICE / (common / SHARES), 2),
      "exit 1.0x on our book =", round(book / (common / SHARES), 2), "x common book")
