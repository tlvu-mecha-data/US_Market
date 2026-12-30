"""Lakeland Financial: ROA without one-time items against US banks of $1-10 billion and all Indiana commercial banks, loan-loss averages,
the 20-cent test and the three value cases. Same method as ../../CHCO/data/roa_and_cases_2026-12-29.py so the two can be compared.
Run: python3 roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it). USD millions unless noted."""
import csv, pathlib, statistics as s
T0, T1 = 0.37, 0.24        # tax on one-time items before / after the 2018 tax cut [Guess, federal + state]
# year: net income, ROA %, pre-tax one-time items (gain +, loss -), after-tax items, net charge-offs, average loans, provision, what they are
Y = {
2007:(19.2,1.04,0,0,2.96,1410,4.30,""),
2008:(19.7,0.91,0.64+1.2,0,7.15,1662,10.21,"Visa +0.6; back interest +1.2"),
2009:(19.0,0.78,-0.2,0,7.99,1907,21.20,"write-downs -0.2"),
2010:(24.5,0.93,-1.6,0,11.01,2040,23.95,"write-downs -1.6"),
2011:(30.7,1.10,-0.3,0,5.41,2163,13.80,"write-downs -0.3"),
2012:(35.4,1.19,-1.0,0,4.50,2250,2.55,"write-downs -1.0"),
2013:(38.8,1.29,0,-0.47,2.65,2407,0,"tax charge -0.5; no loan-loss provision this year"),
2014:(43.8,1.32,0,-0.43,2.54,2535,0,"tax charge -0.4; no loan-loss provision this year"),
2015:(46.4,1.29,0,0,2.65,2947,0,"no loan-loss provision this year"),
2016:(52.1,1.29,0,0,1.04,3250,1.15,""),
2017:(57.3,1.29,0,-4.1,-0.40,3640,3.00,"tax-law change -4.1 after tax"),
2018:(80.4,1.69,0,0,5.1,3870,6.40,"tax rate cut from here on"),
2019:(87.0,1.76,1.1,0,1.0,3960,3.24,"FDIC credit +1.1"),
2020:(84.3,1.55,12.8,0,4.0,4460,14.77,"pandemic loan income +12.8 (the large provision is left in)"),
2021:(95.7,1.56,14.9+1.1,0,3.8,4400,1.08,"pandemic loan income +14.9; life insurance +1.1"),
2022:(103.8,1.62,0.8-3.5+1.9-0.95,0,4.54,4430,9.38,"legal -3.5; old interest +1.9; life insurance -1.0; pandemic loan income +0.8"),
2023:(93.8,1.45,-18.058+1.4+6.3,0,6.48,4850,5.85,"wire fraud -18.1, less +6.3 recovered and +1.4 lower bonuses"),
2024:(93.5,1.40,9.0+1.0-4.5,0,2.76,5030,16.75,"Visa +9.0; fraud insurance +1.0; legal -4.5"),
2025:(103.4,1.50,0,0,28.77,5230,11.80,""),
}
PEER={2008:-0.24,2009:-0.35,2010:0.18,2011:0.76,2012:1.12,2013:1.13,2014:1.04,2015:1.03,2016:0.96,2017:1.01,2018:1.27,2019:1.26,2020:1.04,2021:1.34,2022:1.27,2023:1.12,2024:1.09,2025:1.25}  # from the City Holding study (FDIC)
IND={2007:(442871,60230152),2008:(-57261,58668140),2009:(-101580,56492093),2010:(267865,55138567),2011:(485816,55635156),2012:(647719,59974813),2013:(657706,62314900),
2014:(680815,67541681),2015:(754714,72955194),2016:(808075,79818434),2017:(873964,89018578),2018:(1178130,92301792),2019:(1307778,102159383),2020:(1442981,118494589),
2021:(1739904,131188260),2022:(1983352,161495603),2023:(2105026,172613904),2024:(2137783,182893551),2025:(2172098,206127871)}  # FDIC, all Indiana commercial banks, year-end assets
rows=[]
for y,(ni,roa,pre,aft,nco,al,prov,why) in Y.items():
    t=T0 if y<2018 else T1
    clean=ni-pre*(1-t)-aft; a=ni/(roa/100)
    rows.append([y,ni,roa,round(clean,1),round(clean/a*100,2),PEER.get(y),round(IND[y][0]/IND[y][1]*100,2),nco,round(nco/al*100,2),prov,why])
out=pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv")
with out.open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["year","net_income","roa_reported_pct","net_income_without_one_time","roa_without_one_time_pct","banks_1_10bn_roa_pct","indiana_banks_roa_pct","net_charge_offs","net_charge_offs_pct_of_average_loans","provision","one_time_items_pre_tax_unless_noted"]); w.writerows(rows)
for r in rows: print(r[:10])
for a,b in ((2008,2012),(2008,2025),(2016,2025)):
    q=[r for r in rows if a<=r[0]<=b]; L=sum(Y[r[0]][5] for r in q)
    print(a,b,"ROA reported avg %.2f mid %.2f min %.2f | clean avg %.2f mid %.2f min %.2f | $1-10bn %.2f | Indiana %.2f | charge-offs %.3f%% provision %.3f%% of loans"%(
      s.mean(r[2] for r in q),s.median(r[2] for r in q),min(r[2] for r in q),s.mean(r[4] for r in q),s.median(r[4] for r in q),min(r[4] for r in q),s.mean(r[5] for r in q),s.mean(r[6] for r in q),
      sum(r[7] for r in q)/L*100,sum(r[9] for r in q)/L*100))
# 20-cent test, per share after the 2016 split
eps=[1.83,2.05,2.23,3.13,3.38,3.30,3.74,4.04,3.65,3.63]; div=[.63,.73,.85,1.00,1.16,1.20,1.36,1.60,1.84,1.92]
kept=sum(eps)-sum(div)
print("earned %.2f paid %.2f kept %.2f"%(sum(eps),sum(div),kept),"cents per kept dollar: 2025 %.1f, last 12 months %.1f, normal %.1f"%tuple((e-1.83)/kept*100 for e in (4.01,4.47,4.10)))
# ---- cases
SH,ASSETS,EA,LOANS,BV,TBV,TE=25.1,7208,6838,5680,29.3,29.1,4.5
def case(name,nim,fees,costs,loss,tax,g1,g2,gt=0.03,r=0.10,show=True):
    nii=EA*nim-TE; pre=nii+fees-costs; ni=(pre-LOANS*loss)*(1-tax); e0=ni/SH; rote=e0/TBV
    def val(ret):
        v,e=0,e0
        for t in range(1,11):
            g=g1 if t<=5 else g2; e*=1+g; v+=e*(1-g/ret)/(1+r)**t
        return v+e*(1+gt)*(1-gt/ret)/(r-gt)/(1+r)**10
    v=val(rote)
    if show: print(f"{name} r={r}: NII {nii:.1f} before losses {pre:.1f}, losses {LOANS*loss:.1f}, profit {ni:.1f}, ROA {ni/ASSETS*100:.2f}%, EPS {e0:.2f}, on tangible {rote*100:.1f}% -> value {v:.1f} ({v/e0:.1f}x, {v/BV:.2f}x book); on regulatory capital {val(e0/36.2):.1f}")
    return e0,v
for r in (0.09,0.10):
    case("weak",.0320,47.5,145,.0030,.19,.025,.025,.02,r)
    case("base",.0345,49.5,145,.0019,.19,.05,.045,.03,r)
    case("good",.0360,51,146,.0010,.19,.065,.055,.03,r)
