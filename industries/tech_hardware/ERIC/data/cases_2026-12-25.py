"""ERIC (Ericsson) cases, 2026-12-25. SEK billions unless noted. Run: python3 cases_2026-12-25.py"""
PRICE, FX_NOW, FX_12M = 10.77, 10.508, 9.39   # ADR close Dec 24, 2026 (1 ADS = 1 B share); krona per dollar: ECB Dec 24, 2026; average Oct 2025-Sep 2026
SHARES = 3371.352 - 138.235 + 10              # million: issued, less own shares on Dec 18, 2026, plus unvested stock
Y = list(range(2015, 2026))
SALES = dict(zip(Y, (246.9, 220.3, 205.4, 210.8, 227.2, 232.4, 232.3, 271.5, 263.4, 247.9, 236.7)))   # 2016-17 restated for IFRS 15
EBIT = dict(zip(Y, (21.8, 5.2, -34.7, 1.2, 10.6, 27.8, 31.8, 27.0, -20.3, 4.3, 38.6)))
NET = dict(zip(Y, (28.3, 16.7, 10.5, 19.4, 24.8, 30.9, 37.3, 38.5, 19.4, 25.7, 29.8)))                # segment Networks EBIT
CLOUD = dict(zip(Y, (-3.4, -7.4, -31.4, -12.8, -1.7, -.8, -2.2, -1.7, -.2, -.4, 6.0)))                # Digital + Managed Services to 2019, then Cloud Software and Services
NI = dict(zip(Y, (13.5, 1.7, -35.2, -6.5, 2.2, 17.5, 22.7, 18.7, -26.4, 0.0, 28.4)))                  # to owners, first reported
EQ = dict(zip(Y, (146.5, 139.8, 96.9, 87.0, 82.6, 86.7, 108.8, 134.8, 98.7, 94.3, 109.5)))            # owners' equity at year end; 2017 restated
FCF = dict(zip(Y, (9.7, .9, 4.8, 4.3, 7.6, 22.3, 32.1, 22.2, -1.1, 40.0, 26.8)))                      # before purchases, after lease payments
DIV = dict(zip(Y, (11.3, 12.3, 3.4, 3.4, 4.5, 6.0, 6.9, 8.4, 9.1, 9.2, 9.5)))
RES = dict(zip(Y, (5.0, 7.6, 8.5, 8.0, .8, 1.3, .5, .4, 6.5, 5.0, 2.3)))
BUY = dict(zip(Y, (2.2, 1.0, .3, 1.6, 1.8, 9.7, .4, 52.0, 1.5, .4, 1.1)))
IPR = dict(zip(Y, (14.4, 10.0, 7.9, 8.0, 9.6, 10.0, 8.1, 10.4, 11.1, 14.0, 14.5)))
FX = dict(zip(Y, (8.435, 8.554, 8.543, 8.695, 9.460, 9.217, 8.581, 10.118, 10.609, 10.574, 9.806)))   # Federal Reserve yearly averages
ADJ = {2020: 30.4, 2021: 33.8, 2022: 29.5, 2023: 21.4, 2024: 27.2, 2025: 35.3, "12m": 35.3}            # EBITA before restructuring; 2025 without the 7.6 iconectiv gain
M9 = dict(sales=161.5, ebit=16.2, ni=10.8, fcf=11.2, res=5.3, div=5.0, bb=8.1)
S12 = 230.8

