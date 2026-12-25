"""OLED (Universal Display) cases, 2026-12-25. $ millions unless noted. Run: python3 cases_2026-12-25.py"""
PRICE, SHARES = 75.89, 45.5     # Dec 24, 2026 close; 45.02M shares on Oct 23, 2026 plus about 0.5M for unvested stock
Y = list(range(2015, 2026))
REV = dict(zip(Y, (191.0, 198.9, 335.6, 247.4, 405.2, 428.9, 553.5, 616.6, 576.4, 647.7, 650.6)))
OP = dict(zip(Y, (32.3, 68.4, 146.2, 56.7, 158.3, 157.5, 227.6, 267.1, 217.2, 238.8, 248.6)))   # 2015 is after a 33.0 stock write-down
NI = dict(zip(Y, (14.7, 48.1, 103.9, 58.8, 138.3, 133.4, 184.2, 210.1, 203.0, 222.1, 242.1)))
EQ = dict(zip([2014] + Y, (448.7, 466.8, 528.5, 659.1, 690.5, 811.4, 912.7, 1099.9, 1275.4, 1447.2, 1616.5, 1761.0)))
CFO = dict(zip(Y, (113.6, 80.3, 133.4, 121.8, 193.9, 148.8, 191.1, 126.8, 154.8, 253.7, 210.8)))
CAPEX = dict(zip(Y, (5.1, 7.3, 29.8, 25.4, 30.1, 28.0, 43.2, 42.5, 59.8, 42.6, 56.5)))
DEALS = dict(zip(Y, (0, 96.0 + 33.4, 0, 0, 0, .1, .4, 4.7, 66.6, 0, 10.0)))                    # patents and Adesis
INT = dict(zip(Y, (.8, 2.1, 3.3, 7.7, 10.8, 5.1, .5, 7.8, 28.2, 40.7, 39.7)))
SBC = dict(zip(Y, (10.5, 13.1, 14.9, 16.8, 17.7, 28.3, 36.3, 29.9, 24.1, 30.0, 28.2)))
CATCH = {2018: 3.7, 2019: 1.6, 2020: 17.2, 2021: 13.9, 2022: 30.3, 2023: 10.6, 2024: 10.8, 2025: 14.1}
DIV = dict(zip(Y, (0, 0, 5.7, 11.3, 18.9, 28.4, 37.9, 57.0, 66.7, 76.2, 85.5)))
BB = {2018: .5, 2019: .6, 2025: 34.1}
M9 = dict(rev=454.8, op=150.1, ni=164.3, cfo=234.1, capex=17.5, deals=40.0, intr=25.4, sbc=18.9, catch=6.5, div=69.4, bb=192.9, other=30.0)
M9_25 = dict(rev=477.7, op=181.3, catch=3.9)

print("year  op margin  catch-up as % of op profit  ROE start equity  interest / pre-tax (op+int)")
for y in Y:
    print(f"  {y}: {OP[y]/REV[y]:6.1%}  {CATCH.get(y,0)/OP[y]:6.1%}  {NI[y]/EQ[y-1]:6.1%}  {INT[y]/(OP[y]+INT[y]):6.1%}")
print(f"average ROE 2016-25 {sum(NI[y]/EQ[y-1] for y in range(2016,2026))/10:.1%}, 2016-20 {sum(NI[y]/EQ[y-1] for y in range(2016,2021))/5:.1%}, 2021-25 {sum(NI[y]/EQ[y-1] for y in range(2021,2026))/5:.1%}")
ttm = {k: d25 - M9_25[k] + M9[k] for k, d25 in (("rev", REV[2025]), ("op", OP[2025]), ("catch", CATCH[2025]))}
print(f"last 12 months to Sep 2026: revenue {ttm['rev']:.1f}, op profit {ttm['op']:.1f}, catch-ups {ttm['catch']:.1f}, op profit without them {ttm['op']-ttm['catch']:.1f}")
print(f"op profit 2023-25 average {sum(OP[y] for y in (2023,2024,2025))/3:.1f}, without catch-ups {sum(OP[y]-CATCH[y] for y in (2023,2024,2025))/3:.1f}; catch-ups 2020-25 average {sum(CATCH[y] for y in range(2020,2026))/6:.1f}")
print(f"revenue growth a year 2015-21 {(REV[2021]/REV[2015])**(1/6)-1:.1%}, 2021 to last 12 months {(ttm['rev']/REV[2021])**(1/4.75)-1:.1%}; material sales 2021 318.6 to {353.0-257.4+229.6:.1f}")

