"""UFPI ten-year figures and the sums quoted in research.md. USD millions unless noted.
Source: 10-K FY2016-FY2025 cash flow statements, selected data and segment notes (sec.gov); 10-Q and release Q3 2026."""
Y   = [2016,2017,2018,2019,2020,2021,2022,2023,2024,2025]
SALES=[3240.5,3941.2,4489.2,4416.0,5154.0,8636.1,9626.7,7218.4,6652.3,6320.3]
OP  = [164.4,181.5,207.3,244.9,345.8,737.6,950.2,646.5,492.2,363.9]
NI  = [101.2,119.5,148.6,179.7,246.8,535.6,692.7,514.3,414.6,294.8]
CFO = [172.5,136.6,116.7,349.3,336.5,512.5,831.6,959.9,642.6,545.7]
SBC = [2.3,3.8,3.6,4.0,4.0,11.2,28.2,34.9,38.2,37.8]
CAPEX=[53.8,71.1,95.9,84.9,89.2,151.2,174.1,180.4,232.3,269.4]
SOLD =[3.1,2.9,38.4,1.8,2.9,30.0,3.8,3.3,11.5,31.5]
DEP = [40.8,48.5,54.9,60.5,64.0,84.2,94.1,110.6,124.6,138.4]
AMO = [2.8,4.9,6.4,6.3,8.7,13.9,19.5,21.3,23.5,22.7]
ACQ = [173.8,60.6,54.0,39.1,65.3,476.0,180.2,52.4,29.8,17.6]   # 2016 includes $92.8M of idX debt repaid
DIV = [17.7,19.6,22.1,24.5,30.7,40.2,58.9,68.2,80.8,82.4]
BUY = [0,13.0,24.6,0,29.2,0,95.8,82.1,159.0,442.6]              # repurchases plus shares withheld for staff taxes
NCI = [3.3,4.0,3.1,2.2,0.9,6.8,12.0,7.4,11.8,3.0]
UNITS=[11.2,14.9,6.0,6.3,6.0,28.0,2.0,-9.0,-1.0,-3.0]           # total unit change %, company tables
ORG  =[None,None,3.0,4.8,5.0,4.0,-1.0,-10.0,-1.0,-3.0]          # without purchased companies
s=sum
def cum(x):
    p=1
    for v in x: p*=1+v/100
    return p
if __name__=="__main__":
    print("margin",[round(100*o/v,1) for o,v in zip(OP,SALES)])
    units=cum(UNITS); tot=SALES[-1]/2887.1
    print("sales x",round(tot,2),"units x",round(units,2),"price/mix x",round(tot/units,2))
    print("2019-25: sales x",round(SALES[-1]/SALES[3],2),"units x",round(cum(UNITS[4:]),2),"organic x",round(cum(ORG[4:]),3), "organic 2018-25", round(cum(ORG[2:]),3))
    idx={2019:100.0}; u=100
    for y,d in zip(Y[4:],UNITS[4:]): u*=1+d/100; idx[y]=u
    idx['TTM']=u*1.01
    gp={2019:685.5,2020:800.3,2021:1407.0,2022:1789.5,2023:1418.9,2024:1226.7,2025:1060.2,'TTM':987.6}
    op=dict(zip(Y,OP)); op['TTM']=296.7
    for k,v in idx.items(): print(k,round(v,1),"GP/unit",round(gp[k]/v*100/685.5*100/1,0),"OP/unit",round(op[k]/v*100/244.9*100,0))
    tot=lambda x: round(s(x),1)
    print("CFO",tot(CFO),"SBC",tot(SBC),"capex",tot(CAPEX),"sold",tot(SOLD),"dep",tot(DEP),"amort",tot(AMO),"acq",tot(ACQ),"div",tot(DIV),"buy",tot(BUY),"nci",tot(NCI),"NI",tot(NI))
    f=[c-b-x+z-n for c,b,x,z,n in zip(CFO,SBC,CAPEX,SOLD,NCI)]
    g=[a-b for a,b in zip(f,ACQ)]
    print("FCF after stock pay",[round(x) for x in f],round(s(f)/10)); print("after acquisitions",[round(x) for x in g],round(s(g)/10))
    ex=[i for i,y in enumerate(Y) if y not in(2021,2022,2023)]
    print("ex 2021-23 avg",round(s(f[i] for i in ex)/len(ex)),round(s(g[i] for i in ex)/len(ex)), "2024-25 avg",round((f[8]+f[9])/2),round((g[8]+g[9])/2))
    ret=s(NI)-s(DIV)-s(BUY); print("kept",round(ret),"gain",round(NI[-1]-80.6,1),round((NI[-1]-80.6)/ret,3),"TTM",round((231.6-80.6)/ret,3))
    r2=s(NI[4:])-s(DIV[4:])-s(BUY[4:]); print("2020-25 kept",round(r2),"gain vs 2019",round(NI[-1]-179.7,1),round((NI[-1]-179.7)/r2,3),"ttm",round((231.6-179.7)/r2,3))
    inv=s(ACQ[4:])+123.1; gc=s(CAPEX[4:])-s(DEP[4:])+122.7-113.2
    print("since 2019: acquisitions",round(inv),"capex over depreciation",round(gc),"sum",round(inv+gc)); 
    for n,o in(("TTM",296.7),("2025",363.9),("normal",350)): print(n,round(o-244.9),round((o-244.9)/(inv+gc),3))
    eq=[766.4,860.5,974.0,1088.7,1257.7,1483.2,2016.2,None]
    print("ACQ avg",round(s(ACQ)/10),"ex 2021",round((s(ACQ)-476)/9))
    m=[o/v for o,v in zip(OP,SALES)]; norm=[m[i] for i in(0,1,2,3,4,8,9)]+[296.7/6406.9]
    print("avg margin without 2021-23",round(100*s(norm)/len(norm),2), round(s(norm)/len(norm)*6407))
