"""INVA run-off model, 2026-12-24. Run: python3 data/runoff_model.py. USD millions, assumptions in C are ours (research.md section 7)."""
TAX=.22;SH0=72.5
C=dict(
weak=dict(roy=[175,140,115,85,30,10,0,0],us=[165,180,190,200,205],g=.03,x=6,arm=50,syn=40,oth=20,isp=28,deal=150,bb=90),
base=dict(roy=[202,186,174,160,110,50,20,0],us=[180,210,235,255,275],g=.035,x=8,arm=130,syn=63,oth=27,isp=30,deal=85,bb=90),
good=dict(roy=[218,210,205,200,190,100,40,0],us=[195,245,295,340,380],g=.05,x=10,arm=230,syn=120,oth=45,isp=31,deal=40,bb=90))
def run(c,P,exist=None,full=False):
    r=.1;roy=c['roy']
    eb=[];sg=141;rd=21
    for u in c['us']:
        sg*=1+c['g'];rd*=1.03
        eb.append(u+35+8-.22*u-.75*35-sg-rd)
    q4=58*(1-TAX)-4
    pvr=sum(x*(1-TAX)/(1+r)**(i+.5) for i,x in enumerate(roy))
    ist=sum(e*(1-TAX)/(1+r)**(i+.5) for i,e in enumerate(eb))+max(eb[-1],0)*(1-TAX)*c['x']/(1+r)**5
    inv=c['arm']+c['syn']+c['oth']+c['isp']
    eq=pvr+ist+(581-10+q4)-261-61+inv-c['deal']
    iv=eq/SH0
    def endps(P):
        E=2*P
        for _ in range(200):
            cash=571+q4;sh=SH0;
            for i in range(5):
                cash=cash*1.03+(roy[i]+eb[i])*(1-TAX)-(16 if i<4 else 14)-c['deal']/5
                if i==1:cash-=0
                pr=P*(E/P)**((i+.5)/5)
                b=min(c["bb"],max(cash-261-50,0),.07*sh*pr);cash-=b;sh-=b/pr
            end=cash-261+max(eb[-1],0)*(1-TAX)*c['x']+inv+sum(x*(1-TAX)/1.1**(j+.5) for j,x in enumerate(roy[5:]))
            E2=end/sh
            if abs(E2-E)<1e-6:break
            E=max(.5*E+.5*E2,.5)
        return E,sh,cash
    lo,hi=2,40
    for _ in range(60):
        m=(lo+hi)/2
        if endps(m)[0]/m>1.2**5: lo=m
        else: hi=m
    E,sh,cash=endps(P)
    print(dict(pvroy=round(pvr+q4),ebit=[round(e) for e in eb],ist=round(ist),inv=inv,deal=c['deal'],eq=round(eq),iv=round(iv,2),m35=round(iv*.65,2),m40=round(iv*.6,2),p20=round(m,2),end=round(E,2),sh=round(sh,1),cash=round(cash),ret=round((E/P)**.2-1,3)))
    return iv,m
for k,c in C.items(): print(k);run(c,18.69)
import copy
print('sens')
for name,ch in {'stakes at full Sep mark 535':dict(arm=324,syn=126,oth=54,isp=32),'stakes zero':dict(arm=0,syn=0,oth=0,isp=30),'no deal loss':dict(deal=0),'ist zero':dict(x=0),'generic 2028':dict(roy=[202,160,120,95,60,30,10,0]),'royalties consensus':dict(roy=[218,210,205,200,190,100,40,0])}.items():
    c=copy.deepcopy(C['base']);c.update(ch);print(name);run(c,18.69)
print('=== extra')
c=copy.deepcopy(C['base']);c.update(dict(roy=C['good']['roy'],arm=263,syn=126,oth=54,isp=32,deal=0));print('company view');run(c,18.69)
print('weak at buy');run(C['weak'],9.76);run(C['good'],9.76);run(C['base'],9.76)