# ---- cash the owners really got
def cash(ys, m9=False, tax=.19):
    c = sum(CFO[y]-CAPEX[y]-DEALS[y] for y in ys); i = sum(INT[y] for y in ys); s = sum(SBC[y] for y in ys); o = sum(OP[y] for y in ys); n = len(ys)
    if m9: c += M9["cfo"]-M9["capex"]-M9["deals"]; i += M9["intr"]; s += M9["sbc"]; o += M9["op"]; n += .75
    left = c - i*(1-tax) - s
    return c, left, o*(1-tax), n
for name, ys, m in (("2016-25", range(2016,2026), False), ("2021 to Sep 2026", range(2021,2026), True)):
    c, left, o, n = cash(ys, m)
    print(f"{name}: cash after capex and patents {c:.0f}; less interest after tax and stock pay {left:.0f} = {left/n:.0f} a year; operating profit after tax {o:.0f}; ratio {left/o:.0%}")
print(f"  where it went since end 2020: prepaid money used up {162.3-38.1:.0f}, booked before billing {103.6-10.4:.0f}, inventory {236.9-91.6:.0f}")

# ---- kept money
def kept(a, b, na=None):
    k = sum(NI[y]-DIV[y]-BB.get(y,0) for y in range(a,b)); return k, (NI[b]-(na or NI[a]))/k
print(f"kept 2015-24 {kept(2015,2025)[0]:.0f}: extra profit per $1 {kept(2015,2025,44.8)[1]:.3f} (2015 without the write-down)")
k = kept(2015,2025)[0]; print(f"  operating profit only, after 19% tax: {(OP[2025]-65.3)*.81/k:.3f}")
k = kept(2021,2025)[0]; print(f"kept 2021-24 {k:.0f}: net income {kept(2021,2025)[1]:.3f}; operating only {(OP[2025]-OP[2021])*.81/k:.3f}")
bb, sh = 34.1+192.9, .291210+2.127217
print(f"buybacks Q4 2025 to Sep 2026: {bb:.0f} for {sh:.2f}M shares = ${bb/sh:.2f} each, {bb/sh/PRICE-1:.0%} above ${PRICE}")
print(f"dividends 2017 to Sep 2026 {sum(DIV.values())+M9['div']:.0f}")

# ---- normal owner cash, before interest
def owner_cash(op=205, tax=.195, wc=10): return op*(1-tax) - wc
print(f"owner cash base {owner_cash():.1f}; last 12 months as reported {owner_cash(ttm['op']):.1f}; 2025 {owner_cash(OP[2025]):.1f}")
# ---- free cash
def net_cash(start=.5): return 828.0 - 57.4*.8 - 60 - 20 + 73.0*start
print(f"free cash {net_cash():.1f} = 828.0 - pension after tax {57.4*.8:.1f} - running cash 60 - October buyback 20 + half of start-ups {73*.5:.1f}; ${net_cash()/SHARES:.2f} a share")
OC, NC = owner_cash(), net_cash()
def worth(want, oc=OC, g=.035, mult=12, pay=.85, cash=NC, n=5, sh=SHARES):
    """Highest price per share that earns `want` a year."""
    return (sum(oc*(1+g)**t*pay/(1+want)**t for t in range(1,n+1)) + oc*(1+g)**n*mult/(1+want)**n + cash)/sh
def dcf(oc=OC, g1=.035, g2=.03, gt=.02, r=.10, cash=NC, sh=SHARES):
    o, v = oc, 0
    for t in range(1,11): o *= 1+(g1 if t<=5 else g2); v += o/(1+r)**t
    return (v + o*(1+gt)/(r-gt)/(1+r)**10 + cash)/sh
