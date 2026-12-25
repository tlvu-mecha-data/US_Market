"""Normal profit, steps and cases in research.md section 7. Run from the repo root: python3 industries/banks/SPFI/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

LOANS, SHARES, BOOK, PRICE = 3831.1, 19.6, 33.04, 37.16
TAX = 0.213

def eps(nii=206.0, fees=49.0, costs=155.0, loss=0.0025, growth=0.05):
    pre = nii + fees - costs
    credit = LOANS * loss + LOANS * growth * 0.0138
    ni = (pre - credit) * (1 - TAX)
    return pre, credit, ni, ni / SHARES

for name, kw in [("base", {}), ("losses 0.15% (2014-25 average)", dict(loss=.0015)), ("losses 0.44% (1997-2025 average)", dict(loss=.0044)),
                 ("bear: losses 0.60%, margin -0.25 pt, costs +3", dict(loss=.006, nii=193, costs=158, growth=.03)),
                 ("bull: losses 0.15%, fees +3, costs 153", dict(loss=.0015, fees=52, costs=153, nii=210))]:
    pre, cr, ni, e = eps(**kw)
    print(f"{name:48s} before losses {pre:6.1f} credit {cr:5.1f} net {ni:5.1f} EPS {e:5.2f} on book {e/BOOK:.1%}")

def run(name, roe, keep, exit_pb, mos, growth=0.05, normal=None):
    f = dict(bvps=BOOK, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
             terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)
    if normal:
        f.update(eps_normalized=normal, growth_1_5=growth)
    r = v.value_financial({"ticker": "SPFI", "type": "financial", "risk": "medium", "market": {"price": PRICE}, "history": [], "financial": f})[0]
    print(f"{name:34s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")

n = round(eps()[3], 2)
run("old inputs", .125, .80, 1.2, .25)
run("normal ROE", .1065, .80, 1.2, .25, .05, n)
run("sold at 1.1x", .1065, .80, 1.1, .25, .05, n)
run("margin 35% = base", .1065, .80, 1.1, .35, .05, n)
b = eps(loss=.006, nii=193, costs=158, growth=.03)[3]
run("bear", b / BOOK, .75, 0.85, .35, .03, b)
u = eps(loss=.0015, fees=52, costs=153, nii=210)[3]
run("bull", u / BOOK, .80, 1.3, .35, .07, u)
for pb in (0.9, 1.0, 1.2, 1.3):
    run(f"base, sold at {pb}x", .1065, .80, pb, .35, .05, n)
