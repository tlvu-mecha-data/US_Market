"""Rebuild the ROA averages, normal profit, cases, stress and kept-money tests in research.md. Run from the repo root:
python3 industries/banks/FFBC/data/cases_2026-12-29.py"""
import copy, csv, pathlib, sys
import yaml
root = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "tools"))
import valuation as v
base = yaml.safe_load(open(root / "industries/banks/FFBC/valuation.yaml"))
B, SH, PRICE = base["financial"]["bvps"], 105.2, base["market"]["price"]
LOANS, ASSETS, EARN = 13905.1, 22371.0, 19300.0      # loans; average assets Q3 2026; average earning assets (Q3 interest income / 4.05%)
TBV = 15.65

# ROA, bank level (FDIC)
rows = list(csv.DictReader(open(pathlib.Path(__file__).with_name("roa_fdic_2005-2025.csv"))))
names = sorted({r["bank"] for r in rows})
roa = {n: {int(r["year"]): float(r["roa_pct"]) for r in rows if r["bank"] == n and r["roa_pct"]} for n in names}
for n in sorted(names, key=lambda n: -sum(roa[n].get(y, 0) for y in range(2016, 2026))):
    a = [roa[n][y] for y in range(2016, 2026) if y in roa[n]]
    c = [roa[n][y] for y in range(2008, 2013) if y in roa[n]]
    print(f"{n:42s} 2016-25 avg {sum(a) / len(a):.2f} low {min(a):.2f} | 2008-12 avg {sum(c) / len(c):.2f} low {min(c):.2f}")
# Company level without one-time items and without purchase income (2020-25 purchase income after 20% tax)
adj = {2016: 1.01, 2017: 1.14, 2018: 1.46, 2019: 1.34, 2020: 1.05 - 20.0 * .8 / 155.29, 2021: 1.36 - 12.3 * .8 / 160.72,
       2022: 1.36 - 8.8 * .8 / 163.83, 2023: 1.55 - 4.2 * .8 / 169.97, 2024: 1.40 - 3.5 * .8 / 177.92, 2025: 1.49 - 4 * .8 / 189.07}
print("company ROA, clean", {y: round(x, 2) for y, x in adj.items()}, f"avg {sum(adj.values()) / 10:.2f}, since 2018 {sum(adj[y] for y in range(2018, 2026)) / 8:.2f}")

# Normal profit, $M a year, from Q3 2026
nii_q = 196.3 * 365 / 92
accretion, haircut = 18.0, EARN * .0007


def eps(loss=.0028, growth=.04, fees=302.0, costs=618.0, cut=haircut, tax=.195):
    pre = nii_q - accretion - cut + fees - costs
    prov = (loss + growth * .0138) * LOANS
    return pre, prov, (pre - prov) * (1 - tax)


pre, prov, n = eps()
e = n / SH
print(f"interest {nii_q:.1f} - purchase income {accretion} - margin {haircut:.1f} = {nii_q - accretion - haircut:.1f} (margin {(nii_q - accretion - haircut) / EARN:.2%}); "
      f"before losses {pre:.1f}; losses {prov:.1f}; tax {(pre - prov) * .195:.1f}; net {n:.1f}; EPS {e:.2f}; ROA {n / ASSETS:.2%}; ROE {e / B:.2%}; on tangible {e / TBV:.1%}")
print(f"check of methodology/06_banks.md: normal profit / total assets {e * SH / 22314:.2%}, limit 1.1 x ten-year average 1.28% = {1.1 * .01279:.2%}")
print(f"each 0.1% of loans lost ${LOANS * .001 * .805 / SH:.2f}; 0.1 point of margin ${EARN * .001 * .805 / SH:.2f}; rates -1 point year 1 ${.0352 * nii_q * .805 / SH:.2f}, year 2 ${.0448 * nii_q * .805 / SH:.2f}")
bear = eps(loss=.0050, growth=.03, fees=290, cut=EARN * .0025)[2] / SH
bull = eps(loss=.0020, cut=0, fees=310)[2] / SH + .08          # margin holds, currency and leasing grow, Finward adds a little
stress = LOANS * .03
print(f"bear {bear:.2f} (ROA {bear * SH / ASSETS:.2%}) bull {bull:.2f}; stress: loss {stress:.0f} vs {pre:.0f} -> {pre - stress:.0f}; reserve 209.8")
one = 28.0 * .6 + 78.3 * .15 + 37.0 * .25
print(f"named problems: 78.3 + 28.0 + 37.0 = {78.3 + 28 + 37:.1f}; guess at loss {one:.0f} before tax = ${one * .805 / SH:.2f}; all lost ${(78.3 + 28 + 37) * .805 / SH:.2f}")

