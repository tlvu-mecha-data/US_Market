"""JOUT weak / middle / good cases and steps. Run from anywhere: python3 data/cases.py"""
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
    r, _ = v.value_operating(d); e = r["expected_return_at_price"]
    print(f"{name:42s} value {r['intrinsic_value']:6.2f}  less margin {r['price_after_mos']:6.2f}  20%/yr {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {'n/a' if e is None else format(e*100,'5.1f')}%  EV/OE {r['ev_oe']:.1f}")
    return r
def oe(op, da=20, capex=23, buy=1): return op * .75 + da - capex - buy
if __name__ == "__main__":
    print("OE at 5/20/45:", oe(5, capex=22), oe(20), oe(45, da=21, capex=24))
    run("Middle (op 20, 2%, 10x)")
    run("Weak (op 5, 0%, 8x)", normalized_owner_earnings=oe(5, capex=22, buy=0), growth_1_5=0, growth_6_10=0, terminal_growth=0, exit_ev_oe=8)
    run("Good (op 45, 3%, 12x)", normalized_owner_earnings=oe(45, da=21, capex=24), growth_1_5=.03, growth_6_10=.025, exit_ev_oe=12)
    run("Middle, all cash ours but 40 (old way)", operating_cash_needed=40)
    run("Middle, 30% margin", margin_of_safety=.30)
    run("Middle, 12x exit", exit_ev_oe=12)
    run("Middle at $19.92", price=19.92)
    for op in (30, 35, 40, 50, 60, 70): run(f"op {op}, rest as middle", normalized_owner_earnings=oe(op))
    st = dict(normalized_owner_earnings=20, payout_ratio=.70, operating_cash_needed=40, long_term_debt=0, diluted_shares_m=10.3)
    run("  old study", **st)
    for ch in (dict(normalized_owner_earnings=11), dict(operating_cash_needed=79), dict(payout_ratio=.80), dict(long_term_debt=6), dict(diluted_shares_m=10.55)):
        st.update(ch); run("  step " + ", ".join(f"{a}={b}" for a, b in ch.items()), **st)
