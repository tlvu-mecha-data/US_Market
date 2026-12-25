"""PLAB cases, 2026-12-25. $ millions unless noted. Fiscal years end around Oct 31. Run: python3 cases_2026-12-25.py"""
PRICE, SHARES = 19.02, 59.5     # Dec 24, 2026 close; 58.758M shares on Dec 10, 2026 plus about half of the 1.41M unvested
Y = list(range(2015, 2027))
REV = dict(zip(Y, (524.2, 483.5, 450.7, 535.3, 550.7, 609.7, 663.8, 824.5, 892.1, 866.9, 849.3, 871.4)))
OP = dict(zip(Y, (72.2, 52.5, 31.9, 65.6, 52.1, 63.9, 94.6, 211.9, 253.1, 221.5, 208.2, 188.0)))
NI = dict(zip(Y, (44.6, 46.2, 13.1, 42.1, 29.8, 33.8, 55.4, 118.8, 125.5, 130.7, 136.4, 122.7)))
MI = dict(zip(Y, (12.2, 9.5, 8.2, 19.2, 10.7, 6.5, 23.4, 60.5, 74.1, 53.2, 53.8, 55.4)))
EQ = dict(zip([2014] + Y, (628.1, 646.6, 710.4, 744.6, 759.7, 769.9, 805.0, 823.7, 831.5, 975.0, 1120.9, 1173.6, 1341.4)))
CFO = dict(zip(Y, (133.2, 122.1, 96.8, 130.6, 68.4, 143.0, 150.8, 275.2, 302.2, 261.4, 247.8, 302.2)))
CAPEX = dict(zip(Y, (104.0, 50.1, 92.0, 92.6, 178.4, 70.8, 109.1, 112.3, 131.3, 130.9, 188.1, 257.6)))
DA = dict(zip(range(2017, 2027), (81.7, 84.3, 83.9, 93.8, 90.4, 80.3, 80.8, 82.8, 77.6, 82.0)))
BB = {2018: 23.1, 2019: 21.7, 2020: 34.4, 2021: 48.2, 2022: 2.5, 2025: 97.4}

print("year  op margin  partners' share  ROE on start equity  cash from business less capex")
for y in Y:
    print(f"  {y}: {OP[y] / REV[y]:6.1%}  {MI[y] / (MI[y] + NI[y]):5.0%}  {NI[y] / EQ[y - 1]:6.1%}  {CFO[y] - CAPEX[y]:7.1f}")
def margin(a, b): return sum(OP[y] for y in range(a, b + 1)) / sum(REV[y] for y in range(a, b + 1))
print(f"op margin: FY17-21 {margin(2017, 2021):.1%}, FY22-26 {margin(2022, 2026):.1%}, FY17-26 {margin(2017, 2026):.1%}")
print(f"average ROE FY17-26 {sum(NI[y] / EQ[y - 1] for y in range(2017, 2027)) / 10:.1%}, FY17-21 {sum(NI[y] / EQ[y - 1] for y in range(2017, 2022)) / 5:.1%}, FY22-26 {sum(NI[y] / EQ[y - 1] for y in range(2022, 2027)) / 5:.1%}")
T = range(2017, 2027)
print(f"FY17-26: cash from business {sum(CFO[y] for y in T):,.0f}, capex {sum(CAPEX[y] for y in T):,.0f}, depreciation {sum(DA.values()):,.0f}, left {sum(CFO[y] - CAPEX[y] for y in T):,.0f}, buybacks {sum(BB.values()):.0f}, partners' profit {sum(MI[y] for y in T):.0f}, owners' profit {sum(NI[y] for y in T):.0f}")
def kept(a, b):
    k = sum(NI[y] - BB.get(y, 0) for y in range(a, b)); return k, (NI[b] - NI[a]) / k
for a in (2016, 2022): print(f"kept FY{a}-25: {kept(a, 2026)[0]:.0f}, extra yearly profit per $1 kept {kept(a, 2026)[1]:.2f}")

# ---- normal owner cash, before interest and currency gains
def owner_cash(op=165, tax=.24, mine=.69, upkeep=100, dep=82, mine_up=.75):
    return op * (1 - tax) * mine - (upkeep - dep) * mine_up
print(f"owner cash: base {owner_cash():.1f}; at FY26 profit 188 {owner_cash(188):.1f}; at the FY17-21 margin {owner_cash(871.4 * margin(2017, 2021)):.1f}")

# ---- cash that belongs to the holders
TOTAL, JV, HALF = 639.9, 529.0, .5001
outside, jv_mine = TOTAL - JV, JV * HALF
JVTAX = .13                                   # between 10% and 21% Taiwan, 5-10% China [Guess]
before = outside + jv_mine; after = outside + jv_mine * (1 - JVTAX)
RUN, BILLS, DEBT = 50, 43.6 * .75, 3.9
EXPAND = (325 - 100) * .80                    # FY27 plan above upkeep, owners' part; its gain sits in the growth rate
def net_cash(expand=EXPAND, jvtax=JVTAX): return outside + jv_mine * (1 - jvtax) - RUN - BILLS - DEBT - expand
print(f"cash {TOTAL}: outside ventures {outside:.0f}, our half of the ventures {jv_mine:.0f}, ours before tax {before:.0f}, after tax {after:.0f}; less running cash, bills, debt {net_cash(0):.0f}; less FY27 expansion {EXPAND:.0f} = {net_cash():.0f} (${net_cash() / SHARES:.2f} a share)")

