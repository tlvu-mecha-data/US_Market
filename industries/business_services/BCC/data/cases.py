"""BCC bear / base / bull cases, sensitivities and the steps from the old price. python3 data/cases.py"""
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
    print(f"{name:42s} value {r['intrinsic_value']:7.2f}  less margin {r['price_after_mos']:6.2f}  20%/yr {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']*100:5.1f}%  EV/OE {r['ev_oe']:.1f}")
def oe(op, da=165, capex=150): return op * (1 - 0.25) + da - capex
if __name__ == "__main__":
    print("OE at 260/184/180/350:", [round(oe(x)) for x in (260, 184, 180, 350)])
    run("Base (op 260, 3%, 10x)")
    run("Bear (op 180, 1%, 8x)", normalized_owner_earnings=oe(180), growth_1_5=.01, growth_6_10=.02, exit_ev_oe=8)
    run("Bull (op 350, 4%, 11x)", normalized_owner_earnings=oe(350), growth_1_5=.04, growth_6_10=.04, exit_ev_oe=11)
    run("Last 12 months for good (op 184)", normalized_owner_earnings=oe(184))
    run("Base, 9x exit", exit_ev_oe=9)
    run("Base, op 270 (+10)", normalized_owner_earnings=oe(270))
    run("Base, capex 170", normalized_owner_earnings=oe(260, capex=170))
    for p in (50, 45, 40, 35): run(f"Base at ${p}", price=p)
    st = dict(normalized_owner_earnings=270, growth_1_5=.02, growth_6_10=.02, terminal_growth=.02, exit_ev_oe=9, payout_ratio=.9, margin_of_safety=.4, operating_cash_needed=100, diluted_shares_m=35, short_term_debt=2, long_term_debt=493, lease_liabilities=57)
    run("Old study", **st)
    for ch in (dict(normalized_owner_earnings=210), dict(payout_ratio=.70), dict(growth_1_5=.03, growth_6_10=.03, exit_ev_oe=10), dict(long_term_debt=450, lease_liabilities=46), dict(operating_cash_needed=160)):
        st.update(ch); run("  step " + ", ".join(f"{a}={b}" for a, b in ch.items())[:34], **st)
