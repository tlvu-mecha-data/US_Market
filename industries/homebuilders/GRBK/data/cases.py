"""GRBK weak / middle / good cases, sensitivities and the walk from the old price. Run: python3 data/cases.py"""
import copy, pathlib, sys
here = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(here.parents[4] / "tools"))
import valuation as v
base = v.load(here.parents[1] / "valuation.yaml"); CAP = 1970.6 + 50 + 307 - 30
def run(name, profit=210, growth=.03, exitx=9, keep=None, **k):
    """profit = after tax and minority owners, before debt interest; keep = share put back into land (default growth / return on capital)"""
    keep = growth / (profit / CAP) if keep is None else keep
    d = copy.deepcopy(base); a = d["assumptions"]
    a.update(normalized_owner_earnings=profit*(1-keep), growth_1_5=growth, growth_6_10=k.pop("g2", growth), payout_ratio=1.0, exit_ev_oe=exitx/(1-keep))
    for x, y in k.items():
        (a if x in a else d["balance_sheet"] if x in d["balance_sheet"] else d["market"])[x] = y
    r, _ = v.value_operating(d)
    print(f"{name:46s} value {r['intrinsic_value']:6.2f} less margin {r['price_after_mos']:6.2f} 20%/yr {r['price_for_target_return']:6.2f} buy {r['buy_price']:6.2f} return {r['expected_return_at_price']*100:5.1f}% keep {keep:.2f}")
def prof(homes, asp, gm, oth, sga, x, nci): return (homes*asp/1000*gm + oth - sga + x)*.785 - nci + 7
if __name__ == "__main__":
    b = prof(4000,450,.26,28,222,5,16); w = prof(3600,425,.22,20,205,3,9); g = prof(4600,460,.295,34,238,6,26)
    print("profit before debt interest middle/weak/good", round(b), round(w), round(g), "return on capital", *[f"{x/CAP:.3f}" for x in (b,w,g)])
    run("Middle (26% margin, 3%, 9x)")
    run("Weak (22% margin, 3,600 homes, 1%, 8x)", w, .01, 8, g2=.02, terminal_growth=.02)
    run("Good (29.5% margin, 4,600 homes, 4%, 10x)", g, .04, 10, g2=.035)
    run("Last 12 months for good", 272.6 + 7)
    run("Margin back to 22.4%", b - 1800*.036*.785)
    run("Middle, 1 point more margin", b + 18*.785)
    run("Middle, 10x exit", exitx=10); run("Middle, 8x exit", exitx=8)
    run("Middle, growth 5%", growth=.05); run("Middle, growth 0%", growth=0.0, terminal_growth=.0)
    run("Middle, land bank covers half the growth", keep=.165)
    run("Middle, no land bought for growth (3% free)", keep=0)
    run("Middle, count all cash", operating_cash_needed=0)
    for p in (45, 40, 35, 30): run(f"Middle at ${p}", price=p)
    print("--- walk"); st = dict(profit=250, keep=.10, exitx=10, non_operating_assets=87, long_term_debt=338, minority_interest=123, operating_cash_needed=50)
    run("Old study", **st)
    for ch in (dict(profit=210), dict(keep=.33), dict(exitx=9), dict(non_operating_assets=0, long_term_debt=307, minority_interest=50, operating_cash_needed=70)): st.update(ch); run("  " + str(ch)[:44], **st)
