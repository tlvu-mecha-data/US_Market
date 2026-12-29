"""G: cases for fair value. USD millions. Run: python3 data/cases_2026-12-29.py"""
R=0.10; TG=0.025; TAX=0.245
DEBT=1180+54                 # loans and notes at face, plus receivables sold to the bank
CASH=499-250                 # $250M stays in the business (staff pay, cash held abroad)
LATE=100                     # late-billed receivables coming back, less the 2025 client prepayment running off (guess)
INDIA=45                     # half of the open Indian tax demands, no reserve held (guess)
SH=169.6                     # diluted, Q3 2026
CORE0,ATS0=3870,1545         # 2026 sales: nine months plus the fourth quarter as guided
ONEOFF=15                    # closures, severance, write-offs: ~$110M in 2020-25, comes back every few years
def run(core,ats,m,leak,k=.30,ret=None,r=R,tg=TG,show=False):
    c,a=CORE0,ATS0; pv=0; prev=None
    for y in range(1,11):
        s0=c+a; c*=1+core(y); a*=1+ats(y); s=c+a
        nopat=(s*m(y)-ONEOFF)*(1-TAX)
        grow=k*max(s-s0,0)
        if ret and prev: grow=max(nopat-prev,0)/ret
        fcf=nopat-grow-leak
        pv+=fcf/(1+r)**(y-.5)
        if show: print(y,round(c),round(a),round(s),'%.1f%%'%(100*(s/s0-1)),round(s*m(y)),round(nopat),round(fcf))
        prev=nopat
    gt=tg*k*s if not ret else nopat*tg/ret
    tv=(nopat*(1+tg)-gt-leak)/(r-tg)
    ev=pv+tv/(1+r)**10*(1+r)**.5
    return (ev-DEBT+CASH+LATE-INDIA)/SH, ev
lin=lambda a,b,n:(lambda y:a+(b-a)*min(y,n)/n)
# core, ats: yearly sales growth of Core Business Services and Advanced Technology Solutions; m: operating margin after stock pay
# leak: money spent each year buying companies whose sales are already in the ATS growth, above the ~$22M of yearly write-off
#       of past purchases that already sits inside operating profit. Average spent on purchases 2015-25: ~$110M a year
C={
 'weak':(.30,dict(core=lambda y:-.08 if y<=5 else -.04,ats=lin(.18,.03,6),m=lin(.147,.115,5),leak=40,tg=.01)),
 'slow':(.25,dict(core=lambda y:-.035 if y<=5 else -.015,ats=lin(.21,.04,7),m=lin(.148,.138,5),leak=55,tg=.02)),
 'base':(.30,dict(core=lambda y:-.01 if y<=3 else .005,ats=lin(.23,.05,7),m=lambda y:.15,leak=70)),
 'good':(.15,dict(core=lambda y:.01 if y<=3 else .025,ats=lin(.26,.06,8),m=lin(.15,.165,5),leak=80)),
}
def table(**kw):
    t=0;out=[]
    for n,(w,c) in C.items():
        c={**c,**{a:b for a,b in kw.items() if a!='dm'}}
        if 'dm' in kw: m0=c['m']; c['m']=lambda y,m0=m0:m0(y)+kw['dm']
        v,ev=run(**c); v=max(v,0); t+=w*v; out.append(f'{n} {v:.1f} (EV {ev:.0f})')
    return t,' | '.join(out)
if __name__=='__main__':
    for lab,kw in [('main',{}),('growth earns 21%, purchases included',dict(ret=.21,leak=0)),('9%',dict(r=.09)),('11%',dict(r=.11)),('no charge',dict(k=0,leak=0)),('margin -1pt',dict(dm=-.01)),('growth earns 15%',dict(ret=.15,leak=0))]:
        t,o=table(**kw); print(lab,'|',o,'| weighted %.2f buy30 %.2f buy35 %.2f buy40 %.2f'%(t,t*.7,t*.65,t*.6))
    lo,hi=.05,.2
    for _ in range(50):
        mid=(lo+hi)/2
        if table(r=mid)[0]>43.37: lo=mid
        else: hi=mid
    print('rate at which weighted cases equal the price: %.3f'%mid)
    for n in C: print(n); run(**C[n][1],show=True)
