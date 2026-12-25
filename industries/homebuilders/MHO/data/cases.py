"""MHO weak / middle / good cases, sensitivities and the walk from the old price. Run: python3 data/cases.py"""
import copy, pathlib, sys
here = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(here.parents[4] / "tools"))
import valuation as v
base = v.load(here.parents[1] / "valuation.yaml"); CAP = 3252.6 + 700 - 471
def run(name, profit=325, growth=.03, exitx=9, keep=None, **k):
    """profit = after tax, before debt interest; keep = share put back into land (default growth / return on capital)"""
    keep = growth / (profit / CAP) if keep is None else keep
    d = copy.deepcopy(base); a = d["assumptions"]
    a.update(normalized_owner_earnings=profit*(1-keep), growth_1_5=growth, growth_6_10=k.pop("g2", growth), payout_ratio=1.0, exit_ev_oe=exitx/(1-keep))
    for x, y in k.items():
        (a if x in a else d["balance_sheet"] if x in d["balance_sheet"] else d["market"])[x] = y
    r, _ = v.value_operating(d)
    print(f"{name:44s} value {r['intrinsic_value']:7.2f} less margin {r['price_after_mos']:7.2f} 20%/yr {r['price_for_target_return']:6.2f} buy {r['buy_price']:6.2f} return {r['expected_return_at_price']*100:5.1f}% keep {keep:.2f}")
def prof(hb, gm, sga, fs, extra=19): return (hb*gm - hb*sga + fs + extra) * .765
if __name__ == "__main__":
    b = prof(4050,.195,.11,62); w = prof(3500,.17,.12,45); g = prof(4600,.225,.108,75)
    print("after-tax profit middle/weak/good", round(b), round(w), round(g), "return on capital", *[f"{x/CAP:.3f}" for x in (b,w,g)])
    run("Middle (19.5% margin, 3%, 9x)")
    run("Weak (17% margin on $3.5B, 1%, 8x)", w, .01, 8, g2=.02, terminal_growth=.02)
    run("Good (22.5% margin on $4.6B, 4%, 10x)", g, .04, 10, g2=.035)
    run("Last 12 months for good", (345.3-11.2+30)*.765)
    run("Middle, 10x exit", exitx=10); run("Middle, 8x exit", exitx=8)
    run("Middle, growth 5%", growth=.05); run("Middle, growth 0%", growth=0.0, terminal_growth=.0)
    run("Middle, 1 point more margin", b + 40.5*.765); run("Middle, count all cash", operating_cash_needed=0)
    for p in (100, 90, 80): run(f"Middle at ${p}", price=p)
    print("--- walk"); st = dict(profit=345, keep=.10, exitx=10, non_operating_assets=87, long_term_debt=697)
    # the old study valued full profit with 90% paid out; the 20% price is the same either way
    run("Old study", **st)
    for ch in (dict(profit=325), dict(keep=.32), dict(exitx=9), dict(non_operating_assets=0, long_term_debt=700)): st.update(ch); run("  " + str(ch)[:42], **st)
