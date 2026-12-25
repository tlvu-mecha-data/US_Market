"""UFPI bear / base / bull cases and sensitivities. Run from anywhere: python3 data/cases.py"""
import copy, pathlib, sys
here = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(here.parents[4] / "tools"))
import valuation as v
base = v.load(here.parents[1] / "valuation.yaml")
def run(name, **k):
    d = copy.deepcopy(base); a = d["assumptions"]
    for x, y in k.items():
        if x in a: a[x] = y
        elif x in d["balance_sheet"]: d["balance_sheet"][x] = y
        else: d["market"][x] = y
    r, _ = v.value_operating(d)
    print(f"{name:38s} value {r['intrinsic_value']:7.2f}  less margin {r['price_after_mos']:6.2f}  20%/yr {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']*100:5.1f}%  EV/OE {r['ev_oe']:.1f}")
def oe(op, da=171, capex=163): return op * (1 - 0.245) + da - capex
if __name__ == "__main__":
    print("OE at 350/297/240/450:", [round(oe(x)) for x in (350, 297, 240, 450)])
    run("Base (op 350, 3%, 11x)")
    run("Bear (op 240, 1%, 8x)", normalized_owner_earnings=oe(240), growth_1_5=.01, growth_6_10=.02, exit_ev_oe=8)
    run("Bull (op 450, 4%, 12x)", normalized_owner_earnings=oe(450), growth_1_5=.04, growth_6_10=.04, exit_ev_oe=12)
    run("Last 12 months for good (op 297)", normalized_owner_earnings=oe(297))
    run("Base, 10x exit", exit_ev_oe=10)
    run("Base, op 360 (+10)", normalized_owner_earnings=oe(360)-2)
    run("Old: 340, 4%, 12x, 90%, 35%, cash-100", normalized_owner_earnings=340, growth_1_5=.04, growth_6_10=.035, terminal_growth=.03, exit_ev_oe=12, payout_ratio=.9, margin_of_safety=.35, operating_cash_needed=100, diluted_shares_m=55, non_operating_assets=0)
    for p in (65, 60, 55, 50): run(f"Base at ${p}", price=p)
    # step from the old price to the new one
    st = dict(normalized_owner_earnings=340, growth_1_5=.04, growth_6_10=.035, terminal_growth=.03, exit_ev_oe=12, payout_ratio=.9, margin_of_safety=.35, operating_cash_needed=100, diluted_shares_m=55, non_operating_assets=0)
    for ch in (dict(normalized_owner_earnings=270), dict(growth_1_5=.03, growth_6_10=.03, terminal_growth=.02), dict(exit_ev_oe=11), dict(payout_ratio=.75), dict(operating_cash_needed=155), dict(non_operating_assets=51), dict(diluted_shares_m=54.7), dict(margin_of_safety=.30)):
        st.update(ch); run("  step " + ", ".join(f"{a}={b}" for a, b in ch.items())[:30], **st)