tot = lambda d, a=2015, b=2025: sum(d[y] for y in range(a, b+1))
print(f"2015-25: EBIT {tot(EBIT):.1f}; Networks {tot(NET):.1f}; software and services {tot(CLOUD):.1f}; everything else {tot(EBIT)-tot(NET)-tot(CLOUD):.1f}; net income {tot(NI):.1f}; patents {tot(IPR):.1f}")
print(f"  cash before purchases {tot(FCF):.1f} ({tot(FCF)/11:.1f} a year), purchases {tot(BUY):.1f}, dividends {tot(DIV):.1f}; 2020 to Sep 2026 cash {(tot(FCF,2020)+M9['fcf'])/6.75:.1f} a year, less 22.3 of working capital let go (33.7 end 2023 to 11.4 end 2025) {(tot(FCF,2020)+M9['fcf']-22.3)/6.75:.1f}")
print(f"  restructuring {tot(RES)+M9['res']:.1f} to Sep 2026 = {(tot(RES)+M9['res'])/11.75:.1f} a year; since 2019 {(tot(RES,2019)+M9['res'])/7.75:.1f} a year")
print(f"  sales in dollars {SALES[2015]/FX[2015]:.1f}B in 2015, {SALES[2025]/FX[2025]:.1f}B in 2025, {S12/FX_12M:.1f}B last 12 months")
roe = {y: NI[y]/EQ[y-1] for y in Y[1:]}
print("  ROE on start equity:", ", ".join(f"{y} {v:.1%}" for y, v in roe.items()), f"| ten-year average {sum(roe.values())/10:.1%}, 2021-25 {sum(roe[y] for y in range(2021,2026))/5:.1%}; 2025 without iconectiv {(28.4-5.7)/94.3:.1%}")
m = {y: ADJ[y]/SALES[y] for y in range(2020, 2026)}; m["12m"] = ADJ["12m"]/S12
print("  margin before restructuring:", ", ".join(f"{k} {v:.1%}" for k, v in m.items()), f"| average {sum(m.values())/7:.1%}")
print("  same profit in $B:", ", ".join(f"{y} {ADJ[y]/FX[y]:.2f}" for y in range(2020, 2026)), f"12m {ADJ['12m']/FX_12M:.2f}")
print("  net income in $B:", ", ".join(f"{y} {NI[y]/FX[y]:.2f}" for y in Y))
kept = sum(NI[y]-DIV[y] for y in range(2015, 2025)); print(f"kept 2015-24: {kept:.1f} (paid out more than it earned)")
print(f"  2020-24 kept {sum(NI[y]-DIV[y] for y in range(2020,2025)):.1f}")

# ---- normal owner cash, SEK bn at the last 12 months' exchange rate
def owner(adj=31.0, res=3.5, other=.6, tax=.27, buys=1.2, nci=.3): return (adj-res-other)*(1-tax) - buys - nci
def usd(x): return x/FX_12M      # profit turned into dollars at the rate it was earned at
# ---- free cash, SEK bn, turned at today's rate
def free(run=15.0, legal=0.0, stakes=.5): return 60.7 - 4.9 - 24.154*.103 - 14.3*.794 - run - 3.9*.73 - .8 + 3.4*stakes - legal
OC, NC = usd(owner()), free()/FX_NOW
print(f"normal: EBITA 31.0 = {31/S12:.1%} of sales; owner cash SEK {owner():.1f}B = ${OC:.2f}B; last 12 months as reported on the same sums {owner(35.3, 6.4):.1f}; seven-year margin {owner(sum(m.values())/7*S12):.1f}")
print(f"free cash SEK {free():.1f}B = ${NC:.2f}B = ${NC*1000/SHARES:.2f} a share; shares {SHARES:.1f}M; pension after tax {14.3*.794:.1f}; Q4 buyback {24.154*.103:.1f}; restructuring owed after tax {3.9*.73:.1f}")
def worth(want, oc=OC, g=.025, mult=12, pay=.9, cash=NC, n=5):
    return 1000*(sum(oc*(1+g)**t*pay/(1+want)**t for t in range(1,n+1)) + oc*(1+g)**n*mult/(1+want)**n + cash)/SHARES
def dcf(oc=OC, g1=.025, g2=.02, gt=.02, r=.10, cash=NC):
    o, v = oc, 0
    for t in range(1,11): o *= 1+(g1 if t<=5 else g2); v += o/(1+r)**t
    return 1000*(v + o*(1+gt)/(r-gt)/(1+r)**10 + cash)/SHARES
def ret(price=PRICE, **k):
    lo, hi = -.9, 3.
    for _ in range(200):
        x = (lo+hi)/2; lo, hi = (x, hi) if worth(x, **k) > price else (lo, x)
    return x
CASES = {"weak": (dict(oc=usd(owner(23, 4.5)), g=0., mult=9, cash=free(20, 8, 0)/FX_NOW), dict(g1=0., g2=.01, gt=.01)),
         "base": ({}, {}),
         "good": (dict(oc=usd(owner(39, 2.0, .6, .26)), g=.04, mult=15, cash=free(8, 0, 1)/FX_NOW), dict(g1=.04, g2=.03, gt=.025))}
