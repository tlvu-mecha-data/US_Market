"""ABEV (Ambev) cases, 2026-12-29. Reais first, then dollars. Run: python3 cases_2026-12-29.py   (R$ millions unless noted)"""
import math
FX = 5.68            # R$ per $, Dec 28, 2026 close
SH = 15476.3         # million diluted shares, Sep 30, 2026; 1 US share (ADS) = 1 share
PRICE = 2.59         # Dec 28, 2026 close, already without the December payout

Y = range(2015, 2026)
def d(first, *v): return dict(zip(range(first, first + len(v)), v))
REV = d(2014, 38080, 46720, 45603, 47899, 50231, 52600, 58379, 72854, 79709, 79737, 89453, 88243)
NI = d(2014, 12066, 12424, 12547, 7332, 11025, 11780, 11379, 12671, 14458, 14502, 14437, 15503)        # to Ambev's owners
OP = d(2014, 15827, 18779, 17105, 16427, 16989, 16075, 15972, 17080, 17688, 18831, 21802, 23318)
EQ = d(2014, 42222, 48332, 44825, 46009, 56341, 61278, 73816, 82643, 81956, 78969, 98642, 87914)
DECL = d(2015, 9199, 11145, 8483, 7546, 7717, 7716, 9500, 12000, 11500, 10505, 17401)
BUYB = d(2015, 824, 0, 39, -7, 32, 7, 44, 54, 119, 468, 1861)
CFO = d(2015, 23581, 12344, 17874, 17911, 18381, 18856, 22901, 20642, 24711, 26099, 24450)
CAPEX = d(2015, 5261, 4133, 3204, 3571, 5069, 4693, 7677, 6533, 6004, 4749, 4591)
LEASE = d(2015, 8, 3, 9, 13, 537, 499, 663, 855, 1180, 1331, 1152)
HEDGE = d(2015, 2327, 3208, 1460, 1153, 2422, 2972, 2090, 3255, 2731, 2681, 3104)   # paid, booked under financing
PAID = d(2015, 11490, 10331, 8820, 8814, 7871, 6850, 11115, 12242, 11922, 4056, 20464)
AVGFX = d(2014, 2.3512, 3.3360, 3.4839, 3.1910, 3.6513, 3.9440, 5.1587, 5.3958, 5.1605, 4.9946, 5.3872, 5.5891)
IPCA = d(2015, 10.67, 6.29, 2.95, 3.75, 4.31, 4.52, 10.06, 5.79, 4.62, 4.83, 4.26)
infl = math.prod(1 + v / 100 for v in IPCA.values()) - 1

print("year  profit ROE-start  free cash  paid out(decl+buyb)  $profit  $payouts")
FCF = {y: CFO[y] - CAPEX[y] - LEASE[y] - HEDGE[y] for y in Y}
for y in Y:
    print(y, NI[y], f"{NI[y]/EQ[y-1]:.1%}", FCF[y], f"{(DECL[y]+BUYB[y])/NI[y]:.0%}", f"{NI[y]/AVGFX[y]:,.0f}", f"{(PAID[y]+BUYB[y])/AVGFX[y]:,.0f}")
print(f"2014 profit ${NI[2014]/AVGFX[2014]:,.0f}M; inflation 2014-25 {infl:.0%}; ROE 5y avg {sum(NI[y]/EQ[y-1] for y in range(2021,2026))/5:.1%}; 10y {sum(NI[y]/EQ[y-1] for y in range(2016,2026))/10:.1%}")
S = range(2016, 2026)
print("2016-25: profit", sum(NI[y] for y in S), "free cash", sum(FCF[y] for y in S), "declared", sum(DECL[y] for y in S), "buybacks", sum(BUYB[y] for y in S))
print("2015-25 dollars paid incl buybacks", round(sum((PAID[y] + BUYB[y]) / AVGFX[y] for y in Y)))

