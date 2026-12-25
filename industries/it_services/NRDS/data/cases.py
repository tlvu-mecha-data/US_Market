"""NerdWallet sums and cases behind research.md. Run from anywhere: python3 data/cases.py (USD millions)"""
import copy, pathlib, sys
here = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(here.parents[4] / "tools"))
import valuation as v
# --- revenue left after paid (performance) advertising
REV = {2019:228.3,2020:245.3,2021:379.6,2022:538.9,2023:599.4,2024:687.6,2025:836.6}
PERF= {2019:46.2,2020:49.0,2021:97.7,2022:168.4,2023:206.5,2024:297.4,2025:416.9}   # 2019-21 = rounded % x total
OP  = {2019:28.4,2020:1.9,2021:-39.0,2022:-19.0,2023:3.6,2024:9.4,2025:65.2}
for y in REV: print(y, "after ads", round(REV[y]-PERF[y],1), f"ads/rev {PERF[y]/REV[y]:.0%}", "op", OP[y])
print("sum op 2019-25", round(sum(OP.values()),1))
Q = {"Q1'25":(209.2,97.6),"Q2'25":(186.9,89.5),"Q3'25":(215.1,104.8),"Q4'25":(225.4,125.0),"Q1'26":(222.2,121.7),"Q2'26":(197.3,116.1),"Q3'26":(239.6,139.9)}
A = {k: round(a-b,1) for k,(a,b) in Q.items()}; print(A)
n25=sum(A[k] for k in list(A)[:3]); n26=sum(A[k] for k in list(A)[4:]); print("9M", round(n25,1), round(n26,1), f"{n26/n25-1:.1%}", "Q3", f"{A[chr(81)+chr(51)+chr(39)+'26']/A[chr(81)+chr(51)+chr(39)+'25']-1:.1%}")
ttm_op = 53.6+19.4; print("TTM op", ttm_op, "rev", round(659.1+225.4,1), "after ads", round(n26+A["Q4'25"],1))
print("FY26 guide op mid", 53.6+5, "clean (+3.9 stock pay, +1.2 deal costs)", 53.6+5+5.1)
print("biggest customer 2025", round(.26*836.6), "2024", round(.22*687.6))
# --- buybacks
b=[(20.0,2.268),(80.4,6.486),(70.3,5.834),(99.7,9.836)]; d=sum(x for x,_ in b); s=sum(y for _,y in b)
print("bought", round(d,1), round(s,2), "avg", round(d/s,2), "2026 avg", round(99.7/9.836,2), "shares 75.12 ->", 63.292, "to staff", round(s-(75.12-63.292),1))
# --- ROE on start equity, kept money
NI={2022:-10.2,2023:-11.8,2024:30.4,2025:48.7,2026:39.6+5*.72}; EQ={2021:257.6,2022:341.7,2023:366.9,2024:364.2,2025:374.5}
print("ROE", {y: f"{NI[y]/EQ[y-1]:.1%}" for y in NI})
print("equity added since end 2019", round(341.4-76.8,1), "after-tax op", round(28.4*.75,1), "->", round(60*.73,1), "per $", round((60*.73-28.4*.75)/(341.4-76.8),2))
# --- owner earnings at the guided 2026 profit
clean=53.6+5+3.9+1.2; soft=22.5-15.0; intan=12.0; buy=(1.0+8.1+12.8+2.0+21.2+2.0)/3
print("clean op", round(clean,1), "+ software catch-up", soft, "+ bought intangibles", intan, "after tax", round((clean+soft+intan)*.73,1), "less buying companies", round(buy,1), "=", round((clean+soft+intan)*.73-buy,1))
print("cash check, last 12 months: free cash flow 129.1 less stock pay 31.2 less taxes not yet paid ~23 less buying companies ~16 =", round(129.1-31.2-23-16,0), "on $14M more profit than 2026 guidance")
base = v.load(here.parents[1] / "valuation.yaml")
def run(name, **k):
    dd = copy.deepcopy(base); a = dd["assumptions"]
    for x, y in k.items():
        if x in a: a[x] = y
        elif x in dd["balance_sheet"]: dd["balance_sheet"][x] = y
        else: dd["market"][x] = y
    r, _ = v.value_operating(dd); e = r["expected_return_at_price"]
    print(f"{name:46s} value {r['intrinsic_value']:6.2f}  less margin {r['price_after_mos']:6.2f}  20%/yr {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {'n/a' if e is None else format(e*100,'5.1f')}%  EV/OE {r['ev_oe']:.1f}")
if __name__ == "__main__":
    run("Middle (OE 40, 0%, 9x)")
    run("Weak (OE 15, -5%/-3%, 6x)", normalized_owner_earnings=15, growth_1_5=-.05, growth_6_10=-.03, terminal_growth=0, exit_ev_oe=6)
    run("Good (OE 60, 4%/3%/2%, 11x)", normalized_owner_earnings=60, growth_1_5=.04, growth_6_10=.03, terminal_growth=.02, exit_ev_oe=11)
    run("Middle, all cash ours but 20", operating_cash_needed=20)
    run("Middle, OE 50 (old)", normalized_owner_earnings=50)
    run("Middle, 2% growth", growth_1_5=.02, growth_6_10=.02, terminal_growth=.01)
    run("Middle, 30% margin", margin_of_safety=.30)
    for o in (45,55,60,65,70,75,80): run(f"OE {o}, rest middle", normalized_owner_earnings=o)
    st=dict(normalized_owner_earnings=50, growth_1_5=.02, growth_6_10=.02, terminal_growth=.01, operating_cash_needed=20, diluted_shares_m=64.7, tax_rate=.25)
    run("  old study", **st)
    for ch in (dict(normalized_owner_earnings=40), dict(growth_1_5=0,growth_6_10=0,terminal_growth=0), dict(operating_cash_needed=40), dict(diluted_shares_m=65.0)):
        st.update(ch); run("  step "+", ".join(ch), **st)