def worth(want, oc=None, g=.045, mult=10, pay=.75, cash=None, n=5):
    """Highest price per share that earns `want` a year."""
    oc = owner_cash() if oc is None else oc; cash = net_cash() if cash is None else cash
    return (sum(oc * (1 + g) ** t * pay / (1 + want) ** t for t in range(1, n + 1)) + oc * (1 + g) ** n * mult / (1 + want) ** n + cash) / SHARES
def dcf(oc=None, g1=.045, g2=.025, gt=.02, r=.10, cash=None):
    o = v = owner_cash() if oc is None else oc; v = 0; cash = net_cash() if cash is None else cash
    for t in range(1, 11): o *= 1 + (g1 if t <= 5 else g2); v += o / (1 + r) ** t
    return (v + o * (1 + gt) / (r - gt) / (1 + r) ** 10 + cash) / SHARES
def ret(price=PRICE, **k):
    lo, hi = -.9, 3.
    for _ in range(200):
        m = (lo + hi) / 2; lo, hi = (m, hi) if worth(m, **k) > price else (lo, m)
    return m
CASES = {"weak": dict(oc=owner_cash(125, .25, .67, 110), g=.01, mult=7, cash=net_cash(jvtax=.21)), "base": {},
         "good": dict(oc=owner_cash(200, .22, .70, 90), g=.075, mult=12)}
for n, k in CASES.items():
    print(f"{n}: owner cash {k.get('oc', owner_cash()):.0f}; 10%/yr ${worth(.10, **k):.2f}; 20%/yr ${worth(.20, **k):.2f}; return at ${PRICE} {ret(**k):.1%}")
print(f"base value (10-year cash model at 10%) ${dcf():.2f}, less 40% ${dcf() * .6:.2f}")
EVX = PRICE * SHARES - net_cash()
print(f"price / owner cash at ${PRICE}: {EVX / owner_cash():.1f}x; market value {PRICE * SHARES:,.0f}; price/book {PRICE / (EQ[2026] / 58.758):.2f}; book ${EQ[2026] / 58.758:.2f}")
for mu in (8, 9, 10, 12, 14): print(f"  sold at {mu}x: 20% ${worth(.2, mult=mu):.2f}, return {ret(mult=mu):.1%}")
for op in (125, 145, 165, 188, 215): print(f"  op profit {op}: 20% ${worth(.2, oc=owner_cash(op)):.2f}, return {ret(oc=owner_cash(op)):.1%}")
for up in (82, 100, 120): print(f"  upkeep {up}: 20% ${worth(.2, oc=owner_cash(upkeep=up)):.2f}")
for g in (.0, .03, .045, .07): print(f"  growth {g:.1%}: 20% ${worth(.2, g=g):.2f}, return {ret(g=g):.1%}")
need = owner_cash() * (1.045 ** 5 - 1); spent = (257.6 - 100 + 325 - 100) * .8
print(f"growth of 4.5% needs +{need:.0f} by year five = {need / spent:.3f} per $ of the {spent:.0f} owners' expansion spending in FY26-27")

# ---- from the old price
S = [("old study", dict(oc=85, g=.03, mult=9, pay=.5, cash=415.9), 58.6),
     ("our own share count", dict(oc=85, g=.03, mult=9, pay=.5, cash=415.9), SHARES),
     ("cash: half of the ventures, after tax and bills", dict(oc=85, g=.03, mult=9, pay=.5, cash=net_cash(0)), SHARES),
     ("owner cash 85 to base", dict(g=.03, mult=9, pay=.5, cash=net_cash(0)), SHARES),
     ("FY27 expansion money taken off", dict(g=.03, mult=9, pay=.5), SHARES),
     ("growth 4.5%, not 3%", dict(mult=9, pay=.5), SHARES), ("sold at 10x, not 9x", dict(pay=.5), SHARES),
     ("75% of owner cash counted, not 50%", dict(), SHARES)]
last = None
for n, k, sh in S:
    v = worth(.2, **k) * SHARES / sh; print(f"  {n}: ${v:.2f}" + ("" if last is None else f" ({v - last:+.2f})")); last = v

# ---- best argument against us: FY26 profit lasts, the new plants earn 10c a dollar, sold at 12x
k = dict(oc=owner_cash(188, .22, .69, 90), g=.075, mult=12, pay=1.0)
print(f"against us: owner cash {k['oc']:.0f}, return {ret(**k):.1%}, 20% price ${worth(.2, **k):.2f}")
print(f"yaml: owner cash {owner_cash():.1f}; claims {-net_cash():.1f}")
