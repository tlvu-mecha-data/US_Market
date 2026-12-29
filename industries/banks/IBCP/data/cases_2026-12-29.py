"""Rebuild the normal-profit sum, cases, stress, kept-money and purchase sums in research.md. Run from the repo root:
python3 industries/banks/IBCP/data/cases_2026-12-29.py"""
import copy, pathlib, sys
import yaml
root = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "tools"))
import valuation as v
base = yaml.safe_load(open(root / "industries/banks/IBCP/valuation.yaml"))
B, SH, LOANS, ASSETS, PRICE = base["financial"]["bvps"], 22.08, 4897.1, 6263.6, base["market"]["price"]
print(f"book {577.3 / SH:.2f}, tangible {510.0 / SH:.2f}, bonds outside book {36.6 * .79 / SH:.2f} a share; P/B {PRICE / B:.2f}, P/TBV {PRICE / (510.0 / SH):.2f}")

# Normal profit, $M a year, from Q3 2026 (first quarter with Highpoint in it)
nii_q = 55.3 * 365 / 92
accretion = 0.93 * 4             # purchase income on Highpoint's loans
margin = 0.06 / 100 * 5800       # 3.82% is 3.76% without purchase income; we count 3.70% on ~5,800 of earning assets
nii = nii_q - accretion - margin
fees = (15.8 - 3.4) * 4          # without the gain on mortgage servicing rights
costs = (44.8 - 3.5) * 4 - 5.0   # without merger costs; ~$5M a year of Highpoint savings still to come [Guess]


def eps(loss=0.0025, growth=0.04, extra=0.0, tax=0.19):
    pre = nii + fees - costs + extra
    prov = (loss + growth * 0.0151) * LOANS
    return pre, prov, (pre - prov) * (1 - tax) / SH


pre, prov, e = eps()
print(f"interest {nii_q:.1f} - {accretion:.1f} - {margin:.1f} = {nii:.1f}; fees {fees:.1f}; costs {costs:.1f} -> before losses {pre:.1f}; losses {prov:.1f}; "
      f"tax {(pre - prov) * .19:.1f}; net {e * SH:.1f}; EPS {e:.2f}; ROA {e * SH / ASSETS:.2%}; ROE {e / B:.2%}; on tangible {e * SH / 510:.1%}")
print(f"each 0.1% of loans lost = ${LOANS * .001 * .81 / SH:.2f}; 0.1 point of margin = ${5.8 * .81 / SH:.2f}")
bear = eps(loss=0.0050, growth=0.02, extra=-10)[2]   # losses 0.50%, margin ~0.17 point lower
bull = eps(loss=0.0015, growth=0.05, extra=7)[2]     # losses 0.15%, margin stays 3.82%
print(f"bear {bear:.2f} (ROA {bear * SH / ASSETS:.2%}) bull {bull:.2f} (ROA {bull * SH / ASSETS:.2%})")
print(f"stress: 10% x 30% loss {LOANS * .03:.0f} vs {pre:.0f} -> {pre - LOANS * .03:.0f}; reserve 73.7; 2007-13 again (11.5% of loans) {LOANS * .115:.0f} vs seven years of {pre:.0f} = {7 * pre:.0f}")

