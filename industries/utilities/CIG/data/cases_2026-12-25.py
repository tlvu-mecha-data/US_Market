"""CIG (Cemig) cases, 2026-12-25. Reais first, then dollars. Run: python3 cases_2026-12-25.py   (R$ millions unless noted)"""
import math
FX = 5.65            # R$ per $, Dec 23, 2026 (same rate as the TIM study); Cemig preferred in Sao Paulo / CIG gives about the same
SH = 2860.7          # million shares, common + preferred; 1 CIG = 1 preferred
PRICE = 1.90         # Dec 24, 2026 close, already without the December payout

# ---- ten years (20-F; 2015 and 2018-19 as first reported)
NI = {2015: 2469, 2016: 334, 2017: 1001, 2018: 1700, 2019: 3127, 2020: 2864, 2021: 3751, 2022: 4092, 2023: 5764, 2024: 7117, 2025: 4897}
EQ = {2014: 11281, 2015: 12984, 2016: 12930, 2017: 14326, 2018: 14579, 2019: 15887, 2020: 17474, 2021: 19457, 2022: 21778, 2023: 24650, 2024: 27377, 2025: 28576}
DIV = {2015: 634, 2016: 380, 2017: 500, 2018: 867, 2019: 764, 2020: 1482, 2021: 1967, 2022: 2232, 2023: 3124, 2024: 3734 + 1420, 2025: 3513}
CFO = {2015: 3007, 2016: 1213, 2017: 580, 2018: 1008, 2019: 2036, 2020: 8607, 2021: 3685, 2022: 6612, 2023: 6646, 2024: 5496, 2025: 4077}
CAPEX = {2015: 1083, 2016: 1141, 2017: 1117, 2018: 878, 2019: 1927, 2020: 1537, 2021: 2031, 2022: 3404, 2023: 4943, 2024: 5358, 2025: 6464}
AVGFX = {2014: 2.3512, 2015: 3.3360, 2016: 3.4839, 2017: 3.1910, 2018: 3.6513, 2019: 3.9440, 2020: 5.1587, 2021: 5.3958, 2022: 5.1605, 2023: 4.9946, 2024: 5.3872, 2025: 5.5891}
print("year  profit  ROE start  payout  $ profit  cash-capex")
for y in NI:
    print(y, NI[y], f"{NI[y]/EQ[y-1]:.1%}", f"{DIV[y]/NI[y]:.0%}", f"{NI[y]/AVGFX[y]:,.0f}", CFO[y] - CAPEX[y])
print("cash minus capex 2016-25:", sum(CFO[y] - CAPEX[y] for y in range(2016, 2026)), "; 2021-25:", sum(CFO[y] - CAPEX[y] for y in range(2021, 2026)), "; dividends declared 2021-25", sum(DIV[y] for y in range(2021, 2026)))

# ---- normal profit: company-adjusted profit by quarter
ADJ = {"4Q25": 1023, "1Q26": 979, "2Q26": 1117, "3Q26": 923}
TTM = sum(ADJ.values()); print("adjusted profit, 12 months to Sep 2026:", TTM, f"= R${TTM/SH:.2f} a share, price/profit {PRICE*FX/(TTM/SH):.1f}x")
print(f"adjusted 2025 4,150: ROE on start equity {4150/EQ[2024]:.1%}")
cfo_ttm, da_ttm = 653 + 1119 + 555 + 1533, 423 + 401 + 410 + 428
print("12-month cash from operations", cfo_ttm, "less wear and tear", da_ttm, "=", cfo_ttm - da_ttm)
avg = (6646 + 5496 + 4077 + cfo_ttm * .75) / 3.75 - (1274 + 1376 + 1533 + da_ttm * .75) / 3.75
print(f"average 2023 to Sep 2026: cash after wear and tear {avg:,.0f}")

# ---- the two dams under quotas: 475 + 257 average MW (Moody's)
mwh = (475 + 257 + 54) * 8.76
print(f"three plants {mwh:,.0f} thousand MWh a year; EBITDA 900 = R${900000/mwh:.0f} a MWh; if 250 stays, profit lost after 34% tax = {(900-250)*.66:.0f}")
# ---- 2028 review: asset base 15.2bn (2023) with inflation vs the 30bn target
emb = 15.2 * 1.045 ** 5; print(f"base already in the bill by 2028 {emb:.1f}bn; 30bn target adds {30-emb:.1f}bn x 8.03% = {(30-emb)*80.3:,.0f} a year after tax")

# ---- retained money test
def kept(a, b, base, end, fx=False):
    k = sum((NI[y] - DIV[y]) / (AVGFX[y] if fx else 1) for y in range(a, b + 1)); return k, (end - base) / k
b0 = sum(NI[y] for y in (2015, 2016, 2017)) / 3
k, r = kept(2016, 2024, b0, 4150); print(f"kept 2016-24 R${k:,.0f}; adjusted 2025 profit less 2015-17 average {b0:,.0f} = {r:.2f} per R$1 kept")
b1 = sum(NI[y] / AVGFX[y] for y in (2015, 2016, 2017)) / 3
k, r = kept(2016, 2024, b1, 4150 / AVGFX[2025], True); print(f"in dollars kept {k:,.0f}; {b1:,.0f} -> {4150/AVGFX[2025]:,.0f}: {r:.2f}")
k, r = kept(2022, 2024, 3751, 4150); print(f"kept 2022-24 R${k:,.0f}: {r:.2f} (from 2021 profit 3,751 to adjusted 4,150)")
print(f"since 2014 profit 3,137 ($ {3137/AVGFX[2014]:,.0f}M) -> 4,150 ($ {4150/AVGFX[2025]:,.0f}M)")

