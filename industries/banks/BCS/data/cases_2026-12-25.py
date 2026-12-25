"""Bear, base and bull cases behind research.md. GBP millions; 1 ADR = 4 London shares; $1.28 a pound. Run: python3 data/cases_2026-12-25.py"""
import importlib.util,sys
fx=1.28; sh=13379; bv=63825/sh  # GBP per London share
def prof(inc,cost,imp,tax,at1=1000,nci=30): 
    p=(inc-cost-imp); return p, p*(1-tax)-at1-nci
def price(bv0,roe,keep,pb,r,n=5):
    pv=0;b=bv0
    for t in range(1,n+1):
        pv+=b*roe*(1-keep)/(1+r)**t; b*=1+roe*keep
    return pv+b*pb/(1+r)**n
def iv2(eps,g1,gt,roe,r=.10):
    g2=(g1+gt)/2; v=0;e=eps
    for t in range(1,11):
        g=g1 if t<=5 else g2; e*=1+g; v+=e*(1-g/roe)/(1+r)**t
    return v+e*(1+gt)*(1-gt/roe)/(r-gt)/(1+r)**10
def irr(bv0,roe,keep,pb,p):
    lo,hi=-.5,2
    for _ in range(100):
        m=(lo+hi)/2
        if price(bv0,roe,keep,pb,m)>p: lo=m
        else: hi=m
    return lo
B=bv*4*fx
for nm,(a,keep,pb,cur) in dict(bear=((28800,18400,3700,.25),.40,.60,.01),base=((31000,18750,2700,.23),.40,.85,.005),bull=((34000,18900,2600,.25),.40,1.10,0)).items():
    pbt,att=prof(*a); eps=att/sh; roe=att/63825; r=roe-cur; e=r*B
    iv=iv2(e,r*keep,.025 if nm!='bear' else .02,r); p20=price(B,r,keep,pb,.20)
    print(nm,'PBT',pbt,'att',round(att),'p',round(eps*100,1),'ROE',round(roe*100,1),'RoTE',round(att/54800*100,1),'$eps',round(eps*4*fx,2),'IV',round(iv,2),'MOS',round(iv*.65,2),'p20',round(p20,2),'buy',round(min(iv*.65,p20),2),'irr',round(irr(B,r,keep,pb,21.02)*100,1))
print('book',B,'pbv',21.02/B, 'p',21.02/4/fx*100)