cases = {
    "bear": dict(eps_normalized=round(bear, 2), sustainable_roe=bear / B, retention=1 - 1.04 / bear, growth_1_5=.03, growth_6_10=.03, exit_pb=.80),
    "base": {},
    "Q3 2026 without one-offs held ($3.36)": dict(eps_normalized=3.36, sustainable_roe=3.36 / B, retention=1 - 1.04 / 3.36, exit_pb=1.15),
    "bull": dict(eps_normalized=round(bull, 2), sustainable_roe=bull / B, retention=1 - 1.04 / bull, growth_1_5=.065, growth_6_10=.045, exit_pb=1.25),
}
for name, k in cases.items():
    d = copy.deepcopy(base)
    d["financial"].update(k)
    r, _ = v.value_financial(d)
    f = d["financial"]
    print(f"{name:38s} EPS {f['eps_normalized']:.2f} P/E at sale {f['exit_pb'] / f['sustainable_roe']:.1f} value {r['intrinsic_value']:.2f} "
          f"buy {r['buy_price']:.2f} (20% rule {r['price_for_target_return']:.2f}, margin {r['price_after_mos']:.2f}) return {r['expected_return_at_price']:.1%}")

h = base["history"]
E = {x["year"]: x["net_income"] for x in h}
D = {x["year"]: x["dividends"] for x in h}
bk = {x["year"]: x["equity_end"] for x in h}
clean = {2015: 1.27, 2018: 2.28, 2025: 2.92}
for a in (2015, 2018):
    kept = sum(E[y] - D[y] for y in range(a, 2025))
    k25 = kept + E[2025] - D[2025]
    print(f"kept {a}-24 {kept:.2f}: reported {(E[2025] - E[a]) / kept:.3f}, clean {(clean[2025] - clean[a]) / kept:.3f}; kept {a}-25 {k25:.2f}: normal 2.95 {(2.95 - clean[a]) / k25:.3f}")
roe = [E[y] / bk[y - 1] for y in range(2016, 2026)]
print("ROE start-of-year", [f"{x:.1%}" for x in roe], f"avg {sum(roe) / 10:.1%}")
g = lambda a, b, n: (b / a) ** (1 / n) - 1
print(f"EPS 2015-25 {g(1.21, 2.66, 10):.1%}, clean {g(1.27, 2.92, 10):.1%}; clean 2018-25 {g(2.28, 2.92, 7):.1%}; book {g(13.13, 27.39, 10.75):.1%}; "
      f"tangible {g(9.69, TBV, 10.75):.1%}; tangible since 2017 {g(11.62, TBV, 8.75):.1%}; return with dividends since end 2015 {g(12.007, PRICE, 11):.1%}, since end 2017 {g(18.525, PRICE, 9):.1%}")
# Year-end price to book: Webull prices are adjusted for dividends, so add them back
ap = {2015: 12.007, 2016: 19.492, 2017: 18.525, 2018: 17.123, 2019: 19.060, 2020: 13.906, 2021: 20.102, 2022: 20.783, 2023: 21.273, 2024: 25.017, 2025: 24.196}
nxt = {2015: (.64, 20), 2016: (.68, 26.5), 2017: (.78, 29), 2018: (.90, 25), 2019: (.92, 15), 2020: (.92, 23.5), 2021: (.92, 23), 2022: (.92, 21), 2023: (.94, 24.5), 2024: (.98, 25), 2025: (1.02, 30)}
f, pb, px = 1.0, {}, {}
for y in range(2025, 2014, -1):
    f *= 1 - nxt[y][0] / nxt[y][1]
    px[y] = ap[y] / f
    pb[y] = px[y] / bk[y]
px.update({2015: 18.07, 2016: 28.45, 2017: 26.35, 2018: 23.72, 2019: 25.44, 2024: 26.88, 2025: 25.02})   # printed in reports and share filings
pb = {y: px[y] / bk[y] for y in px}
print("year-end price", {y: round(x, 2) for y, x in sorted(px.items())})
print("year-end P/B", {y: round(x, 2) for y, x in sorted(pb.items())}, f"avg 2018-25 {sum(pb[y] for y in range(2018, 2026)) / 8:.2f}")
print("year-end P/E", {y: round(px[y] / E[y], 1) for y in sorted(px)}, f"avg 2018-25 {sum(px[y] / E[y] for y in range(2018, 2026)) / 8:.1f}")
# Shares and purchases
print(f"shares 61.6M (2015) -> 105.2M: {105.2 / 61.6 - 1:.0%}; with Finward {(105.2 + 5.87) / 61.6 - 1:.0%}")
print(f"profit {adj[2025] * 189.07:.0f} vs 2015 clean 78.3: {281.1 / 78.3:.1f} times; per share {2.92 / 1.27:.1f} times")
fin = 5.87 * PRICE
print(f"Finward at {PRICE}: ${fin:.0f}M, {fin / 13.1:.1f} times expected 2027 profit; without savings EPS {(n + 13.1) / (SH + 5.87):.2f}; break-even needs ${e * 5.87:.1f}M; +5% needs ${(e * 1.05) * (SH + 5.87) - n:.0f}M")
print(f"goodwill and intangibles {1235 / 2881.5:.0%} of equity; uninsured bond loss per share {387.1 / SH:.2f}")
