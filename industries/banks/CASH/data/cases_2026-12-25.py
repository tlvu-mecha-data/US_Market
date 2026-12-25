"""Normal profit, steps and cases in research.md section 7. Run from the repo root: python3 industries/banks/CASH/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

SHARES, EQUITY, BOOK0 = 20.75, 820.4, 39.53
TAX = 0.22                       # solar tax credits (~$20M a year) not counted as lasting; FY2027 guide is 18-22%
SOLAR_LOSS = 50.0                # extra loss before tax on the stopped construction loans, beyond the reserve [Guess]
BOOK = BOOK0 - SOLAR_LOSS * (1 - TAX) / SHARES

# FY2026 as reported, then rates 1 point lower: interest -31.7, partner payments -26 (cost falls), custody fees -6
nii, fees, costs = 474.9 - 31.7, 347.2 - 6.0, 529.5 - 26.0

def eps(credit, tax=TAX):
    pre = nii + fees - costs
    ni = (pre - credit) * (1 - tax)
    return pre, ni, ni / SHARES

for name, credit in [("losses $67M (FY24-26 avg)", 67.5), ("$80M = base", 80), ("$95M", 95), ("$110M", 110)]:
    pre, ni, e = eps(credit)
    print(f"{name:28s} profit before losses {pre:5.1f}  net {ni:5.1f}  EPS {e:5.2f}  on book {e/BOOK:.1%}")
print(f"base with today's 14% tax: EPS {eps(80, 0.14)[2]:.2f}; book used {BOOK:.2f}")

def run(name, book, roe, keep, exit_pb, mos):
    d = {"ticker": "CASH", "type": "financial", "risk": "high", "market": {"price": 64.39}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)}
    r = v.value_financial(d)[0]
    print(f"{name:34s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")

run("old inputs", BOOK0, .18, .40, 1.6, .30)
run("book less solar loss", BOOK, .18, .40, 1.6, .30)
run("normal ROE 20%", BOOK, .20, .40, 1.6, .30)
run("keep 30%", BOOK, .20, .30, 1.6, .30)
run("sold at 1.5x", BOOK, .20, .30, 1.5, .30)
run("margin 40% = base", BOOK, .20, .30, 1.5, .40)
# Bear: a quarter of the $1.95B solar and similar loans stops and 35% of that is lost, less the $44.4M term loan reserve; then weak years
loss = (1950 * 0.25 * 0.35 - 44.4) * (1 - TAX) / SHARES
print(f"bear book {BOOK0 - loss:.2f} (loss {loss:.2f} a share)")
run("bear", BOOK0 - loss, .13, .50, 0.9, .40)
# Bull: projects are finished and repaid, no extra loss, profit near the company's FY2027 goal ($9.50-10.00)
run("bull", BOOK0, .235, .30, 1.7, .40)
for pb in (1.2, 1.3, 1.4, 1.6):
    run(f"base, sold at {pb}x", BOOK, .20, .30, pb, .40)
run("base, normal ROE 17% (losses $110M)", BOOK, .17, .30, 1.5, .40)
