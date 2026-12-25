"""BCC ten-year figures and the sums quoted in research.md. USD millions unless noted.
Source: 10-K FY2015-FY2025 segment notes, selected data and cash flow statements (sec.gov); 10-Q Q3 2026. TTM = 12 months to 30 Sep 2026."""
Y    = [2015,2016,2017,2018,2019,2020,2021,2022,2023,2024,2025]
SALES= [3633.4,3911.2,4432.0,4995.3,4643.4,5474.8,7926.1,8387.3,6838.2,6724.3,6404.6]
BMDS = [2891.3,3227.2,3773.8,4287.7,4137.7,4952.0,7174.3,7643.6,6178.7,6166.5,5941.3]
BMD  = [60.8,84.4,116.8,112.5,116.2,247.5,481.1,627.1,335.8,303.4,222.2]
WPS  = [1282.1,1280.4,1373.8,1533.3,1275.2,1323.9,1970.8,2115.9,1932.6,1832.3,1613.4]
WP   = [64.2,25.9,53.6,-10.0,54.2,127.7,531.2,575.2,337.1,231.5,5.8]
WPADJ= [64.2,25.9,53.6,83.3,54.2,127.7,531.2,575.2,337.1,231.5,5.8]      # 2018 before $93.3M of closing and sale charges
NI   = [52.2,38.3,83.0,20.5,80.9,175.0,712.5,857.7,483.7,376.4,132.8]
EPS  = [1.33,0.98,2.12,0.52,2.06,4.44,17.97,21.56,12.12,9.57,3.53]
EQ   = [None,580.0,674.5,672.6,701.3,850.8,1352.6,2058.0,2195.7,2151.3,2074.9]
CFO  = [80.3,151.9,151.6,163.6,245.6,294.5,667.0,1041.2,687.5,438.3,254.1]
CAPEX= [87.5,83.6,75.5,80.0,82.7,79.4,106.5,114.1,215.4,229.6,241.4]
ACQ  = [0,215.9,0,25.5,15.7,0,0,515.2,162.8,10.2,33.4]
SOLD = [3.1,0.6,2.2,16.2,4.3,0.7,0.9,3.9,2.7,2.0,11.6]
SBC  = [5.8,8.2,9.7,8.8,8.0,7.8,7.9,11.9,15.4,15.5,12.1]
DA   = [57.2,74.9,82.3,148.9,82.4,97.1,82.5,103.9,135.4,147.4,161.8]
DIV  = [0,0,2.7,50.6,54.0,79.2,213.7,159.6,346.5,228.8,34.6]
BUY  = [23.7,10.3,0,4.9,0,0,0,0,6.4,194.9,183.1]
TAXW = [1.2,0.4,2.9,5.1,3.6,3.3,2.7,3.9,5.9,11.1,5.9]
TTM  = dict(sales=6592.3, bmds=6119.0, bmd=195.8, wps=1672.9, wp=36.4, op=183.6, ni=120.3)
# volumes: LVL million cubic feet, I-joists million feet, plywood billion sq ft x1000; prices $
LVL=[13.1,16.3,17.3,17.7,17.9,17.3,18.2,17.6,17.4,19.4,18.9]; IJ=[201,226,235,237,227,241,290,229,220,234,215]; PLY=[1635,1507,1458,1423,1337,1253,1259,1319,1599,1517,1460]
PL=[16.44,16.59,16.79,18.11,18.66,18.26,21.73,30.56,30.01,27.87,24.90]; PI=[1107,1114,1121,1218,1270,1244,1514,2178,2088,1949,1755]; PP=[291,272,312,351,266,347,606,523,372,355,334]
s=sum
if __name__=="__main__":
    B=[2021,2022,2023]; ex=[i for i,y in enumerate(Y) if y not in B]; ten=range(1,11); ex10=[i for i in ten if Y[i] not in B]
    mb=[100*a/b for a,b in zip(BMD,BMDS)]; mw=[100*a/b for a,b in zip(WPADJ,WPS)]
    print("BMD margin",[round(x,1) for x in mb],"WP adj",[round(x,1) for x in mw],"TTM",round(100*TTM['bmd']/TTM['bmds'],1),round(100*TTM['wp']/TTM['wps'],1))
    for nm,m,t in(("BMD",mb,3.2),("WP",mw,2.2)):
        print(nm,"avg ex boom 2015-25",round(s(m[i] for i in ex)/len(ex),2),"incl TTM",round((s(m[i] for i in ex)+t)/(len(ex)+1),2),"2015-19",round(s(m[:5])/5,2),"2019,20,24,25,TTM",round((m[4]+m[5]+m[9]+m[10]+t)/5,2), "median all",sorted(m)[len(m)//2])
    print("ROE",[(Y[i],round(100*NI[i]/EQ[i-1],1)) for i in range(2,11)],"TTM",round(100*TTM['ni']/2140,1))
    f=[c-b-x+z-w for c,b,x,z,w in zip(CFO,SBC,CAPEX,SOLD,[0]*11)]; g=[a-b for a,b in zip(f,ACQ)]
    print("FCF",[round(x) for x in f]); print("after deals",[round(x) for x in g])
    T=lambda v,idx: round(s(v[i] for i in idx),1)
    for n,v in dict(NI=NI,CFO=CFO,SBC=SBC,CAPEX=CAPEX,DA=DA,SOLD=SOLD,ACQ=ACQ,DIV=DIV,BUY=BUY,TAXW=TAXW,FCF=f,AFTER=g).items(): print(n,"2016-25",T(v,ten),"ex boom avg",round(T(v,ex10)/7,1))
    ret=s(NI[1:])-s(DIV[1:])-s(BUY[1:]); print("kept 2016-25",round(ret,1),"gain vs 2015",round(NI[-1]-NI[0],1),round((NI[-1]-NI[0])/ret,3),"ttm",round((TTM['ni']-52.2)/ret,3),"normal 171",round((171-52.2)/ret,3), "2019 to normal", round((171-80.9)/(s(NI[5:])-s(DIV[5:])-s(BUY[5:])),3))
    inv=s(ACQ[7:])+s(CAPEX[7:])-s(DA[7:]); print("2022-25 deals",round(s(ACQ[7:])),"capex over D&A",round(s(CAPEX[7:])-s(DA[7:])),inv)
    r=lambda a: round(100*(a[-1]/a[0]-1)); q=lambda a: round(100*(a[-1]/a[4]-1)); print("2015-25 LVL",r(LVL),"IJ",r(IJ),"PLY",r(PLY),"prices",r(PL),r(PI),r(PP)); print("2019-25",q(LVL),q(IJ),q(PLY),q(PL),q(PI),q(PP))
    ewp=lambda i: LVL[i]*PL[i]+IJ[i]*PI[i]/1000
    print("EWP sales",[round(ewp(i)) for i in range(11)],"ply",[round(PLY[i]*PP[i]/1000) for i in range(11)])