def ret(price=PRICE, **k):
    lo, hi = -.9, 3.
    for _ in range(200):
        m = (lo+hi)/2; lo, hi = (m, hi) if worth(m, **k) > price else (lo, m)
    return m
CASES = {"weak": (dict(oc=owner_cash(150,.20,15), g=0., mult=8, cash=net_cash(0)), dict(g1=0., g2=0., gt=0.)), "base": ({}, {}),
         "good": (dict(oc=owner_cash(235,.185,5), g=.08, mult=16, cash=net_cash(1)), dict(g1=.08, g2=.05, gt=.03))}
for n, (k, d) in CASES.items():
    v = dcf(oc=k.get("oc", OC), cash=k.get("cash", NC), **d)
    print(f"{n}: owner cash {k.get('oc', OC):.0f}; value ${v:.2f}, less 35% ${v*.65:.2f}; 20%/yr ${worth(.20, **k):.2f}; return at ${PRICE} {ret(**k):.1%}")
EV = PRICE*SHARES - NC
print(f"price / owner cash {EV/OC:.1f}x; market value {PRICE*SHARES:,.0f}; P/E on last 12 months; book ${1665.5/45.28:.2f}, price/book {PRICE/(1665.5/45.28):.2f}")
buy = min(dcf()*.65, worth(.2)); print(f"BUY ${buy:.2f}; price is {PRICE/buy-1:.0%} above; at the buy price the multiple is {(buy*SHARES-NC)/OC:.1f}x and the return {ret(buy):.1%}")
for op in (150, 175, 190, 205, 217, 235, 250): print(f"  op profit {op}: value less 35% ${dcf(oc=owner_cash(op))*.65:.2f}, 20% ${worth(.2, oc=owner_cash(op)):.2f}, return {ret(oc=owner_cash(op)):.1%}")
for g in (0, .035, .05, .08): print(f"  growth {g:.1%}: value less 35% ${dcf(g1=g)*.65:.2f}, 20% ${worth(.2, g=g):.2f}, return {ret(g=g):.1%}")
for m in (8, 10, 12, 15, 18): print(f"  sold at {m}x: 20% ${worth(.2, mult=m):.2f}, return {ret(mult=m):.1%}")
sam = .46*ttm["rev"]; cut = .10*sam
print(f"Samsung about {sam:.0f} a year; 10% lower price = {cut:.0f} less profit ({cut/205:.0%}); buy price ${min(dcf(oc=owner_cash(205-cut))*.65, worth(.2, oc=owner_cash(205-cut))):.2f}")
# ---- from the old price (value less margin of safety)
S = [("old study", dict(oc=185, g1=.05, g2=.04, gt=.03, cash=853.1, sh=45.8), .70),
     ("share count 45.5", dict(oc=185, g1=.05, g2=.04, gt=.03, cash=853.1), .70),
     ("free cash", dict(oc=185, g1=.05, g2=.04, gt=.03), .70),
     ("normal profit 205, tax 19.5%", dict(oc=205*.805, g1=.05, g2=.04, gt=.03), .70),
     ("money tied up", dict(g1=.05, g2=.04, gt=.03), .70),
     ("growth 3.5/3/2", {}, .70), ("margin of safety 35%", {}, .65)]
last = None
for n, k, f in S:
    v = dcf(**k)*f; print(f"  {n}: ${v:.2f}" + ("" if last is None else f" ({v-last:+.2f})")); last = v
k = dict(oc=owner_cash(250,.185,0), g=.07, mult=17, cash=net_cash(1))
print(f"against us: owner cash {k['oc']:.0f}, return {ret(**k):.1%}")
print("Summer Sprout: p-dopant", round(26.0727*5.7796,1), "M yuan; red and green", round(365.8*.9745-26.0727*5.7796,1), "M yuan, about $", round((365.8*.9745-26.0727*5.7796)/7.15,1), "M")
