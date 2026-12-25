"""IOSP bear / base / bull cases and steps. Run from anywhere: python3 data/cases.py"""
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
    print(f"{name:44s} value {r['intrinsic_value']:7.2f}  less margin {r['price_after_mos']:6.2f}  20%/yr {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']*100:5.1f}%  EV/OE {r['ev_oe']:.1f}")
def oe(op, da=39, capex=52): return op * (1 - 0.255) + da - capex
if __name__ == "__main__":
    print("OE at 163/159/125/195:", [round(oe(163)), round(oe(159)), round(oe(125, capex=55)), round(oe(195, capex=55))])
    run("Base (op 163, 3%, 11x)")
    run("Bear (op 125, 1%, 8x)", normalized_owner_earnings=oe(125, capex=55), growth_1_5=.01, growth_6_10=.01, exit_ev_oe=8)
    run("Bull (op 195, 4.5%, 13x)", normalized_owner_earnings=oe(195, capex=55), growth_1_5=.045, growth_6_10=.035, terminal_growth=.025, exit_ev_oe=13)
    run("Mexico comes back at half (+$25M op)", normalized_owner_earnings=oe(188))
    run("Lead additive gone at once (-$15M op)", normalized_owner_earnings=oe(148))
    run("Base, op +10", normalized_owner_earnings=oe(173))
    run("Base, 13x exit", exit_ev_oe=13)
    run("Base, 9x exit", exit_ev_oe=9)
    run("Clean-up provision counted as debt ($48M)", long_term_debt=64)
    for p in (65, 60, 55, 50, 45): run(f"Base at ${p}", price=p)
    st = dict(normalized_owner_earnings=140, growth_1_5=.04, growth_6_10=None, terminal_growth=.03, exit_ev_oe=13, payout_ratio=.9, margin_of_safety=.25, operating_cash_needed=60, diluted_shares_m=24.8, lease_liabilities=47, long_term_debt=0)
    st = {k: x for k, x in st.items()}; st["growth_6_10"] = .035
    run("  old study", **st)
    for ch in (dict(normalized_owner_earnings=108), dict(growth_1_5=.03, growth_6_10=.025, terminal_growth=.02), dict(exit_ev_oe=11), dict(payout_ratio=.80), dict(operating_cash_needed=89), dict(lease_liabilities=0, long_term_debt=16), dict(diluted_shares_m=24.75), dict(margin_of_safety=.30)):
        st.update(ch); run("  step " + ", ".join(f"{a}={b}" for a, b in ch.items())[:36], **st)
