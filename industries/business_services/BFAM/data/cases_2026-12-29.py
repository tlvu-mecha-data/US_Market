"""BFAM: cases for fair value. USD millions. Run: python3 data/cases_2026-12-29.py"""
R=0.10; TG=0.025; TAX=0.28
DEBT=1366; CASH=119-60       # loans at face; $60M of cash kept in the business
CLAIMS=20                    # UK and US abuse claims beyond the reserve, after tax, taken off in every case (guess)
SH=48.2                      # 47.93M shares on Oct 22, 2026 plus ~0.3M dilution
FS0,BU0,ED0=2125,823,125     # 2026 sales (company forecast)
def run(fsg,fsm,bug,bum,edm,oneoff,leak,ausexit,claims,kfs=.30,kbu=.25,ret=None,r=R,tg=TG,show=False):
    fs,bu,ed=FS0,BU0,ED0; pv=0; prev=None
    for y in range(1,11):
        f0,b0=fs,bu
        fs*=1+fsg(y); bu*=1+bug(y); ed*=1.02
        ebit=fs*fsm(y)+bu*bum(y)+ed*edm-oneoff
        nopat=ebit*(1-TAX)
        grow=kfs*max(fs-f0,0)+kbu*max(bu-b0,0)
        if ret and prev: grow=max(nopat-prev,0)/ret
        fcf=nopat-grow-leak
        pv+=fcf/(1+r)**(y-.5)
        if show: print(y,round(fs),round(bu),round(ebit),round(nopat),round(fcf))
        prev=nopat
    gt=(tg*(kfs*fs+kbu*bu)) if not ret else nopat*tg/ret
    tv=(nopat*(1+tg)-gt-leak)/(r-tg)
    ev=pv+tv/(1+r)**10*(1+r)**.5
    return (ev-ausexit-claims-CLAIMS-DEBT+CASH)/SH, ev
lin=lambda a,b,n:(lambda y:a+(b-a)*min(y,n)/n)
# fsg, bug: sales growth of centers and back-up care; fsm, bum: margins; oneoff: closures, write-offs, extra insurance each year;
# leak: money spent each year buying centers that adds no profit; ausexit: cost of leaving Australia; claims: extra abuse claims and fines
C={
 'weak':(.25,dict(fsg=lambda y:-.02 if y<4 else .015,fsm=lin(.038,.033,3),bug=lin(.08,.03,6),bum=lin(.285,.24,5),edm=.18,oneoff=30,leak=20,ausexit=80,claims=60)),
 'slow':(.30,dict(fsg=lambda y:.0 if y<3 else .02,fsm=lin(.043,.056,5),bug=lin(.095,.035,7),bum=lin(.29,.27,5),edm=.20,oneoff=28,leak=30,ausexit=60,claims=20)),
 'base':(.30,dict(fsg=lambda y:.005 if y<3 else .025,fsm=lin(.044,.07,6),bug=lin(.11,.04,8),bum=lin(.29,.28,5),edm=.21,oneoff=25,leak=30,ausexit=50,claims=10)),
 'good':(.15,dict(fsg=lambda y:.02 if y<3 else .035,fsm=lin(.05,.09,7),bug=lin(.125,.05,9),bum=lambda y:.30,edm=.22,oneoff=20,leak=30,ausexit=30,claims=0)),
}
if __name__=='__main__':
    for lab,kw in [('main',{}),('growth earns 14%',dict(ret=.14)),('9%',dict(r=.09)),('11%',dict(r=.11)),('no charge',dict(kfs=0,kbu=0))]:
        t=0;out=[]
        for k,(w,c) in C.items():
            v,ev=run(**c,**kw); v=max(v,0); t+=w*v; out.append(f'{k} {v:.1f} (EV {ev:.0f})')
        print(lab,' | '.join(out),'| weighted %.2f  buy30 %.2f buy35 %.2f buy40 %.2f'%(t,t*.7,t*.65,t*.6))
    run(**C['base'][1],show=True)
