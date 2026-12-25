"""M/I Homes (MHO) ten-year figures and the sums quoted in research.md. USD millions unless noted.
Source: 10-K FY2015-FY2025, 10-Q Q3 2026, and 10-K FY2006/2008/2010/2012 for the slump (sec.gov)."""
Y    = [2015,2016,2017,2018,2019,2020,2021,2022,2023,2024,2025]
HOMES= [3883,4482,5089,5778,6296,7709,8638,8366,8112,9055,8921]
REV  = [1418.4,1691.3,1962.0,2286.3,2500.3,3046.1,3745.9,4131.4,4033.5,4504.7,4417.8]
HBGM = [19.1,17.6,18.1,17.6,17.9,20.0,22.1,23.6,23.5,24.7,20.8]     # home building gross margin %, after write-offs (2015 includes land sales; 2025 too)
OPI  = [111.8,108.7,138.7,163.2,187.1,319.3,518.3,637.5,587.2,706.1,506.6]   # operating income as reported (all segments, 2021 before the debt cost)
PRE  = [86.9,91.8,120.3,141.3,166.0,310.0,509.1,635.2,607.3,733.6,526.6]
NI   = [51.8,56.6,72.1,107.7,127.6,239.9,396.9,490.7,465.4,563.7,402.9]
PREF = [4.9,4.9,6.0,0,0,0,0,0,0,0,0]                                  # preferred dividends, 2017 with $2.3M redemption cost
CFO  = [-82.2,34.2,-53.2,-2.6,65.6,168.3,-16.8,184.1,552.1,179.7,137.3]
CAPEX= [3.7,13.1,8.8,8.1,4.5,11.7,25.3,9.3,5.8,8.4,9.6]
JV   = [18.2,21.7,12.1,31.9,30.2,28.5,51.6,20.1,23.6,54.1,59.2]        # cash put into land joint ventures (2025: 54.1 + the 5.1 rise named in the 10-K)
ACQ  = [24.0,0,0,101.0,0,0,0,0,0,0,0]
SBC  = [3.9,5.3,6.0,6.0,5.8,7.1,8.6,8.8,11.4,14.6,17.0]
WHSE = [123.6,152.9,168.2,153.2,136.9,None,None,None,166.0,286.2,276.9] # mortgage bank lines at year end
BUY  = [0,0,0,25.7,5.2,1.9,51.5,55.3,65.3,177.0,202.0]
BSH  = [0,0,0,1.069,.201,.080,.8425,1.2,.726,1.235,1.6]
EQ   = [548.4,606.0,747.3,855.3,1003.5,1258.7,1624.2,2070.7,2516.9,2939.7,3166.2] # common equity (2015-16 without $48.2M preferred)
SH   = [24.649,24.677,27.857,27.516,28.386,28.814,28.500,27.440,27.761,27.063,25.763]
LBUY = [232.7,227.6,328.2,330.5,332.1,415.0,630.1,341.1,343.5,472.9,523.7]
LDEV = [205.1,180.2,200.7,221.9,268.3,318.3,421.8,496.2,512.1,646.0,645.6]
OWN  = [11399,10355,11622,14063,14666,16799,24593,25004,24374,23836,25652]
OPT  = [11023,12709,16909,14660,18593,22710,19364,17049,21286,28320,24329]
OPTV = [513.2,556.2,715.7,636.4,685.0,799.7,816.1,803.5,1100,1400,1600]  # price of lots under contract
SPEC = [872,996,1134,1443,1459,1131,1266,1827,2023,2502,2779]
PX   = [21.92,25.18,34.40,21.02,39.35,44.29,62.18,46.18,137.74,132.95,127.95]  # year-end price, Webull
EPS  = [1.68,1.84,2.26,3.70,4.48,8.23,13.28,17.24,16.21,19.71,14.74]
Q9_26= dict(rev=3060.0,op=270.6,pre=280.6,ni=213.5,homes=6361,hbgm=.191*2963.7,hbrev=2963.7,fs_int=7.8,cos_int=22.6)
Q9_25= dict(rev=3270.5,op=431.9,pre=446.0,ni=339.0,homes=6620,hbgm=.191*2963.7+145.6,hbrev=3172.9,fs_int=9.1,cos_int=22.8)
def ttm(fy,k): return fy-Q9_25[k]+Q9_26[k]
s=sum
if __name__=="__main__":
    r,o,p,n,h=ttm(REV[-1],'rev'),ttm(OPI[-1],'op'),ttm(PRE[-1],'pre'),ttm(NI[-1],'ni'),ttm(HOMES[-1],'homes')
    g=ttm(4292.3-3400.6,'hbgm'); hr=ttm(4292.3,'hbrev')
    print("TTM rev %.1f op %.1f (%.1f%%) pre %.1f ni %.1f homes %d HB GM %.1f%%"%(r,o,100*o/r,p,n,h,100*g/hr))
    print("op margin %",[round(100*a/b,1) for a,b in zip(OPI,REV)])
    print("pretax per home $k",[round(1000*a/b,1) for a,b in zip(PRE,HOMES)],"TTM",round(1000*p/h,1),"Q3",round(1000*86.9/2241,1))
    ex=[0,1,2,3,4,5,10]; m=[OPI[i]/REV[i] for i in ex]+[o/r]; print("avg op margin without 2021-24 %.2f%%"%(100*s(m)/len(m)))
    gm=[HBGM[i] for i in ex]+[100*g/hr]; print("avg HB GM without 2021-24 %.1f"%(s(gm)/len(gm)))
    print("ROE start equity",[None]+[round(100*(NI[i]-PREF[i])/EQ[i-1],1) for i in range(1,11)],"TTM on Sep-25 equity ~3,170:",round(100*n/3140,1))
    print("BVPS",[round(a/b,2) for a,b in zip(EQ,SH)],"now",round(3252.6/25.031,2),"tangible",round((3252.6-16.4)/25.031,2))
    print("P/B",[round(x*b/a,2) for x,a,b in zip(PX,EQ,SH)],"now",round(115.21*25.031/3252.6,2)); print("P/E",[round(x/e,1) for x,e in zip(PX,EPS)])
    kept=s(NI[1:])-s(PREF[1:])-s(BUY[1:]); base=NI[0]-PREF[0]
    print("kept 16-25",round(kept),"to 2025",round((NI[-1]-base)/kept,3),"to TTM",round((n-base)/(kept+213.5-150.2),3),"to normal 302",round((302-base)/(kept+213.5-150.2),3))
    w=276.9-123.6; free=s(CFO[1:])-s(CAPEX[1:])-s(JV[1:])-s(ACQ[1:])+w
    print("10y: NI",round(s(NI[1:])),"CFO",round(s(CFO[1:])),"capex",round(s(CAPEX[1:])),"JV",round(s(JV[1:])),"acq",101,"warehouse",round(w),"=> owner cash",round(free),"share",round(free/s(NI[1:]),2))
    f2=s(CFO[-2:])-s(CAPEX[-2:])-s(JV[-2:]); print("2024-25 owner cash before mortgage-line change",round(f2),"NI",round(s(NI[-2:])))
    print("buybacks",round(s(BUY)+150.2),"sh",round(s(BSH)+1.076,2),"avg",round((s(BUY)+150.2)/(s(BSH)+1.076),1),"since 2022",round(s(BUY[7:])+150.2,1),round((s(BUY[7:])+150.2)/(s(BSH[7:])+1.076),1))
    print("option price per lot $k",[round(1000*a/b,1) for a,b in zip(OPTV,OPT)],"now",round(1740000/25509,1))
    print("land spend per home delivered $k",[round(1000*(a+b)/c) for a,b,c in zip(LBUY,LDEV,HOMES)])
    print("incentives per home $k 2024",round(131.3e3/9055,1),"2025",round(200e3/8921,1),"9M26",round(189.1e3/6361,1),"Q3",round(73.2e3/2241,1),"Q3 25",round(53.5e3/2296,1))
    print("land+lots per owned lot $k: 2020",round(868.3e3/16799,1),"2025",round(1881.2e3/25652,1))
    # normal year
    hb=4050; gross=.195*hb; sga=.11*hb; fs=62; op=gross-sga+fs; unl=op-11+30; print("normal: gross %.0f sga %.0f op %.0f (%.1f%%) unlevered %.0f after tax %.0f; levered NI %.0f EPS %.2f"%(gross,sga,op,100*op/(hb+97),unl,unl*.765,(op-11)*.765,(op-11)*.765/25.6))
    cap=3252.6+697-471; print("return on capital %.1f%%"%(100*unl*.765/cap), "TTM %.1f%%"%(100*(o-11.2+30)*.765/cap))
    debt={2015:479.7,2016:421.3+57.1-57.1+57.1,2017:628.9,2018:661.9,2019:612.1}
    for i,y in ((1,2016),(2,2017),(3,2018),(4,2019)):
        d={2015:43.8+294.7+56.5+84.7,2016:40.3+295.7+57.1+85.4,2017:542.8+86.1,2018:117.4+544.5}[y-1]; c={2015:10.2,2016:34.4,2017:151.7,2018:21.5}[y-1]
        print(y,"pre-boom after-tax return on capital (before interest in cost of sales) %.1f%%"%(100*(OPI[i])*.765/(EQ[i-1]+(48.2 if y<2018 else 0)+d-c)))
    inv=3600.6+87.2
    for sh in (.05,.10,.15,.25,.44): print("write-off %.0f%% of inventory+JV = %.0f; book/share with tax relief %.0f, without %.0f"%(100*sh,sh*inv,(3252.6-.765*sh*inv)/25.031,(3252.6-sh*inv)/25.031))