# ---- Brazil Beer
print(f"Brazil Beer 2014-25: volume {89395/86904-1:+.1%}; revenue/hl {450.0/235.5-1:+.0%}; cost/hl {216.8/70.9-1:+.0%}; op profit before one-offs {(10278+36)/(9403+11)-1:+.0%}, after inflation {((10278+36)/(9403+11))/(1+infl)-1:+.0%}")
# ---- normal profit
op_ttm = 22674.3 - 15641.5 + 16378.1
fin = {2021: -3205.4 - 329.5 - 687.4 - 922.4, 2022: -3423.1 - 791.6 - 1200.2 - 1603.5, 2023: -3609.8 - 1072.2 - 964.2 - 176.1, 2024: -2318.3 - 1519.2 - 799.8 + 451.7, 2025: -4001.8 - 1211.3 - 813.2 + 106.2 - 269}
print("normalized operating profit 12 months to Sep 2026", round(op_ttm))
print("finance cost without cash interest, tax-credit interest, inflation accounting, 2017 amnesty:", {k: round(v) for k, v in fin.items()}, "avg", round(sum(fin.values()) / 5))
for f, t in ((5000, .20), (5500, .22), (5700, .24)):
    pt = op_ttm - f; print(f"  finance {f}, tax {t:.0%}: to owners {pt*(1-t)-470:,.0f}")
print("company normalized profit 12 months:", round(15988.4 - 643.3 - 10496.0 + 11718.7), "before minorities, if 2025's exceptional gain was untaxed (approx.)")
print(f"2025 free cash {FCF[2025]:,} less minorities 485, less cash interest after tax {1211*.72:,.0f} = {FCF[2025]-485-1211*.72:,.0f}")
OE = 14000
print(f"normal profit {OE}: R${OE/SH:.2f} a share, ${OE/SH/FX:.3f}; price/profit {PRICE*FX*SH/OE:.1f}x; market value R${PRICE*FX*SH:,.0f}M; in dollars ${OE/FX:,.0f}M; on start equity {OE/EQ[2025]:.1%}")
# ---- tax breaks
for y, (inc, ioc, other) in {2020: (1489, 2213, 123), 2021: (1883, 2516, 213), 2022: (2535, 4080, 234), 2023: (3040, 3910, 120), 2024: (3243, 1285, 445), 2025: (3485, 1411, 625)}.items():
    print(y, "tax help", inc + ioc + other, f"= {(inc+ioc+other)/NI[y]:.0%} of owners' profit; state part {inc/OP[y]:.0%} of operating profit")
# ---- spare cash for a buyer in January 2027
cash = 19199.4 - 4119.7 - 6399 ; q4 = 5000
print(f"net cash 19,199 less payouts owed 4,120 and December 6,399 = {cash:,.0f}; plus Q4 cash about {q4} [Guess]; less stuck 4,071 and Dominican put ~1,100 = {cash+q4-4071-1100:,.0f}; claims 105,900: {(cash+q4-4071-1100)/105900:.0%} lost uses it all")

# ---- kept money
def kept(a, b, y0, y1, fx=False):
    q = lambda v, y: v / (AVGFX[y] if fx else 1)
    return sum(q(NI[y] - DECL[y] - BUYB[y], y) for y in range(a, b + 1)), q(y1, 2025) - q(y0, a - 1)
for fx in (False, True):
    for a, y0, y1, n in ((2015, NI[2014], NI[2025], "reported"), (2015, NI[2014], 14000, "normal"), (2020, NI[2019], 14000, "since 2019, normal")):
        k, g = kept(a, 2024, y0, y1, fx); print("$" if fx else "R$", n, f"kept {k:,.0f}, profit {g:+,.0f} = {g/k:.2f} per 1 kept")

# ---- value
BASE = dict(ni=OE, g=.035, payout=.95, real=.035, tax=.12, pe=13, extra=0)
def worth(want, **k):
    p = {**BASE, **k}
    pv = sum(p["ni"] * (1 + p["g"]) ** t * p["payout"] * (1 - p["tax"]) / (1 + p["real"]) ** t / (1 + want) ** t for t in range(1, 6))
    end = p["ni"] * (1 + p["g"]) ** 5 * p["pe"] / (1 + p["real"]) ** 5 / (1 + want) ** 5
    return (pv + end + p["extra"]) / FX / SH
def ret(price, **k):
    lo, hi = -.9, 3.
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if worth(m, **k) > price else (lo, m)
    return m
