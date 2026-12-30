"""NEU fair value cases, 2026-12-30. USD millions. Growth pays for its own working capital. Paper pension income is left out."""
SHARES=9.18; TAX=0.225; DA=127; CAPEX=85; SALES=2769; WC=0.24; R=0.10
CLAIMS=830.1+18-22.3+20+8-130   # debt, finance leases, spare cash (77.3 less 55), rest of the AMPAC line, retiree health, a quarter of the pension surplus
CASES={ # additives, specialty, growth yrs1-5, 6-10, forever, weight
 "weak":(380,60,0.0,0.0,0.0,.25),
 "base":(460,75,0.025,0.02,0.015,.50),
 "good":(525,110,0.035,0.03,0.02,.25)}
def owner(ad,sp,g=0): 
    op=ad+sp-3-22
    return op, op*(1-TAX)+DA-CAPEX-WC*SALES*g/(1+g)
def ev(ad,sp,g1,g2,gt,r=R):
    op,b=owner(ad,sp); pv=0; f=1
    for t in range(1,11):
        g=g1 if t<=5 else g2
        prev=f; f*=1+g
        pv+=(b*f-WC*SALES*(f-prev))/(1+r)**t
    last=b*f*(1+gt)-WC*SALES*f*gt
    return pv+last/(r-gt)/(1+r)**10
if __name__=="__main__":
    print("claims",round(CLAIMS,1)); tot=0
    for k,(a,s,g1,g2,gt,w) in CASES.items():
        op,b=owner(a,s); _,b2=owner(a,s,g1); e=ev(a,s,g1,g2,gt); v=(e-CLAIMS)/SHARES; tot+=w*v
        print(k,"op",op,"OE before growth",round(b),"after",round(b2),"EV",round(e),"x",round(e/b2,1),"per share",round(v,2))
    print("weighted",round(tot,2),"buy30",round(tot*.7,2))
    for a in (426,460,490,522): print("base growth, additives",a,round((ev(a,75,.025,.02,.015)-CLAIMS)/SHARES,1))
    for g in (-.01,0,.015,.025,.035): print("g",g,round((ev(460,75,g,min(g,.02),min(g,.015))-CLAIMS)/SHARES,1))
    for r in (.08,.09,.10,.11): print("r",r,round((ev(460,75,.025,.02,.015,r)-CLAIMS)/SHARES,1))
    # implied return at 686.24, base
    lo,hi=.03,.2
    for _ in range(60):
        m=(lo+hi)/2
        if (ev(460,75,.025,.02,.015,m)-CLAIMS)/SHARES>686.24: lo=m
        else: hi=m
    print("return held forever at 686.24, base",round(lo,4))
    for a,s,g in((522,58,.02),):
        lo,hi=.03,.2
        for _ in range(60):
            m=(lo+hi)/2
            if (ev(a,s,g,g,.015,m)-CLAIMS)/SHARES>686.24: lo=m
            else: hi=m
        print("today's profit lasts",round(lo,4), round((ev(a,s,g,g,.015)-CLAIMS)/SHARES,1))
