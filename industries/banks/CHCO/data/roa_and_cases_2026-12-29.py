"""City Holding: ROA without one-time items, against the sum of US banks with $1-10 billion of assets, and the three value cases.
Run: python3 roa_and_cases_2026-12-29.py   (writes roa_clean_2026-12-29.csv next to it). USD millions unless noted."""
import csv, pathlib
T0, T1 = 0.37, 0.23        # tax on one-time items before / after the 2018 tax cut [Guess, federal + state]
# year: reported net income, reported ROA %, pre-tax one-time items (gain +, loss -), after-tax items (gain +, loss -), what they are
Y = {
2008:(28.1,1.12,-38.3+3.3-1.2+1.0+8.8,1.1,"bond write-downs -38.3; Visa +3.3; rate-floor income +8.8; other"),
2009:(42.6,1.63,-5.3-1.2+9.7,0,"write-downs -5.3; FDIC special fee -1.2; rate-floor income +9.7"),
2010:(39.0,1.47,-6.1+1.4+4.5,0,"write-downs -6.1; securities +1.4; rate-floor income +4.5"),
2011:(40.7,1.51,-3.0+3.1-1.3+1.1,0,"lawsuit -3.0; securities +3.1; write-downs -1.3; rate floors +1.1"),
2012:(38.9,1.37,-4.7+2.6,0,"merger -4.7; purchase income +2.6"),
2013:(48.2,1.43,-5.5+14.6,0,"merger -5.5; purchase income +14.6"),
2014:(53.0,1.56,6.8+1.2+2.4,1.8,"purchase income +6.8; securities +1.2; tax items"),
2015:(54.1,1.52,6.7+2.1-1.45-0.6,5.8,"insurance agency sale +5.8 after tax; purchase income +6.7; securities +2.1; other"),
2016:(52.1,1.36,2.9,0,"purchase income +2.9"),
2017:(54.3,1.33,1.9,-7.1,"tax-law change -7.1 after tax; purchase income +1.9"),
2018:(70.0,1.63,-13.3+2.3,0,"merger -13.3; reserve release +2.3"),
2019:(89.4,1.80,-0.8+1.25,0,"merger -0.8; reserve release +1.25"),
2020:(89.6,1.66,17.8+1.6,0,"Visa shares +17.8; COVID loan fees +1.6 (the 10.7 of COVID reserves is left in)"),
2021:(88.1,1.49,3.2+4.0,0,"reserve release +3.2; COVID loan fees +4.0"),
2022:(102.1,1.71,-1.6,1.7,"share losses -1.6; extra life-insurance income +1.7"),
2023:(114.4,1.87,-4.9-5.2-2.0+3.1,0,"bond sales -4.9; merger -5.2; first-day reserve -2.0; purchase income +3.1"),
2024:(117.1,1.85,-2.8+3.6,0,"bond sales -2.8; purchase income +3.6"),
2025:(130.5,1.97,1.4+2.6,0,"reserve release +1.4; purchase income +2.6"),
}
PEER={2008:(-3.555836,1507.7413),2009:(-5.294032,1496.217211),2010:(2.645928,1461.590755),2011:(10.959066,1440.628758),
2012:(16.654933,1493.302926),2013:(17.040205,1512.008835),2014:(16.999781,1632.595206),2015:(17.997867,1739.491712),
2016:(17.314672,1809.990346),2017:(18.391177,1815.632275),2018:(22.683263,1792.160996),2019:(22.474383,1790.445835),
2020:(21.984235,2106.375937),2021:(30.472717,2266.165284),2022:(29.545389,2335.592519),2023:(27.106326,2410.851148),
2024:(27.069647,2494.445562),2025:(32.466222,2588.482555)}   # FDIC: net income, year-end assets, $ billions
rows=[]
for y,(ni,roa,pre,aft,why) in Y.items():
    t=T0 if y<2018 else T1
    clean=ni-pre*(1-t)-aft
    a=ni/(roa/100)
    p=PEER[y]
    rows.append([y,ni,roa,round(clean,1),round(clean/a*100,2),round(p[0]/p[1]*100,2),why])
out=pathlib.Path(__file__).with_name("roa_clean_2026-12-29.csv")
with out.open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["year","net_income","roa_reported_pct","net_income_without_one_time","roa_without_one_time_pct","banks_1_10bn_roa_pct","one_time_items_pre_tax_unless_noted"]); w.writerows(rows)
import statistics as s
for r in rows: print(r[:6])
for a,b in ((2008,2012),(2008,2025),(2013,2015),(2016,2025)):
    q=[r for r in rows if a<=r[0]<=b]
    print(a,b,"reported avg %.2f mid %.2f | clean avg %.2f mid %.2f min %.2f | peers %.2f"%(s.mean(r[2] for r in q),s.median(r[2] for r in q),s.mean(r[4] for r in q),s.median(r[4] for r in q),min(r[4] for r in q),s.mean(r[5] for r in q)))

# ---- cases: normal profit, then payout model on tangible capital at a 10% discount rate
SH,ASSETS,EA,LOANS,BV,TBV=14.08,6786,6170,4550,55.53,44.42
def case(name,nim,fees,costs,loss,tax,g1,g2,gt=0.03,r=0.10):
    pre=EA*nim+fees-costs; ni=(pre-LOANS*loss)*(1-tax); eps=ni/SH; rote=eps/TBV
    def val(ret):
        v,e=0,eps
        for t in range(1,11):
            g=g1 if t<=5 else g2; e*=1+g; v+=e*(1-g/ret)/(1+r)**t
        return v+e*(1+gt)*(1-gt/ret)/(r-gt)/(1+r)**10
    v=val(rote)
    print(f"{name}: before losses {pre:.1f}, profit {ni:.1f}, ROA {ni/ASSETS*100:.2f}%, EPS {eps:.2f}, on book {eps/BV*100:.1f}%, on tangible {rote*100:.1f}% -> value {v:.1f} ({v/eps:.1f}x, {v/BV:.2f}x book); on full book {val(eps/BV):.1f}")
    return eps,v
for r in (0.09,0.10): 
    print("discount",r)
    case("weak",.0335,76,162,.0030,.20,.02,.02,.02,r)
    case("base",.0375,82.5,163,.00165,.20,.04,.035,.03,r)
    case("good",.0395,85,163,.0008,.195,.055,.045,.03,r)
