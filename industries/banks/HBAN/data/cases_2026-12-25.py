"""Rebuild the case table and the normal-profit sum in research.md. Run from the repo root:
python3 industries/banks/HBAN/data/cases_2026-12-25.py"""
import copy, pathlib, sys
import yaml
root = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "tools"))
import valuation as v
base = yaml.safe_load(open(root / "industries/banks/HBAN/valuation.yaml"))
B = base["financial"]["bvps"]

# Normal profit, $M a year, from Q3 2026
nii = (2069 - 11) * 4            # without purchase discounts
fees = 722 * 4
costs = (1772 - 117 - 49) * 4    # without merger costs and intangible write-offs
savings = 75                     # half of the ~$150M still promised
loans = 191449
losses = 0.003 * loans + 0.05 * loans * 0.015
pre = nii + fees - costs + savings
eps = ((pre - losses) * (1 - 0.195) - 164 - 20) / 2047
print(f"before loan losses {pre:,.0f}; losses {losses:,.0f}; normal EPS {eps:.2f}")

cases = {
    "bear": dict(eps_normalized=1.20, sustainable_roe=1.20 / B, retention=0.48, growth_1_5=0.03, exit_pb=0.85),
    "base": {},
    "guidance met": dict(eps_normalized=1.79, sustainable_roe=1.79 / B, exit_pb=10.5 * 1.79 / B),
    "bull": dict(eps_normalized=1.79, sustainable_roe=1.79 / B, retention=0.65, growth_1_5=0.08, exit_pb=1.4),
}
for name, k in cases.items():
    d = copy.deepcopy(base)
    d["financial"].update(k)
    r, _ = v.value_financial(d)
    print(f"{name:14s} value {r['intrinsic_value']:.2f} buy {r['buy_price']:.2f} (20% rule {r['price_for_target_return']:.2f}, "
          f"margin {r['price_after_mos']:.2f}) return {r['expected_return_at_price']:.1%}")
