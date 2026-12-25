"""Normal profit, steps and cases in research.md section 7. Run from the repo root: python3 industries/banks/IBOC/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

LOANS, SHARES, BOOK, PRICE = 9784.0, 62.2, 53.70, 58.72
TAX = 0.209            # nine months of 2026
RESERVE = 0.0174       # loss reserve, share of loans, Sep 2026
BAD, LATE = 337.1, 96.2  # loans that stopped paying; housing-bond loans 60-89 days late

def eps(nii=689.0, other=176.0, costs=330.0, loss=0.0030, growth=0.05):
    pre = nii + other - costs
    credit = LOANS * loss + LOANS * growth * RESERVE
    ni = (pre - credit) * (1 - TAX)
    return pre, credit, ni, ni / SHARES

def hit(share_lost, pool=BAD, own_reserve=29.0):
    """After-tax loss a share on today's problem loans, beyond what the reserve already sets aside for them (a guess)."""
    return max(0.0, pool * share_lost - own_reserve) * (1 - TAX) / SHARES

cases = [("base", {}), ("no rate cut", dict(nii=698)), ("rates 1 point lower", dict(nii=698 * (1 - .0271))), ("rates 2 points lower", dict(nii=698 * (1 - .0488))),
         ("losses 0.18% (2017-25 average)", dict(loss=.0018)), ("losses 0.44% (2024)", dict(loss=.0044)),
         ("bear: rates -2, losses 0.45%, growth 3%", dict(nii=664, loss=.0045, growth=.03)),
         ("bull: no rate cut, losses 0.15%, merchant +5", dict(nii=705, loss=.0015, other=181))]
for name, kw in cases:
    pre, cr, ni, e = eps(**kw)
    print(f"{name:46s} before losses {pre:6.1f} credit {cr:5.1f} net {ni:6.1f} EPS {e:5.2f} on book {e/BOOK:.1%}")
for s, pool in ((.25, BAD), (.40, BAD + LATE), (1.0, BAD)):
    print(f"extra loss if {s:.0%} of ${pool:.0f}M is lost: ${hit(s, pool):.2f} a share, ${hit(s, pool)*SHARES:.0f}M after tax")

def run(name, book, roe, keep, exit_pb, mos, growth=0.06, normal=None):
    f = dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
             terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)
    if normal:
        f.update(eps_normalized=normal, growth_1_5=growth)
    r = v.value_financial({"ticker": "IBOC", "type": "financial", "risk": "medium", "market": {"price": PRICE}, "history": [], "financial": f})[0]
    end = book * (1 + roe * keep) ** 5
    pe = f"  sold at {end*exit_pb/(normal*(1+growth)**5):.1f}x profit" if normal else ""
    print(f"{name:32s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  "
          f"20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}{pe}")

n = round(eps()[3], 2)
b0 = round(BOOK - hit(.25), 2)
print("normal EPS", n, "book after extra loss", b0)
run("old inputs", 53.70, .125, .75, 1.15, .25)
run("likely loss taken off book", b0, .125, .75, 1.15, .25)
run("normal ROE", b0, .115, .78, 1.15, .25, .06, n)
run("sold at 1.1x", b0, .115, .78, 1.1, .25, .06, n)
run("margin 30% = base", b0, .115, .78, 1.1, .30, .06, n)
b = eps(nii=664, loss=.0045, growth=.03)[3]
bb = BOOK - hit(.40, BAD + LATE)
run("bear", bb, .100, .75, 0.85, .30, .03, b)
u = eps(nii=705, loss=.0015, other=181)[3]
run("bull", BOOK, .125, .78, 1.3, .30, .07, u)
for pb in (0.9, 1.0, 1.2, 1.3):
    run(f"base, sold at {pb}x", b0, .115, .78, pb, .30, .06, n)
pre = eps()[0]
print(f"stress: 10% of loans, 30% lost = {LOANS*.03:.0f} against {pre:.0f} of profit before losses and 170 of reserve")
