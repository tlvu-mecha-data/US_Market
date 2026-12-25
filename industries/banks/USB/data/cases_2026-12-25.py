"""Rebuild the case table and the normal-profit sum in research.md. Run from the repo root:
python3 industries/banks/USB/data/cases_2026-12-25.py"""
import copy, pathlib, sys
import yaml
root = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "tools"))
import valuation as v
base = yaml.safe_load(open(root / "industries/banks/USB/valuation.yaml"))
B = base["financial"]["bvps"]
print(f"book 38.27 less hidden bond loss {13543 * (1 - .253) / 1558:.2f}")


def profit(nii=4490 * 4, fees=(3480 + 65) * 4 - 150, costs=4493 * 4, nco=.0060):
    """Normal profit, $M a year, from Q3 2026 (tax-equivalent)."""
    pre = nii + fees - costs
    losses = nco * 415247 + .035 * 415247 * .0197      # write-offs plus reserves for 3.5% loan growth
    common = (pre - losses) * (1 - .215) - 26 - 444 - 40  # tax, minorities, preferred, staff share awards
    return pre, losses, common, round(common / 1559, 2)


e0 = profit()
bear = profit(nii=17960 - 635, fees=14030 - 200, nco=.0090)
margin3 = profit(nii=17960 + 950, nco=.0055)
for n, p in (("base", e0), ("bear", bear), ("margin 3%", margin3)):
    print(n, [round(x, 2) for x in p])
print("stress: 10% of loans, 30% lost:", round(415247 * .03), "vs", round(e0[0]))


def case(e, keep, g, pe):
    return dict(eps_normalized=e, sustainable_roe=e / B, retention=keep, growth_1_5=g, exit_pb=pe * e / B)


cases = {"bear": case(bear[3], .20, .03, 9.0), "base": {},
         "margin 3% reached": case(margin3[3], .30, .05, 10.5), "bull": case(margin3[3], .35, .065, 11.5)}
for name, k in cases.items():
    d = copy.deepcopy(base)
    d["financial"].update(k)
    r, _ = v.value_financial(d)
    print(f"{name:18s} value {r['intrinsic_value']:.2f} buy {r['buy_price']:.2f} (20% rule {r['price_for_target_return']:.2f}, "
          f"margin {r['price_after_mos']:.2f}) return {r['expected_return_at_price']:.1%} exit P/B {d['financial']['exit_pb']:.2f}")