CASES = {"weak": dict(ni=12500, g=.01, real=.06, tax=.15, pe=10, extra=-10000), "base": {}, "good": dict(ni=15000, g=.07, real=.01, tax=.10, pe=16, extra=8000)}
for n, c in CASES.items():
    print(f"{n}: worth at 10% ${worth(.10, **c):.2f}; 20% price ${worth(.20, **c):.2f}; return at ${PRICE}: {ret(PRICE, **c):.1%}")
v = worth(.10); print(f"base value {v:.3f} less 40% = {v*.6:.3f}; less 35% {v*.65:.2f}; less 30% {v*.7:.2f}")
now = PRICE * FX * SH / OE
print(f"today's multiple {now:.1f}x holds: {ret(PRICE, pe=now):.1%}, 20% price {worth(.2, pe=now):.2f}, value {worth(.1, pe=now):.2f}; and no currency loss {ret(PRICE, pe=now, real=0):.1%}")
print(f"real never falls: 20% ${worth(.2, real=0):.2f}, return {ret(PRICE, real=0):.1%}; good case but real -3.5%: {ret(PRICE, **{**CASES['good'], 'real': .035}):.1%}")
for x in (10, 11, 13, 15, 17): print(f"  sold at {x}x: 20% ${worth(.2, pe=x):.2f} value ${worth(.1, pe=x):.2f} return {ret(PRICE, pe=x):.1%}")
for x in (0, .02, .035, .05, .07): print(f"  growth {x:.1%}: 20% ${worth(.2, g=x):.2f} return {ret(PRICE, g=x):.1%}")
for x in (12500, 13000, 14000, 15000, 16100): print(f"  profit {x}: 20% ${worth(.2, ni=x):.2f} return {ret(PRICE, ni=x):.1%}")
for x in (0, -10000, -21000, -30800): print(f"  claims cost {-x}: value ${worth(.1, extra=x):.2f}")
g5 = 14000 * 1.035 ** 5; inc = 3600 * 1.035 ** 5
print(f"2031 profit {g5:,.0f}; state breaks then {inc:,.0f} before tax if kept whole, about {inc*.75/g5:.0%} of profit after tax")
gross, net = .5313, .3432 * .825 + .1881 * .9
print(f"2026 payout R${gross} gross, {net:.4f} after tax = ${net/FX:.4f}, {net/FX/PRICE:.1%} of price ({gross/FX/PRICE:.1%} gross); buybacks 3,400 = {3400/SH/FX/PRICE:.1%}")
# ---- step from $1.93
def old(): 
    f = 3540; e = (4240 - 600) - 526 - 106
    return (sum(f * 1.03 ** t * .75 / 1.2 ** t for t in range(1, 6)) + f * 1.03 ** 5 * 11 / 1.2 ** 5 + e) / 15417
last = old(); print(f"  old study rebuilt ${last:.2f}")
def st(oe, g, real, tax, pe, sh, extra, pay=.95):
    return (sum(oe * ((1 + g) / (1 + real)) ** t * pay * (1 - tax) / 1.2 ** t for t in range(1, 6)) + oe * ((1 + g) / (1 + real)) ** 5 * pe / 1.2 ** 5 + extra) / sh
E0 = 3640 - 526 - 106
for n, a in [("fresh exchange rate, 5.68 not 5.168", (3540 * 5.168 / 5.68, .03, 0, 0, 11, 15417, E0 * 5.168 / 5.68, .75)),
             ("normal profit 14.0bn, not 18.3bn, growing 3.5% in reais", (14000 / 5.68, .035, 0, 0, 11, SH, E0 * 5.168 / 5.68)),
             ("spare cash set against the tax claims", (14000 / 5.68, .035, 0, 0, 11, SH, 0)),
             ("real loses 3.5% a year", (14000 / 5.68, .035, .035, 0, 11, SH, 0)),
             ("Brazil's tax on payouts", (14000 / 5.68, .035, .035, .12, 11, SH, 0)),
             ("sold at 13x, not 11x", (14000 / 5.68, .035, .035, .12, 13, SH, 0))]:
    v = st(*a); print(f"  {n}: ${v:.2f} ({v-last:+.2f})"); last = v
