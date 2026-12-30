"""DORM fair value cases, 2026-12-30. USD millions. All inputs [Inference] unless noted in research.md.
Profit is taxed operating profit BEFORE acquired-intangible amortization and AFTER stock pay and the cost of
selling customer bills to banks. Every dollar of added sales is charged CAP dollars of the company's own money."""
R=0.10; TAX=0.24; CAP=0.50; S0=2183; NETDEBT=450-167; TAXSHIELD=30; SH=29.7
def value(g1,g5,g10,m,gt=0.03,r=R,cap=CAP,m0=0.157,s0=S0):
    s=s0; pv=0; 
    for y in range(1,11):
        g=g1 if y==1 else (g5 if y<=5 else g10)
        ns=s*(1+g); mm=m0+(m-m0)*min(1,y/3)
        f=ns*mm*(1-TAX)-(ns-s)*cap
        pv+=f/(1+r)**y; s=ns
    f=s*(1+gt)*m*(1-TAX)-s*gt*cap
    return pv+f/(r-gt)/(1+r)**10
cases={'bad: price pressure and dearer bill sales':(0.15,0.00,0.02,0.02,0.115,0.02),
       'weak: margins slip back half way':(0.25,0.01,0.03,0.03,0.135,0.025),
       'base: 2027 as the company guides':(0.40,0.02,0.05,0.04,0.155,0.03),
       'good: new parts and trucks pay off':(0.20,0.03,0.07,0.05,0.170,0.03)}
def run(r=R,cap=CAP,show=True):
    t=0
    for n,(p,a,b,c,m,gt) in cases.items():
        ev=value(a,b,c,m,gt,r,cap); v=(ev-NETDEBT+TAXSHIELD)/SH; t+=p*v
        if show: print(f'{n:45s} weight {p:.0%} EV {ev:6.0f} per share {v:6.1f}')
    return t
if __name__=='__main__':
    w=run(); print('weighted',round(w,2),'less 30%',round(w*.7,2))
    for r in (.08,.09,.10,.11,.12): print('rate',r,round(run(r,show=False),1))
    for c in (.35,.5,.65,1.0): print('own money per $ of sales',c,round(run(cap=c,show=False),1))
    for m in (.12,.135,.145,.155,.165,.175,.185): print('base growth, margin',m,round((value(.02,.05,.04,m)-NETDEBT+TAXSHIELD)/SH,1))
    price=132.35
    for n,(p,a,b,c,m,gt) in cases.items():
        lo,hi=.03,.25
        for _ in range(60):
            mid=(lo+hi)/2
            if gt>=mid-.001 or (value(a,b,c,m,gt,mid)-NETDEBT+TAXSHIELD)/SH>price: lo=mid
            else: hi=mid
        print('return at price',n,round(lo,4))
