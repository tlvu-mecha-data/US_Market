"""Normal profit, steps and cases in research.md section 7. Run from the repo root: python3 industries/banks/AX/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

LOANS, SHARES, TAX = 26358, 57.6, 0.265
BOOK = 57.92 - (49 - 21) * (1 - TAX) / 56.78      # less the part of the FINRA award that is not yet booked

def eps(nii, fees, costs, credit):
    pre = nii + fees - costs
    ni = (pre - credit * LOANS) * (1 - TAX)
    return pre, ni, ni / SHARES

# Today's pace x4: net interest income 331.3 less 6.1 extra income on the FDIC loans less 4.0 extra early-payment fees
nii = (331.3 - 6.1 - 4.0) * 4
for name, credit in [("losses 0.20%", 0.0020), ("0.45% = base", 0.0045), ("0.70%", 0.0070), ("1.00%", 0.0100)]:
    pre, ni, e = eps(nii, 250, 800, credit)
    print(f"{name:14s} profit before losses {pre:5.0f}  net {ni:5.0f}  EPS {e:5.2f}  on book {e/BOOK:.2%}")

def run(name, book, roe, keep, exit_pb, mos, **extra):
    d = {"ticker": "AX", "type": "financial", "risk": "high", "market": {"price": 80.82}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20, **extra)}
    r = v.value_financial(d)[0]
    print(f"{name:30s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")

print(f"book used {BOOK:.2f}")
run("old inputs", 57.92, 0.15, 0.90, 1.4, 0.30)
run("book 57.56, ROE 13.65%", 57.56, 0.1365, 0.90, 1.4, 0.30)
run("keep 95%", 57.56, 0.1365, 0.95, 1.4, 0.30)
run("exit 1.3x", 57.56, 0.1365, 0.95, 1.3, 0.30)
run("margin 40% = base", 57.56, 0.1365, 0.95, 1.3, 0.40)
# Bear: 3% of loans lost (gate 3) less the 304.4 reserve, then weak years
loss = (LOANS * 0.03 - 304.4) * (1 - TAX) / 56.78
print(f"bear book {57.56 - loss:.2f} (loss {loss:.2f} a share)")
run("bear", 57.56 - loss, 0.09, 0.95, 0.8, 0.40)
run("bull", 57.56, 0.165, 0.95, 1.5, 0.40)
# What if: other sale prices, and profit growing 10% a year for five years before slowing down
for pb in (1.1, 1.4, 1.5):
    run(f"base, sold at {pb}x", 57.56, 0.1365, 0.95, pb, 0.40)
run("base, 10% growth for 5 years", 57.56, 0.1365, 0.95, 1.3, 0.40, eps_normalized=7.86, growth_1_5=0.10)
