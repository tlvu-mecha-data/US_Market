"""Green Brick Partners (GRBK) ten-year figures and the sums quoted in research.md. USD millions unless noted.
Source: 10-K FY2015-FY2025 (FY2023-25 from 10-K/A No. 2, May 2026), 10-Q Q3 2026 (sec.gov); prices Webull.
Revenue and home margin for 2023 on are the restated basis (closing-cost help taken off revenue); before that the old basis."""
Y    = [2016,2017,2018,2019,2020,2021,2022,2023,2024,2025]
HOMES= [844,990,1287,1719,2208,2834,2916,3123,3783,3943]
ASP  = [432.7,440.0,443.8,437.6,418.4,460.7,581.9,557.0,537.2,515.5]    # $000
HGM  = [22.4,21.5,21.0,21.4,24.2,26.4,29.8,31.4,34.4,31.4]              # home gross margin %
REV  = [391.0,458.3,623.6,791.7,976.0,1402.9,1757.8,1749.3,2061.5,2040.0]
SGA  = [38.6,58.4,82.4,103.6,112.5,134.3,163.9,193.0,226.6,231.4]
PRE  = [50.6,64.2,81.7,84.3,142.8,257.0,396.5,391.3,511.9,438.2]        # 2024 includes a $10.7M one-time gain (Challenger)
NCI  = [11.4,10.2,12.9,5.6,4.1,14.2,22.1,22.0,35.6,30.3]
NI   = [23.8,15.0,51.6,58.7,113.7,190.2,291.9,284.6,381.6,313.2]        # to Green Brick; 2017 after a $19.0M one-time tax-law charge
PREF = [0,0,0,0,0,0,2.9,2.9,2.9,2.9]
CFO  = [-4.9,-18.0,-39.5,-22.1,35.1,-92.4,90.7,213.3,25.9,213.2]
CAPEX= [.5,.1,3.2,2.6,2.9,2.0,2.0,7.8,4.4,4.8]
INVO = [0,0,-27.6,-5.3,-10.4,0,-4.5,-5.5,-31.8+64.0,-38.8]              # joint ventures, GHO purchase (2018), Challenger sale (2024)
DIST = [7.2,11.9,12.0,11.0,7.5,10.4,12.6,20.9,19.4,31.2]                # paid to the minority owners
SBC3 = [6.8,8.4,12.3]                                                   # 2023-25
BUY  = [0,0,1.0,2.2,0,0,101.3,45.3,47.5,82.9]
BSH  = [0,0,.12,.25,0,0,4.8446,1.1776,.8607,1.387]                      # 2018-19 shares are estimates
EQC  = [384.6,416.3,468.4,523.2,640.2,826.9,1014.3,1253.1,1577.8,1811.4] # common equity (without $47.6M preferred from 2021)
SH   = [48.96,50.6,50.6,50.5,50.7,50.8,46.0,45.0,44.5,43.2]
EPS  = [.49,.30,1.02,1.16,2.24,3.73,6.02,6.14,8.45,7.07]
PX   = [10.05,11.30,7.24,11.48,22.96,30.33,24.23,51.94,56.49,62.66]
INV  = [410,496,669,754,845,1204,1423,1533,1938,2099]
OWN  = [4235,4495,6235,6419,8920,20239,21481,23801,32716,37023]
TOT  = [5189,6219,8078,8976,14468,28621,25527,28681,44254,48828]
CONL = {2020:(4722,324.9),2021:(6246,323.1),2022:(2923,219.8),2023:(3757,177.0),2024:(2975,160.3),2025:(9633,377.6),"Sep26":(8433,488.5)}
q26=dict(pre=261.7,nci=11.8,ni=194.3,homes=2933,sga=158.8,hr=2933*.4625,hg=.290*2933*.4625,buy=34.4,bsh=.5211)
q25=dict(pre=325.1,nci=21.8,ni=234.9,homes=2905,sga=165.2,hr=2905*.5160,hg=.318*2905*.5160)
s=sum
if __name__=="__main__":
    t=lambda fy,k: fy-q25[k]+q26[k]
    pre,ni,h,sg,nci=t(PRE[-1],'pre'),t(NI[-1],'ni'),t(HOMES[-1],'homes'),t(SGA[-1],'sga'),t(NCI[-1],'nci')
    hr=t(3943*.5155,'hr'); hg=t(.314*3943*.5155,'hg')
    print("TTM pretax %.1f NI %.1f homes %d home rev %.0f home GM %.1f%% SG&A %.1f NCI %.1f EPS common %.2f"%(pre,ni,h,hr,100*hg/hr,sg,nci,(ni-2.9)/43.3))
    print("pretax per home $k",[round(1000*a/b,1) for a,b in zip(PRE,HOMES)],"TTM",round(1000*pre/h,1),"9M26",round(1000*261.7/2933,1))
    print("home gross profit per home $k",[round(a*b/100,1) for a,b in zip(HGM,ASP)],"Q3",round(.28*446.7,1))
    print("SGA % rev",[round(100*a/b,1) for a,b in zip(SGA,REV)])
    print("ROE start common",[None]+[round(100*(NI[i]-PREF[i])/EQC[i-1],1) for i in range(1,10)],"2017 before charge",round(100*34/384.6,1),"TTM on Sep-25 ~1,755",round(100*(ni-2.9)/1755,1))
    print("BVPS",[round(a/b,2) for a,b in zip(EQC,SH)],"now",round(1970.6/42.743,2))
    print("P/E",[round(p/e,1) for p,e in zip(PX,EPS)],"P/B",[round(p*b/a,2) for p,a,b in zip(PX,EQC,SH)],"now",round(49/46.10,2),"EPS as % of today's price",[round(100*e/49,1) for e in EPS])
    import statistics as st; print("median P/E",st.median([p/e for p,e in zip(PX,EPS)]),"median P/B",st.median([p*b/a for p,a,b in zip(PX,EQC,SH)]))
    pb=[HGM[i] for i in range(5)]+[20.6]; print("pre-boom home GM avg 2015-20 %.1f; 2015-19 %.1f"%(s(pb)/6,(s(pb)-24.2)/5))
    kept=s(NI[1:])-s(PREF)-s(BUY); base=NI[0]
    k2=kept+q26['ni']-2.2-q26['buy']
    print("kept 2017-25",round(kept),"per $ to 2025",round((NI[-1]-2.9-base)/kept,3),"TTM",round((ni-2.9-base)/k2,3),"normal 200",round((200-base)/k2,3),"kept to Sep26",round(k2))
    fr=s(CFO)-s(CAPEX)+s(INVO)-s(DIST)+46.4;  # + mortgage bank line that funds loans waiting to be sold
    print("10y NI",round(s(NI)),"CFO",round(s(CFO)),"capex",round(s(CAPEX)),"other inv",round(s(INVO)),"dist",round(s(DIST)),"owner cash",round(fr),"share",round(fr/s(NI),2))
    f3=s(CFO[-3:])-s(CAPEX[-3:])+s(INVO[-3:])-s(DIST[-3:])+46.4; print("2023-25 owner cash",round(f3),"NI",round(s(NI[-3:])),round(f3/s(NI[-3:]),2))
    print("inventory growth 2016-25",INV[-1]-INV[0],"to Sep26",2338.5-INV[0])
    b=s(BUY)+q26['buy'];n=s(BSH)+q26['bsh']; print("buybacks",round(b),"sh",round(n,2),"avg",round(b/n,1),"after 2022",round((b-101.3-3.2)/(n-4.8446-.37),1))
    print("contract price per lot $k",{k:round(1000*v[1]/v[0],1) for k,v in CONL.items()}); print("years of owned lots",[round(a/b,1) for a,b in zip(OWN,HOMES)],"now",round(40869/h,1))
    print("inventory per home delivered $k",[round(1000*a/b) for a,b in zip(INV,HOMES)],"now",round(1000*2338.5/h))
    for nm,hm,asp,gm,oth,sga,x,nc in (("normal",4000,450,.26,28,222,5,16),("weak",3600,425,.22,20,205,3,9),("good",4600,460,.295,34,238,6,26)):
        p=hm*asp/1000*gm+oth-sga+x; n=p*.785-nc; print(nm,"pretax %.0f per home %.1fk NI %.0f EPS %.2f before debt interest %.0f"%(p,1000*p/hm,n,(n-2.9)/43,n+7),"ROE %.1f%%"%(100*(n-2.9)/1970.6))
    print("months of new-home supply: DFW %.1f Houston %.1f Austin %.1f"%(9329/1522,15972/1675,6104/667))
    inv=2338.5+86.9
    for w in (.10,.25,.44): print("write-off %.0f%% = %.0f; book/share after tax relief %.1f, without %.1f"%(100*w,w*inv,(1970.6-.785*w*inv)/42.743,(1970.6-w*inv)/42.743))