for n, (k, d) in CASES.items():
    v = dcf(oc=k.get("oc", OC), cash=k.get("cash", NC), **d)
    print(f"{n}: owner cash ${k.get('oc', OC):.2f}B; free cash ${k.get('cash', NC):.2f}B; value ${v:.2f}, less 35% ${v*.65:.2f}; 20%/yr ${worth(.2, **k):.2f}; return at ${PRICE} {ret(**k):.1%}")
MV = PRICE*SHARES/1000; EV = MV - NC; now = EV/OC
print(f"market value ${MV:.1f}B = SEK {MV*FX_NOW:.0f}B; price / owner cash after cash {now:.1f}x; P/E last 12 months {PRICE*FX_NOW/(3.24+2.57):.1f}; all net income 2015-25 is {tot(NI)/(MV*FX_NOW):.0%} of market value; price/book {MV*FX_NOW/110.5:.1f}")
print(f"if today's multiple holds, return {ret(mult=now):.1%}")
buy = min(dcf()*.65, worth(.2)); print(f"BUY ${buy:.2f} (value rule {dcf()*.65:.2f}, 20% rule {worth(.2):.2f}); price {PRICE/buy-1:.0%} above; multiple there {(buy*SHARES/1000-NC)/OC:.1f}x, return {ret(buy):.1%}")
for a in (23, 27, 29, 31, 33, 35.3, 39): print(f"  EBITA {a} ({a/S12:.1%}): owner cash {owner(a):.1f}, buy ${min(dcf(oc=usd(owner(a)))*.65, worth(.2, oc=usd(owner(a)))):.2f}, return {ret(oc=usd(owner(a))):.1%}")
for x in (8, 10, 12, 15, 17): print(f"  sold at {x}x: 20% price ${worth(.2, mult=x):.2f}, return {ret(mult=x):.1%}")
for g in (0, .025, .05): print(f"  growth {g:.1%}: value ${dcf(g1=g):.2f}, return {ret(g=g):.1%}")
print(f"  all owner cash at today's rate {FX_NOW} with no lift in profit: value ${dcf(oc=owner()/FX_NOW):.2f}")
print(f"  margin of safety 40%: ${dcf()*.6:.2f}")
print(f"without patents: 13.5 a year at an 85% margin [Guess] is {13.5*.85:.1f} = {13.5*.85/31:.0%} of normal profit; a 20% cut costs {owner()-owner(31-2.7*.85/.85):.1f} of owner cash")
# ---- from the old price
S = [("old study", lambda: (dcf(oc=2.6, g1=.03, g2=.02, gt=.03, cash=(5.541+.835-1.5+5.43-4.917-.084))*SHARES/3330, worth(.2, oc=2.6, g=.03, cash=5.305)*SHARES/3330)),
     ("share count 3,243M", lambda: (dcf(oc=2.6, g1=.03, g2=.02, gt=.03, cash=5.305), worth(.2, oc=2.6, g=.03, cash=5.305))),
     ("free cash", lambda: (dcf(oc=2.6, g1=.03, g2=.02, gt=.03), worth(.2, oc=2.6, g=.03))),
     ("normal owner cash", lambda: (dcf(g1=.03, g2=.02, gt=.03), worth(.2, g=.03))),
     ("growth 2.5/2/2", lambda: (dcf(), worth(.2)))]
last = None
for n, f in S:
    v, w = f(); b = min(v*.65, w); print(f"  {n}: value {v:.2f}, buy ${b:.2f}" + ("" if last is None else f" ({b-last:+.2f})")); last = b
print(f"against us: last 12 months as normal, multiple held {ret(oc=usd(owner(35.3)), mult=now):.1%}; all of 2015-25 other EBIT by year:", {y: round(EBIT[y]-NET[y]-CLOUD[y], 1) for y in Y})
print("NI 2015-24", round(tot(NI,2015,2024),1), "dividends", round(tot(DIV,2015,2024),1), "; dividend yield", f"{3/(PRICE*FX_NOW):.1%}", "; networks+software Q3 margin", f"{(9.0+2.0)/(38.7+15.8):.1%}")
for r in (.14,): print(f"  EBITA two points lower {31-4.6:.1f}: buy ${min(dcf(oc=usd(owner(31-4.6)))*.65, worth(.2, oc=usd(owner(31-4.6)))):.2f}")
print("free cash step check: old items at 9.22 ($B): net", round(5.305,2), "; pension", round(-14.3*.794/FX_NOW,2), "running money difference", round(-(15/FX_NOW-1.5),2), "dividend+buyback", round(-7.4/FX_NOW,2))
