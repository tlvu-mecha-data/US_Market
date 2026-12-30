"""First Financial Bankshares: ROA without one-time items, rivals, stress test and the three value cases.
Run: python3 roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it). USD millions unless noted."""
import csv, pathlib, statistics as s
T0, T1 = 0.35, 0.21     # federal tax on one-time items before / after the 2018 tax cut (Texas has no income tax)
# year: net income, average assets, pre-tax one-time items (gain +, loss -), after-tax items, what they are
Y = {
2008:(53.164,3064.0,1.052+1.675,0,"securities +1.05; student-loan sales +1.68"),
2009:(53.797,3125.6,1.851+.983-1.4,0,"securities +1.85; student-loan sales +.98; FDIC special fee -1.40"),
2010:(59.659,3402.3,.363-.45,1.296,"land taken by the state +1.30 after tax; purchase costs -.45"),
2011:(68.369,3850.0,.492,0,"securities +.49 (average assets are our estimate)"),
2012:(74.225,4237.9,2.772,0,"securities +2.77"),
2013:(78.868,4799.3,.147,0,"securities +.15 (Orange purchase costs not published)"),
2014:(89.559,5428.6,-2.909-2.390,0,"pension -2.91; lawsuit and hail damage -2.39"),
2015:(100.381,6223.8,.432,0,"securities +.43"),
2016:(104.774,6599.1,1.270-.267,0,"securities +1.27; pension -.27"),
2017:(120.371,6981.5,1.828-.215,7.650,"tax-law change +7.65 after tax; securities +1.83"),
2018:(150.638,7606.7,1.354-1.750-1.546,.664,"purchase costs -1.75; pension -1.55; securities +1.35"),
2019:(164.812,7939.1,.733-2.673,0,"pension -2.67; securities +.73"),
2020:(202.034,10193.5,3.633+16.22-4.88+3.78,0,"COVID loan income +16.2; purchase costs -4.9; bought-loan income +3.8; securities +3.6"),
2021:(227.562,12042.3,.815+26.75+2.362,0,"COVID loan income +26.8; bought-loan income +2.4; securities +.8"),
2022:(234.475,13286.7,2.144+1.85+1.492,0,"securities +2.1; COVID loans +1.9; bought-loan income +1.5"),
2023:(198.977,12861.3,-7.119-1.75,0,"bond sales -7.1; FDIC special fee -1.75"),
2024:(223.511,13324.4,0,0,""),
2025:(253.579,14408.0,-21.55,0,"fraud by one borrower -21.55"),
}
BIG={2020:21.25/3591.8,2021:44.8/3682.2,2022:41.8/3723.4,2023:30.1/3521.1,2024:35.5/3662.2,2025:41.5/4000.1}      # US banks $10-100B, FDIC
SMALL={2008:-.24,2009:-.35,2010:.18,2011:.76,2012:1.12,2013:1.13,2014:1.04,2015:1.03,2016:.96,2017:1.01,2018:1.27,2019:1.26,2020:1.04,2021:1.34,2022:1.27,2023:1.12,2024:1.09,2025:1.25} # US banks $1-10B, FDIC
rows=[]
for y,(ni,a,pre,aft,why) in Y.items():
    t=T0 if y<2018 else T1
    c=ni-pre*(1-t)-aft
    grp=SMALL[y] if y<2020 else BIG[y]*100      # First Financial passed $10B at the end of 2020
    rows.append([y,ni,round(ni/a*100,2),round(c,1),round(c/a*100,2),round(grp,2),SMALL[y],why])
out=pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv")
with out.open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["year","net_income","roa_reported_pct","net_income_without_one_time","roa_without_one_time_pct","banks_its_size_roa_pct","banks_1_10bn_roa_pct","one_time_items_pre_tax_unless_noted"]); w.writerows(rows)
for r in rows: print(r[:7])
for a,b in ((2008,2012),(2008,2025),(2010,2015),(2016,2025)):
    q=[r for r in rows if a<=r[0]<=b]
    print(a,b,"reported avg %.2f mid %.2f | clean avg %.2f mid %.2f min %.2f | group %.2f"%(s.mean(r[2] for r in q),s.median(r[2] for r in q),s.mean(r[4] for r in q),s.median(r[4] for r in q),min(r[4] for r in q),s.mean(r[5] for r in q)))
print("fraud left in, 2025:", rows[-1][2])
# each kept dollar, 2019-split basis
EPS=[.77,.80,.91,1.11,1.21,1.42,1.59,1.64,1.39,1.56,1.77]; DIV=[.31,.35,.38,.41,.47,.51,.58,.66,.71,.72,.75]
kept=sum(EPS[:10])-sum(DIV[:10]); print("earned %.2f paid %.2f kept %.2f gain %.2f = %.1f cents; on normal 1.89: %.1f"%(sum(EPS[:10]),sum(DIV[:10]),kept,EPS[10]-EPS[0],(EPS[10]-EPS[0])/kept*100,(1.89-EPS[0])/(kept+EPS[10]-DIV[10])*100))
# net charge-offs % of average loans, 2008-25
N=[.25,.36,.35,.20,.15,.15,.06,.15,.19,.12,.07,.04,.06,.02,-.01,.03,.05,.29]
print("charge-offs 08-25 %.3f, 16-25 %.3f, 08-12 %.3f"%(s.mean(N),s.mean(N[8:]),s.mean(N[:5])))
print("margin (tax-equivalent) 16-25 avg", s.mean([4.08,4.01,3.96,3.98,3.79,3.40,3.34,3.29,3.50,3.79]))
# ---- cases: normal profit, then payout model on tangible capital
SH,ASSETS,EA,LOANS,BV,TBV=143.4,15163,14430,8539,12.78,10.59
def val(eps,ret,g1,g2,gt,r):
    v,e=0,eps
    for t in range(1,11):
        g=g1 if t<=5 else g2; e*=1+g; v+=e*(1-g/ret)/(1+r)**t
    return v+e*(1+gt)*(1-gt/ret)/(r-gt)/(1+r)**10
def case(name,te,fees,costs,loss,tax,g1,g2,gt=0.03,r=0.10):
    nim=te-.0010                      # tax-equivalent margin less the tax-free add-on
    pre=EA*nim+fees-costs; ni=(pre-LOANS*loss)*(1-tax); eps=ni/SH
    v=val(eps,eps/TBV,g1,g2,gt,r)
    print(f"{name}: lending income {EA*nim:.0f}, before losses {pre:.0f}, losses {LOANS*loss:.1f}, profit {ni:.0f}, ROA {ni/ASSETS*100:.2f}%, EPS {eps:.2f}, on book {eps/BV*100:.1f}%, on tangible {eps/TBV*100:.1f}% -> value {v:.1f} ({v/eps:.1f}x, {v/BV:.2f}x book); on full book {val(eps,eps/BV,g1,g2,gt,r):.1f}")
    return eps,v
for r in (0.09,0.10):
    print("discount",r)
    case("weak",.0335,130,325,.0035,.18,.03,.03,.025,r)
    case("base",.0378,138,322,.0016,.183,.06,.05,.03,r)
    case("good",.0395,142,322,.0010,.183,.075,.06,.03,r)
print("stress: 10% of loans fail, 30% lost =",round(LOANS*.03),"against last-12-month profit before losses",round(541.6+136.8-316.7))