def flows(ni, g, payout, real, tax, years=5):
    """Payouts a buyer today receives in year t. 2026's payouts already went ex (paid in 2027), so year 1 brings only a small top-up.
    Payouts on the profit of years 1-5 arrive one year later; the last one comes after the sale but still belongs to the seller."""
    out = [150 * (1 - tax) / (1 + real)]
    for t in range(2, years + 2):
        out.append(ni * (1 + g) ** (t - 1) * payout * (1 - tax) / (1 + real) ** t)
    return out

BASE = dict(ni=4000, g=.045, payout=.50, real=.035, tax=.16, pe=7.0)
def worth(want, **k):
    p = {**BASE, **k}; pe = p.pop("pe"); f = flows(**p)
    pv = sum(x / (1 + want) ** t for t, x in enumerate(f, 1))
    end = p["ni"] * (1 + p["g"]) ** 5 * pe / (1 + p["real"]) ** 5
    return (pv + end / (1 + want) ** 5) / FX / SH
def ret(price, **k):
    lo, hi = -.9, 3.
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if worth(m, **k) > price else (lo, m)
    return m
CASES = {"weak": dict(ni=3400, g=.01, payout=.50, real=.06, tax=.175, pe=5), "base": {}, "good": dict(ni=4400, g=.08, payout=.60, real=.01, tax=.15, pe=8.5)}
for n, c in CASES.items():
    print(f"{n}: worth at 10% ${worth(.10, **c):.2f}; 20% price ${worth(.20, **c):.2f}; return at ${PRICE}: {ret(PRICE, **c):.1%}")
v = worth(.10); print(f"base value {v:.2f} less 40% = {v*.6:.2f}; less 30% {v*.7:.2f}")
print(f"real never falls: 20% ${worth(.2, real=0):.2f}, return {ret(PRICE, real=0):.1%}")
for x in (5, 6, 7, 8, 9): print(f"  sold at {x}x: 20% ${worth(.2, pe=x):.2f} return {ret(PRICE, pe=x):.1%}")
for x in (.02, .045, .07): print(f"  growth {x:.1%}: 20% ${worth(.2, g=x):.2f} return {ret(PRICE, g=x):.1%}")
for x in (3400, 3700, 4000, 4300): print(f"  profit {x}: 20% ${worth(.2, ni=x):.2f} return {ret(PRICE, ni=x):.1%}")
print(f"payout tax break ends (profit -{2138*.34*.8:,.0f}): 20% ${worth(.2, ni=4000-580, tax=.10):.2f}")
print(f"against us: profit 4,000 growing 8%, sold at 8.5x, real -1%: {ret(PRICE, g=.08, pe=8.5, real=.01):.1%}; same with real -3.5% {ret(PRICE, g=.08, pe=8.5):.1%}")
y5 = 4000 * 1.045 ** 5; print(f"2031 profit {y5:,.0f}; share of book then about {7*y5/(30718 + .5*sum(4000*1.045**t for t in range(1,6))):.2f}x; dividends today {2138.5/SH:.3f} R$/sh = {2138.5/SH/FX/PRICE:.1%} gross, {2138.5*.825/SH/FX/PRICE:.1%} after 17.5% tax")
print("claims a buyer inherits: net debt 19,706 + payouts declared", round(3096 / 2 + 2138.5), "=", round(19706 + 1548 + 2138.5))

# ---- what changed from $1.44 (highest price for 20% a year)
def step(ni, g, payout, real, tax, pe, wait):
    f = [ni * (1 + g) ** t * payout * (1 - tax) / (1 + real) ** t for t in range(1, 6)] if not wait else flows(ni, g, payout, real, tax)
    return (sum(x / 1.2 ** t for t, x in enumerate(f, 1)) + ni * (1 + g) ** 5 * pe / (1 + real) ** 5 / 1.2 ** 5) / FX / SH
old = sum(1.874 * 1.028 ** (t - 1) * .14 * .8 / 1.2 ** t for t in range(1, 6)) + 1.874 * 1.028 ** 5 * .9 / 1.2 ** 5
last = old; print(f"  old study ${old:.2f}")
for n, a in [("profit 4,000 growing 4.5%, half paid out not 80%, sold at 7x", (4000, .045, .5, 0, 0, 7, False)), ("real loses 3.5% a year", (4000, .045, .5, .035, 0, 7, False)),
             ("16% Brazilian tax on payouts", (4000, .045, .5, .035, .16, 7, False)), ("payouts arrive a year later, 2026's already gone", (4000, .045, .5, .035, .16, 7, True))]:
    v = step(*a); print(f"  {n}: ${v:.2f} ({v-last:+.2f})"); last = v
IPCA = {2015: 10.67, 2016: 6.29, 2017: 2.95, 2018: 3.75, 2019: 4.31, 2020: 4.52, 2021: 10.06, 2022: 5.79, 2023: 4.62, 2024: 4.83, 2025: 4.26}
print(f"inflation 2014-25 {math.prod(1+v/100 for v in IPCA.values())-1:.0%}; adjusted profit after inflation {4150/3137/math.prod(1+v/100 for v in IPCA.values())-1:.0%}")
print("US owner a year, Webull adjusted: from end 2014", f"{(1.90/.858839)**(1/12)-1:.1%}", "end 2016", f"{(1.90/.446017)**(1/10)-1:.1%}", "end 2019", f"{(1.90/.752366)**(1/7)-1:.1%}")
