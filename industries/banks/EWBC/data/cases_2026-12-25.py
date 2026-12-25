"""Normal profit, steps and cases in research.md section 7. Run from the repo root: python3 industries/banks/EWBC/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

LOANS, SHARES, PRICE = 59711, 137.4, 114.85
REPORTED = 65.97
HTM_LOSS = 519 * (1 - 0.29) / 137.02          # bond loss held outside book, after tax, per share
BOOK = round(REPORTED - HTM_LOSS, 2)
TAX = 0.23

def eps(nii=2800, fees=415, costs=1150, loss=0.0030, growth=0.05):
    pre = nii + fees - costs
    credit = LOANS * loss + LOANS * growth * 0.0145
    ni = (pre - credit) * (1 - TAX)
    return pre, credit, ni, ni / SHARES

bear_kw = dict(nii=2600, fees=390, costs=1170, loss=.0070, growth=.03)
bull_kw = dict(nii=2900, fees=440, costs=1150, loss=.0015, growth=.07)
for name, kw in [("base", {}), ("losses 0.12% (2015-25 average)", dict(loss=.0012)), ("losses 0.66% (2007-25 average)", dict(loss=.0066)),
                 ("bear", bear_kw), ("bull", bull_kw)]:
    pre, cr, ni, e = eps(**kw)
    print(f"{name:34s} before losses {pre:6.0f} credit {cr:5.0f} net {ni:6.0f} EPS {e:5.2f} on book {e/BOOK:.1%}")
print("book used", BOOK, "stress loss", round(LOANS * .03), "vs", eps()[0])

def run(name, normal, book, keep, exit_pb, mos, growth):
    f = dict(bvps=book, sustainable_roe=round(normal / book, 4), eps_normalized=normal, growth_1_5=growth, retention=keep, exit_pb=exit_pb,
             margin_of_safety=mos, terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)
    r = v.value_financial({"ticker": "EWBC", "type": "financial", "risk": "medium", "market": {"price": PRICE}, "history": [], "financial": f})[0]
    print(f"{name:32s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")

n = round(eps()[3], 2)
run("old inputs", 10.2, REPORTED, .60, 1.8, .30, .07)
run("normal profit", n, REPORTED, .60, 1.8, .30, .07)
run("book less outside bond loss", n, BOOK, .60, 1.8, .30, .07)
run("growth 6%", n, BOOK, .60, 1.8, .30, .06)
run("sold at 1.6x = base", n, BOOK, .60, 1.6, .30, .06)
run("bear", round(eps(**bear_kw)[3], 2), BOOK, .60, 1.15, .30, .03)
run("bull", round(eps(**bull_kw)[3], 2), BOOK, .60, 1.9, .30, .08)
for pb in (1.3, 1.4, 1.5, 1.7, 1.8):
    run(f"base, sold at {pb}x", n, BOOK, .60, pb, .30, .06)
