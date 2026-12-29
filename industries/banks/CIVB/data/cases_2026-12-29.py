"""Rebuild the normal-profit sum, cases, stress, share-sale and kept-money tests in research.md. Run from the repo root:
python3 industries/banks/CIVB/data/cases_2026-12-29.py"""
import copy, pathlib, sys
import yaml
root = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "tools"))
import valuation as v
base = yaml.safe_load(open(root / "industries/banks/CIVB/valuation.yaml"))
B, SH, LOANS, PRICE = base["financial"]["bvps"], 20.712, 3292.9, base["market"]["price"]
print(f"book {552.7 / SH:.2f}, tangible {(552.7 - 130.4 - 10.8) / SH:.2f} (servicing rights counted as intangible)")

# Normal profit, $M a year, from Q3 2026
nii_q = 39.430 * 365 / 92
fsb = 1.7                          # purchase income from Farmers Savings Bank
notes = 75 * (0.0620 - 0.0325)     # $75M notes: 3.25% until 1 Dec 2026, then SOFR + 2.19 points (~6.2%)
nii = nii_q - fsb - notes
fees = (9.651 + 1.571 - 1.771) * 4 # without the bond sale loss and the fire insurance money
costs = 29.0 * 4                   # management guided 28.7-29.5 for Q4 2026


def eps(loss=0.0020, growth=0.04, extra=0.0, tax=0.185):
    pre = nii + fees - costs + extra
    prov = (loss + growth * 0.0129) * LOANS
    return pre, prov, (pre - prov) * (1 - tax) / SH


pre, prov, e = eps()
print(f"interest {nii_q:.1f} -{fsb} -{notes:.1f} = {nii:.1f}; fees {fees:.1f}; costs {costs:.1f} -> before losses {pre:.1f}; losses {prov:.1f}; tax {(pre - prov) * .185:.1f}; "
      f"net {e * SH:.1f}; EPS {e:.2f}; ROE {e / B:.2%}; on tangible {e / 19.87:.1%}")
print(f"each 0.1% of loans lost = ${LOANS * .001 * .815 / SH:.2f}; notes ${notes * .815 / SH:.3f}; rates -1 point {.024 * 153.9 * .815 / SH:.2f}, -3 points {.108 * 153.9 * .815 / SH:.2f}")
bear = eps(loss=0.0040, growth=0.03, extra=-6)[2]   # losses 0.40%, margin 0.15 point lower
bull = eps(loss=0.0010, growth=0.05, extra=8)[2]    # losses 0.10%, $270M of loans reprice, Kentucky purchase works
print(f"bear {bear:.2f} bull {bull:.2f}; stress: loss {LOANS * .03:.0f} vs {pre:.0f} -> {pre - LOANS * .03:.0f}; reserve 42.4")

cases = {
    "bear": dict(eps_normalized=round(bear, 2), sustainable_roe=bear / B, retention=0.67, growth_1_5=0.03, growth_6_10=0.03, exit_pb=0.75),
    "base": {},
    "last 12 months held ($2.95)": dict(eps_normalized=2.95, sustainable_roe=2.95 / B, retention=0.756, exit_pb=1.05),
    "bull": dict(eps_normalized=round(bull, 2), sustainable_roe=bull / B, retention=0.77, growth_1_5=0.065, growth_6_10=0.045, exit_pb=1.15),
}
for name, k in cases.items():
    d = copy.deepcopy(base)
    d["financial"].update(k)
    r, _ = v.value_financial(d)
    f = d["financial"]
    print(f"{name:30s} EPS {f['eps_normalized']:.2f} P/E at sale {f['exit_pb'] / f['sustainable_roe']:.1f} value {r['intrinsic_value']:.2f} "
          f"buy {r['buy_price']:.2f} (20% rule {r['price_for_target_return']:.2f}, margin {r['price_after_mos']:.2f}) return {r['expected_return_at_price']:.1%}")

h = base["history"]
E = {x["year"]: x["net_income"] for x in h}
D = {x["year"]: x["dividends"] for x in h}
bk = {x["year"]: x["equity_end"] for x in h}
kept = sum(E[y] - D[y] for y in range(2015, 2025))
k25 = kept + E[2025] - D[2025]
k21 = sum(E[y] - D[y] for y in range(2021, 2026))
print(f"kept 2015-24 {kept:.2f}: 2025 EPS {(E[2025] - E[2015]) / kept:.3f}; kept 2015-25 {k25:.2f}: normal {(2.60 - E[2015]) / k25:.3f}, last 12 months clean {(2.95 - E[2015]) / k25:.3f}")
print(f"from 2021: kept {k21:.2f}: normal {(2.60 - E[2021]) / k21:.3f}, clean {(2.95 - E[2021]) / k21:.3f}")
roe = [E[y] / bk[y - 1] for y in range(2016, 2026)]
print("ROE start-of-year", [f"{x:.1%}" for x in roe], f"avg {sum(roe) / 10:.1%}")
g = lambda a, b, n: (b / a) ** (1 / n) - 1
print(f"EPS {g(1.17, 2.64, 10):.1%} (normal {g(1.17, 2.60, 11):.1%}); since 2021 {g(2.63, 2.60, 5):.1%}; book {g(13.12, 26.69, 10.75):.1%}; tangible {g(9.36, 19.87, 10.75):.1%}; "
      f"tangible since 2021 {g(18.11, 19.87, 4.75):.1%}; return with dividends since end 2015 {g(9.71, PRICE, 11):.1%}, since end 2021 {g(20.80, PRICE, 5):.1%}")
# Year-end price to book: Webull prices are adjusted for dividends, so add them back
adj = {2019: 19.34, 2020: 14.53, 2021: 20.80, 2022: 19.23, 2023: 16.70, 2024: 19.82, 2025: 21.63}
nxt = {2019: (.44, 16), 2020: (.52, 22), 2021: (.56, 22.5), 2022: (.61, 17.5), 2023: (.64, 17.5), 2024: (.68, 21.5), 2025: (.72, 25)}
f, pb = 1.0, {}
for y in range(2025, 2018, -1):
    f *= 1 - nxt[y][0] / nxt[y][1]
    pb[y] = adj[y] / f / bk[y]
print("year-end P/B", {y: round(x, 2) for y, x in sorted(pb.items())}, f"avg {sum(pb.values()) / 7:.2f}")
# 2025 share sale and Farmers Savings Bank, per share
n0, n1, sold, fsbn = 15.488, 20.746, 3.788, 1.434
print(f"new shares {(sold + fsbn) / n0:.1%}; average price {(75.7 + 31.2) / (sold + fsbn):.2f}; "
      f"share sale alone: {75.7 * .045 * .815 / sold:.2f} a share earned on the new money at 4.5% before tax")
solo_tbv = (16.47 * n0 + 46.2 + 3.7 - 10.5 + 13.0 + 1.3) / n0     # no deal: profit + merger costs after tax, dividend on old count, bonds, intangibles
print(f"tangible book end 2025 without the deal ~{solo_tbv:.2f} vs 19.27")
print(f"price paid FSB {66.758 / 61.84:.2f}x net assets, {66.758 / (61.84 - 7.0):.2f}x tangible")
