"""Rebuild the normal-profit sum, cases, stress and kept-money tests in research.md. Run from the repo root:
python3 industries/banks/CCNE/data/cases_2026-12-25.py"""
import copy, pathlib, sys
import yaml
root = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "tools"))
import valuation as v
base = yaml.safe_load(open(root / "industries/banks/CCNE/valuation.yaml"))
B = base["financial"]["bvps"]
SH = 29.617
hidden = 15.1 * 0.79
print(f"book used: ({912.55} - 60.375 - {hidden:.1f}) / {SH} = {(912.55 - 60.375 - hidden) / SH:.2f}")

# Normal profit, $M a year, from Q3 2026
LOANS = 6620.6
nii = (76.3 - 2.7) * 4        # interest income without purchase income
fees = (11.5 - 1.1) * 4       # fees without the one-time transition fee
costs = 51.1 * 4


def eps(loss=0.0020, growth=0.04, extra=0.0, tax=0.195):
    pre = nii + fees - costs + extra
    prov = (loss + growth * 0.0104) * LOANS
    return pre, prov, ((pre - prov) * (1 - tax) - 4.3) / SH


pre, prov, e = eps()
print(f"interest {nii:.1f} fees {fees:.1f} costs {costs:.1f} -> before losses {pre:.1f}; losses {prov:.1f}; common {e * SH:.1f}; EPS {e:.2f}; ROE {e / B:.2%}")
print(f"purchase income 13.7 a year = ${13.7 * .805 / SH:.2f} a share; each 0.1% of loans lost = ${LOANS * .001 * .805 / SH:.2f}")
bear = eps(loss=0.0040, growth=0.03, extra=-8)[2]   # losses 0.40%, margin 0.1 point lower on ~$7.8B
bull = eps(loss=0.0015, growth=0.05, extra=14)[2]   # losses 0.15%, margin ~0.2 point higher (or purchase income that lasts)
print(f"bear {bear:.2f} bull {bull:.2f}")
print(f"stress: loss {LOANS * .03:.0f} vs {pre:.0f} -> {pre - LOANS * .03:.0f}; reserve 68.6")

cases = {
    "bear": dict(eps_normalized=round(bear, 2), sustainable_roe=bear / B, retention=0.70, growth_1_5=0.03, growth_6_10=0.03, exit_pb=0.80),
    "base": {},
    "base, order ended (30% margin)": dict(margin_of_safety=0.30),
    "bull": dict(eps_normalized=round(bull, 2), sustainable_roe=bull / B, retention=0.78, growth_1_5=0.07, growth_6_10=0.05, exit_pb=1.20),
    "last 12 months held ($3.59)": dict(eps_normalized=3.59, sustainable_roe=3.59 / B, retention=0.79, exit_pb=1.20),
}
for name, k in cases.items():
    d = copy.deepcopy(base)
    d["financial"].update(k)
    r, _ = v.value_financial(d)
    f = d["financial"]
    print(f"{name:32s} EPS {f['eps_normalized']:.2f} P/E at sale {f['exit_pb'] / f['sustainable_roe']:.1f} value {r['intrinsic_value']:.2f} "
          f"buy {r['buy_price']:.2f} (20% rule {r['price_for_target_return']:.2f}, margin {r['price_after_mos']:.2f}) return {r['expected_return_at_price']:.1%}")

h = base["history"]
E = {x["year"]: x["net_income"] for x in h}
D = {x["year"]: x["dividends"] for x in h}
bk = {x["year"]: x["equity_end"] for x in h}
kept = sum(E[y] - D[y] for y in range(2015, 2025))
k25 = kept + E[2025] - D[2025]
print(f"kept 2015-24 {kept:.2f}: 2025 EPS {(E[2025] - E[2015]) / kept:.3f}, 2025 without merger costs {(2.95 - E[2015]) / kept:.3f}")
print(f"kept 2015-25 {k25:.2f}: normal {(3.00 - E[2015]) / k25:.3f}, last 12 months without merger costs {(3.59 - E[2015]) / k25:.3f}")
k19 = sum(E[y] - D[y] for y in range(2019, 2026))
print(f"from 2019: kept {k19:.2f}: normal {(3.00 - E[2019]) / k19:.3f}")
roe = [E[y] / bk[y - 1] for y in range(2016, 2026)]
print("ROE start-of-year", [f"{x:.1%}" for x in roe], f"avg {sum(roe) / 10:.1%}")
g = lambda a, b, n: (b / a) ** (1 / n) - 1
print(f"EPS {g(1.54, 2.49, 10):.1%} (normal {g(1.54, 3.00, 11):.1%}); book {g(14.01, 28.86, 10.75):.1%}; tangible {g(11.96, 24.87, 10.75):.1%}; return with dividends {g(13.12, 28.81, 11):.1%}")
# ESSA: pro forma from the annual report
print(f"ESSA pro forma: 2024 {82.3 / (20.9 + 8.36):.2f} vs 2.39; 2025 {90.3 / 29.4:.2f}; share of 2024 profit {(82.3 - 50.3) / 82.3:.0%}")
print(f"ESSA price / net assets bought {202.6 / 159:.2f}x")