cases = {
    "bear": dict(eps_normalized=round(bear, 2), sustainable_roe=bear / B, retention=0.60, growth_1_5=0.02, growth_6_10=0.03, exit_pb=0.90),
    "base": {},
    "last 12 months held ($3.40)": dict(eps_normalized=3.40, sustainable_roe=3.40 / B, exit_pb=1.25),
    "bull": dict(eps_normalized=round(bull, 2), sustainable_roe=bull / B, retention=0.68, growth_1_5=0.065, growth_6_10=0.045, exit_pb=1.40),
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
N = base["financial"]["eps_normalized"]
for y0 in (2015, 2018, 2021):
    kept = sum(E[y] - D[y] for y in range(y0, 2025))
    print(f"kept {y0}-24 {kept:.2f}: 2025 EPS {(E[2025] - E[y0]) / kept:.3f}; normal {(N - E[y0]) / (kept + E[2025] - D[2025]):.3f}")
roe = [E[y] / bk[y - 1] for y in range(2016, 2026)]
print("ROE start-of-year", [f"{x:.1%}" for x in roe], f"avg {sum(roe) / 10:.1%}")
g = lambda a, b, n: (b / a) ** (1 / n) - 1
print(f"EPS 2015-25 {g(E[2015], E[2025], 10):.1%}; 2018-25 {g(E[2018], E[2025], 7):.1%}; 2021-25 {g(E[2021], E[2025], 4):.1%}; tangible 2015-Sep26 {g(11.18, 23.10, 10.75):.1%}; since 2021 {g(17.33, 23.10, 4.75):.1%}")
adj = {2014: 8.82, 2015: 10.48, 2016: 15.27, 2017: 16.03, 2018: 15.47, 2019: 17.23, 2020: 14.77, 2021: 19.83, 2022: 20.70, 2023: 23.60, 2024: 32.68, 2025: 31.54}
print(f"return with dividends: since end 2014 {g(adj[2014], PRICE, 12):.1%}, since 2015 {g(adj[2015], PRICE, 11):.1%}, since 2021 {g(adj[2021], PRICE, 5):.1%}, 2025-26 {PRICE / adj[2025] - 1:.1%}")
# Year-end price to book: Webull prices are adjusted for dividends, so add them back (dividend paid next year / average price)
nxt = {2016: (.42, 21), 2017: (.60, 23), 2018: (.72, 21.5), 2019: (.80, 15.5), 2020: (.84, 21.5), 2021: (.88, 21.5), 2022: (.92, 19), 2023: (.96, 29), 2024: (1.04, 32), 2025: (1.12, 34)}
f, pb = 1.0, {}
for y in range(2025, 2015, -1):
    f *= 1 - nxt[y][0] / nxt[y][1]
    pb[y] = adj[y] / f / bk[y]
print("year-end P/B", {y: round(x, 2) for y, x in sorted(pb.items())}, f"avg {sum(pb.values()) / len(pb):.2f}; 2018-25 {sum(pb[y] for y in range(2018, 2026)) / 8:.2f}")
bb = {2015: (967, 13.96), 2016: (1153, 14.62), 2018: (588, 21.57), 2019: (1205, 21.82), 2020: (709, 20.07), 2021: (815, 21.19), 2022: (182, 22.08), 2023: (299, 17.27), 2025: (407, 30.46)}
n = sum(a for a, _ in bb.values())
print(f"buybacks 2015-25 {n / 1000:.2f}M shares at {sum(a * p for a, p in bb.values()) / n:.2f}, ${sum(a * p for a, p in bb.values()) / 1000:.0f}M")
print(f"Highpoint: {74.9 / 52.9:.2f}x net assets, {74.9 / (52.9 - 16.7):.2f}x without the deposit intangible; 1.59M shares = {1.59 / 20.49:.1%} more")
print(f"Adelaide Pointe: half of the $21M not guaranteed lost, less $5.1M set aside = {(10.5 - 5.1):.1f}M = ${(10.5 - 5.1) * .81 / SH:.2f}; all lost {(21 - 5.1) * .81 / SH:.2f}")

# ROA without one-time items (company level). Items before tax in $M, plus = added back. Mortgage gains above $10M a year count at 60% (the rest went to pay) [Guess].
tax = lambda y: 0.35 if y < 2018 else 0.21
years = {  # net income, average assets, items before tax, items after tax, mortgage gains
    2014: (18.021, 2239.7, -0.5, 0, 5.6), 2015: (20.017, 2320.1, -1.2, 0, 7.4), 2016: (22.766, 2475.2, 2.3 + .3 - .6, 0, 10.6),
    2017: (20.475, 2650.2, .3 + .7, 6.0, 11.8), 2018: (39.839, 3131.9, 3.5 - .2, 0, 10.6), 2019: (46.435, 3440.2, 6.4, 0, 20.0),
    2020: (56.152, 3933.7, 10.8 - 5.6 + 3.0 + 11.2, 0, 62.6), 2021: (62.895, 4465.6, -3.4 - 8.9 + 1.8, 0, 35.9), 2022: (63.351, 4825.7, -14.3 - .8, 0, 6.4),
    2023: (59.067, 5115.6, 3.0 + .3, 0, 7.4), 2024: (66.790, 5240.0, -4.5 - 2.7, 0, 6.6), 2025: (68.5, 5394.0, 2.2, -1.8, 6.8),
    2026: (53.5 * 4 / 3, 5750.0, (-6.2 - 1.6 + 1.85 + 4.1) * 4 / 3, 0, 7.0)}
clean = {}
for y, (ni, a, pre_i, post, mort) in years.items():
    c = ni + (pre_i - max(mort - 10, 0) * .6) * (1 - tax(y)) + post
    clean[y] = c / a
    print(y, f"reported {ni / a:.2%} clean {c / a:.2%} (net {c:.1f})")
print(f"average 2016-25 reported {sum(years[y][0] / years[y][1] for y in range(2016, 2026)) / 10:.2%}, clean {sum(clean[y] for y in range(2016, 2026)) / 10:.2%}")
c21 = clean[2021] * 4465.6 / 21.84
print(f"clean 2021 EPS ~{c21:.2f}; from there to normal: {(N - c21) / (sum(E[y] - D[y] for y in range(2021, 2026))):.3f} per kept dollar")
