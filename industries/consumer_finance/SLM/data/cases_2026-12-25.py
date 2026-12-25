"""Steps and cases in research.md section 7. Run from the repo root: python3 industries/consumer_finance/SLM/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

PRICE = 15.52


def run(name, book, roe, keep, exit_pb, mos):
    d = {"ticker": "SLM", "type": "financial", "risk": "high", "market": {"price": PRICE}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)}
    r = v.value_financial(d)[0]
    print(f"{name:34s} EPS {book*roe:5.2f} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")


def eps(nii, other, sold_bn, premium, costs, losses, tax=0.24, pref=14, shares=183):
    """Normal profit per share from its parts, USD millions."""
    pre = nii + other + sold_bn * 1000 * premium - costs - losses
    return (pre * (1 - tax) - pref) / shares


print("normal EPS, base     ", round(eps(1380, 180, 4.0, 0.04, 780, 400), 2))
print("normal EPS, no gains ", round(eps(1380, 180, 0, 0, 780, 400), 2))
print("normal EPS, bear     ", round(eps(1330, 180, 3.5, 0.02, 800, 480), 2))
print("normal EPS, bull     ", round(eps(1420, 190, 5.0, 0.055, 780, 375), 2))
run("old inputs", 10.65, 0.20, 0.40, 1.4, 0.40)
run("keep 30%", 10.65, 0.20, 0.30, 1.4, 0.40)
run("exit 1.3x = base", 10.65, 0.20, 0.30, 1.3, 0.40)
run("exit 1.2x", 10.65, 0.20, 0.30, 1.2, 0.40)
run("no sale gains, ROE 14%", 10.65, 0.14, 0.30, 1.0, 0.40)
# Bear: the 10-K's severe-case reserve, $298M more before tax
run("bear", 10.65 - 298 * (1 - 0.24) / 182.8, 0.12, 0.30, 0.8, 0.40)
run("bull", 10.65, 0.28, 0.30, 1.9, 0.40)
