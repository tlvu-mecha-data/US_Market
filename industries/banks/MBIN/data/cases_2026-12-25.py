"""Normal profit, steps, stress test and cases in research.md section 7. Run from the repo root: python3 industries/banks/MBIN/data/cases_2026-12-25.py"""
import sys
sys.path.insert(0, "tools")
import valuation as v

LOANS, SHARES, TAX, PREF = 12267, 45.95, 0.225, 41.0
BOOK = 42.05          # common equity 1,932.0 / 45.94 on 2026-09-30, preferred stock taken out
NII, FEES, COSTS = 555, 147, 312

def eps(nii, fees, costs, credit):
    pre = nii + fees - costs
    common = (pre - credit * LOANS) * (1 - TAX) - PREF
    return pre, common, common / SHARES

for name, fees, credit in [("losses 0.20%", FEES, .0020), ("0.45% = base", FEES, .0045), ("0.70%", FEES, .0070), ("1.00% (as in 2025)", FEES, .0100),
                           ("0.45%, no gains on loan sales", FEES - 60, .0045)]:
    pre, c, e = eps(NII, fees, COSTS, credit)
    print(f"{name:30s} before losses {pre:4.0f}  to common {c:4.0f}  EPS {e:5.2f}  on book {e/BOOK:.1%}")
pre = NII + FEES - COSTS
print(f"stress: 10% of loans x 30% = {LOANS*.03:.0f} against {pre} a year before losses = {LOANS*.03/pre:.2f} years; reserve 82")
marks = 71 * (1 - .22) / SHARES
print(f"last 12 months EPS 6.07 less marks of about 71 before tax = {6.07 - marks:.2f}")

# Kept money, per share after the 2022 split: EPS less dividends
E = {2016: .98, 2017: 1.52, 2018: 1.38, 2019: 1.58, 2020: 3.85, 2021: 4.76, 2022: 4.47, 2023: 5.64, 2024: 6.30, 2025: 3.78}
D = {2016: .13, 2017: .13, 2018: .16, 2019: .19, 2020: .21, 2021: .24, 2022: .28, 2023: .32, 2024: .36, 2025: .40}
BK = {2015: 4.37, 2016: 5.20, 2017: 7.57, 2018: 8.82, 2019: 10.25, 2020: 13.87, 2021: 18.37, 2022: 22.27, 2023: 27.78, 2024: 34.33, 2025: 37.65}
for y in E: print(y, f"ROE on start-of-year common book {E[y]/BK[y-1]:.1%}")
kept = lambda a, b: sum(E[y] - D[y] for y in range(a, b + 1))
n = eps(NII, FEES, COSTS, .0045)[2]
print(f"kept 2017-25 {kept(2017,2025):.2f}: EPS .98 to normal {n:.2f} = {(n-.98)/kept(2017,2025):.2f} per dollar; to 2024 peak {(6.30-.98)/kept(2017,2024):.2f}")
print(f"kept 2021-25 {kept(2021,2025):.2f}: EPS 3.85 to normal {n:.2f} = {(n-3.85)/kept(2021,2025):.2f} per dollar")

def run(name, book, roe, keep, exit_pb, mos):
    d = {"ticker": "MBIN", "type": "financial", "risk": "high", "market": {"price": 43.80}, "history": [],
         "financial": dict(bvps=book, sustainable_roe=roe, retention=keep, exit_pb=exit_pb, margin_of_safety=mos,
                           terminal_growth=0.03, discount_rate=0.10, holding_years=5, target_return=0.20)}
    r = v.value_financial(d)[0]
    print(f"{name:34s} value {r['intrinsic_value']:6.2f}  after margin {r['price_after_mos']:6.2f}  20% price {r['price_for_target_return']:6.2f}  buy {r['buy_price']:6.2f}  return {r['expected_return_at_price']:.1%}")

run("old inputs", 42.05, .13, .90, 1.1, .30)
run("ROE 11.3%", 42.05, .113, .90, 1.1, .30)
run("exit 1.0x", 42.05, .113, .90, 1.0, .30)
run("margin 40% = base", 42.05, .113, .90, 1.0, .40)
loss = (LOANS * .03 - 82) * (1 - TAX) / SHARES
print(f"bear book {42.05 - loss:.2f} (loss {loss:.2f} a share)")
run("bear", 42.05 - loss, .07, .90, 0.7, .40)
run("bull", 42.05, .145, .92, 1.25, .40)
