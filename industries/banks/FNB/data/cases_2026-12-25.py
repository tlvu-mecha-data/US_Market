"""Rebuild the normal-profit sum, cases, stress and kept-money tests in research.md. Run from the repo root:
python3 industries/banks/FNB/data/cases_2026-12-25.py"""
import copy, pathlib, sys
import yaml
root = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "tools"))
import valuation as v
base = yaml.safe_load(open(root / "industries/banks/FNB/valuation.yaml"))
B = base["financial"]["bvps"]
print(f"book used: 19.42 - {383 * 0.79 / 350.84:.2f} = {19.42 - 383 * 0.79 / 350.84:.2f}")

# Normal profit, $M a year, from Q3 2026
LOANS, SHARES = 36537, 355
nii, fees, costs = 376.5 * 4, 92.6 * 4, 256.9 * 4


def eps(loss=0.0025, growth=0.04, extra=0.0):
    pre = nii + fees - costs + extra
    prov = loss * LOANS + growth * LOANS * 0.0125
    return pre, prov, (pre - prov) * (1 - 0.21) / SHARES


pre, prov, e = eps()
print(f"before loan losses {pre:,.0f}; provision {prov:,.0f}; normal EPS {e:.2f}; ROE {e / B:.1%}")
bear = eps(loss=0.0045, growth=0.03, extra=-45)[2]      # losses 0.45%, margin 0.1 point lower on ~$45B
bull = eps(loss=0.0019, growth=0.05, extra=70)[2]       # losses 0.19%, margin ~0.15 point higher
print(f"bear EPS {bear:.2f}, bull EPS {bull:.2f}")
print(f"stress: loss {LOANS * 0.03:,.0f} vs {pre:,.0f} a year before losses -> {pre - LOANS * 0.03:,.0f}; reserve {LOANS * 0.0125:,.0f}")
print(f"each 0.1% of loans lost = ${LOANS * 0.001 * 0.79 / SHARES:.2f} a share; tower: each $50M = ${50 * 0.79 / SHARES:.2f}")

cases = {
    "bear": dict(eps_normalized=round(bear, 2), sustainable_roe=bear / B, retention=0.62, growth_1_5=0.03, growth_6_10=0.03, exit_pb=0.70),
    "base": {},
    "base, orders ended (30% margin)": dict(margin_of_safety=0.30),
    "bull": dict(eps_normalized=round(bull, 2), sustainable_roe=bull / B, retention=0.71, growth_1_5=0.07, growth_6_10=0.05, exit_pb=1.10),
}
for name, k in cases.items():
    d = copy.deepcopy(base)
    d["financial"].update(k)
    r, _ = v.value_financial(d)
    print(f"{name:34s} EPS {d['financial']['eps_normalized']:.2f} P/E at sale {d['financial']['exit_pb'] / d['financial']['sustainable_roe']:.1f} value {r['intrinsic_value']:.2f} "
          f"buy {r['buy_price']:.2f} (20% rule {r['price_for_target_return']:.2f}, margin {r['price_after_mos']:.2f}) return {r['expected_return_at_price']:.1%}")

h = base["history"]
E = {x["year"]: x["net_income"] for x in h}
kept = sum(E[y] - 0.48 for y in range(2015, 2025))
print(f"kept 2015-24 {kept:.2f}; earned per $1: reported {(E[2025] - E[2015]) / kept:.3f}, without solar credits {(E[2025] - 0.09 - E[2015]) / kept:.3f}")
k2 = sum(E[y] - 0.48 for y in range(2018, 2025))
print(f"from 2018: kept {k2:.2f}, {(E[2025] - 0.09 - E[2018]) / k2:.3f}")
bk = {x["year"]: x["equity_end"] for x in h}
roe = [E[y] / bk[y - 1] for y in range(2016, 2026)]
print("ROE start-of-year", [f"{x:.1%}" for x in roe], f"avg {sum(roe) / 10:.1%}")
