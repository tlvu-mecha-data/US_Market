"""Steps and cases in research.md section 7. Run from the repo root: python3 industries/banks/OZK/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

def run(name, book, roe, keep, exit_pb, mos):
    d = {"ticker": "OZK", "type": "financial", "risk": "high", "market": {"price": 44.21}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)}
    r = v.value_financial(d)[0]
    print(f"{name:28s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")

run("old inputs", 53.50, 0.115, 0.70, 1.0, 0.30)
run("book 53.59, ROE 10.45%", 53.59, 0.1045, 0.70, 1.0, 0.30)
run("keep 65%", 53.59, 0.1045, 0.65, 1.0, 0.30)
run("exit 0.9x", 53.59, 0.1045, 0.65, 0.9, 0.30)
run("margin 40% = base", 53.59, 0.1045, 0.65, 0.9, 0.40)
# Bear: $600M more of property losses before tax (1/8 of office and life science loans) = $4.29 a share after tax
run("bear", 53.59 - 600 * (1 - 0.225) / 108.4, 0.075, 0.60, 0.7, 0.40)
run("bull", 53.59, 0.13, 0.70, 1.1, 0.40)
