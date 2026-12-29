"""Steps and cases in research.md. Run from the repo root: python3 industries/consumer_finance/OMF/data/cases_2026-12-29.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

PRICE, SHARES = 54.33, 115.0
TBV = 1639 / 114.5       # equity 3,391 less goodwill 1,474 and intangibles 278, Sep 30, 2026
LOANS = 26000            # average loans expected over the next year, USD millions
SUIT = 250 / SHARES * 0.755   # [Guess] refunds and penalties set aside for the 13-state case, after tax


def normal(pre=4.0, addon=60, funding=60, oneoff=25, loans=LOANS, tax=0.245):
    """Normal profit: pre-tax adjusted profit per $100 of loans, less known costs that are not in it yet."""
    p = loans * pre / 100 - addon - funding - oneoff
    return round(p), round(p * (1 - tax) / SHARES, 2)


def run(name, eps, g1=0.035, g2=0.03, r=0.12, gt=0.025, suit=SUIT, mos=0.35, exit_pe=7.5):
    f = dict(bvps=TBV, sustainable_roe=eps / TBV, retention=0.09, exit_pb=exit_pe * eps / TBV, margin_of_safety=mos,
             terminal_growth=gt, discount_rate=r, holding_years=5, eps_normalized=eps, growth_1_5=g1, growth_6_10=g2)
    d = {"ticker": "OMF", "type": "financial", "risk": "high", "market": {"price": PRICE}, "history": [], "financial": f}
    x = v.value_financial(d)[0]
    iv = x["intrinsic_value"] - suit
    print(f"{name:52s} EPS {eps:5.2f}  value {iv:6.2f}  buy {iv*(1-mos):6.2f}  {iv/eps:4.1f}x  return at price {x['expected_return_at_price']:.1%}")
    return iv


if __name__ == "__main__":
    print("tangible book", round(TBV, 2), " suit a share", round(SUIT, 2), " full refund 700:", round(700 * .755 / SHARES, 2))
    print("adjusted pre-tax per $100: 2023-9M26", 4.26, 3.48, 4.41, 3.93, "avg", round((4.26 + 3.48 + 4.41 + 3.93) / 4, 2))
    print("dearer debt: 750@3.5, 600@3.875, 842@4.0 to 6.8%:", round(750 * .033 + 600 * .02925 + 842 * .028))
    # one recession in ten: nine years at 7.3% and one at 12% of loans
    print("cycle loss rate", round(.9 * 7.3 + .1 * 12, 2))
    pre, eps = normal(); print("BASE normal pre-tax, EPS", pre, eps, "return on tangible book", round(eps / TBV, 3))
    base = run("BASE", eps)
    for m in (.30, .35, .40):
        print("   margin", m, "buy", round(base * (1 - m), 2))
    run("BASE at a 10% rate", eps, r=.10); run("BASE at an 11% rate", eps, r=.11); run("BASE at a 13% rate", eps, r=.13)
    g = normal(4.7, addon=30, funding=40)[1]
    run("GOOD: losses near 7%, cards earn, suit costs little", g, .05, .035, suit=0.3, exit_pe=8.5)
    run("WEAK: losses stay ~8.3%, suit lost", normal(3.4, addon=150)[1], .02, .02, suit=700 * .755 / SHARES, exit_pe=6)
    run("36% all-in cap, suit as base", normal(4.0, addon=125 + 30)[1], .02, .025)
    run("OLD inputs (6.00, 5%/4%/3%, 10%)", 6.0, .05, .04, r=.10, gt=.03, suit=0)
    fair = base - .15 * (base - 50.34)
    print("FAIR VALUE: base less a 15% chance [Guess] of a 36% all-in cap", round(fair, 1), "-> 59.00 used; buy at 30/35/40%:", *[round(59 * (1 - m), 2) for m in (.30, .35, .40)])
    # recession: two years of 13% losses on 25bn, revenue less costs before losses 12.9 per 100, reserve +2 points once
    before = 3.93 + 7.94 + 1.1
    print("profit before losses per $100", round(before, 2), "= break-even loss rate with a flat reserve")
    y1 = (before - 13 - 2.5) * 250; y2 = (before - 13 + .5) * 240
    print("two bad years pre-tax", round(y1), round(y2), "after tax", round((y1 + y2) * .755), "of tangible equity 1639")
    print("cross-check 7.3x (year-end average 2018-25) x", eps, "=", round(7.3 * eps, 1), " 9x:", round(9 * eps, 1))
    print("P/E on last 12 months", round(PRICE / 6.57, 1), "on normal", round(PRICE / eps, 1))
    ni = [183, 447, 855, 730, 1314, 872, 641, 509, 783]
    eq = [3066, 3278, 3799, 4330, 3441, 3093, 3015, 3186, 3191]
    print("ROE start equity 2017-25", [f"{a/b:.1%}" for a, b in zip(ni, eq)], f"avg {sum(a/b for a,b in zip(ni,eq))/9:.1%}")
    div = [0, 0, 408, 806, 1274, 480, 487, 498, 499]; bb = [0, 0, 0, 45, 368, 301, 62, 31, 136]
    print("2017-25 profit", sum(ni), "dividends", sum(div), "buybacks", sum(bb), "kept", sum(ni) - sum(div) - sum(bb))
