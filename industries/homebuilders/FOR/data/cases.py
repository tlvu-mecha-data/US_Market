"""Forestar cases: value to an outside holder who can't force cash out. Run: python3 data/cases.py"""
SH=51.3; DEBT=800; CASH=657; RUN=250; TAX=.255   # 250 = cash the year needs: cash was 212 in Dec 2025 and 395 in June 2026, against 657 at the September peak
CAPITAL=1916+800-657+RUN
def case(name, lots, price, other, gm, sga, g, r=.10, land=0, net=None):
    rev=lots*price/1000+other; op=rev*gm-sga; oe=op*(1-TAX); cap=CAPITAL-land; roc=oe/cap
    free=oe*(1-g/roc) if g else oe
    ev=free*(1+g)/(r-g); val=(ev+land-DEBT+CASH-RUN-1)/SH
    ni=(op-50)*(1-TAX)
    print(f"{name:34s} rev {rev:5.0f} op {op:4.0f} after tax {oe:4.0f} return on capital {roc:.1%} net income {ni:4.0f} EPS {ni/SH:.2f} left after growth {free:4.0f} value {val:6.2f}")
    return val
b =case("Base, grows 2.5%",13500,.110*1000,80,.230,151,.025)
b0=case("Base, no growth",13500,110,80,.230,151,0)
w =case("Weak",11000,103,40,.205,135,0,land=300)
g =case("Good",15500,115,100,.250,165,.025)
case("Last year without one-offs, no growth",13545,111.2,129,.227,151,0)
case("Guidance 2027 (12,500 lots)",12500,111,62,.227,150,0)
def paid_out(ret=.076, years=4.5):
    """Stop buying land: finish and sell the 58,200 lots owned (4.3 years at 13,500 a year) and hand the money out as it comes in, discounted at 10%."""
    n=int(years*4); c0=c=CAPITAL; pv=0
    for i in range(1,n+1): pv+=(c0/n+c*ret/4)/1.10**(i/4); c-=c0/n
    val=(pv-DEBT+CASH-RUN-1)/SH; print(f"Land run off and cash paid out: value {val:.2f}"); return val
p=paid_out()
W=dict(weak=(w,.25),base=(b0,.45),good=(g,.20),paid=(p,.10)); fair=sum(v*k for v,k in W.values())
print(f"weighted fair value {fair:.2f}; less 40% {fair*.6:.2f}; less 30% {fair*.7:.2f}")
f2=.15*w+.35*b0+.20*g+.30*p; print(f"if a real buyback or dividend starts (paid-out case 30%): fair {f2:.2f}, less 35% {f2*.65:.2f}")
f3=.45*w+.40*b0+.10*g+.05*p; print(f"if sales keep falling (weak case 45%): fair {f3:.2f}, less 40% {f3*.6:.2f}")
for r in (.09,.11): case(f"Base, no growth, {r:.0%} discount",13500,110,80,.230,151,0,r=r)
case("Base, margin 1 point higher",13500,110,80,.240,151,0)
