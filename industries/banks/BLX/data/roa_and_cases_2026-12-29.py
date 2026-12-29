"""Bladex: ROA with and without one-time items, the rate test, the stress test, the kept-money test and three value cases.
Run: python3 roa_and_cases_2026-12-29.py   (writes roa_clean_2026-12-29.csv next to it). USD millions unless noted.
Sources: 20-F FY2007-FY2025, results releases, Sep 30, 2026 statements. "Clean" figures are our sums; loan losses are never treated as one-time."""
import csv, pathlib, statistics as s
# year: net income, average assets, stated ROA %, net income without one-time items, what was taken out
Y = {
2007:(72.2,4108,1.76,53.7,"own trading fund +18.5"),
2008:(55.1,5064,1.09,55.5,"trading fund +12.3; repo accounting charge and related gain, net -12.7"),
2009:(54.9,3975,1.38,40.8,"trading fund +14.1"),
2010:(42.2,4355,0.97,51.9,"trading fund -9.7"),
2011:(83.2,5687,1.46,68.1,"trading fund +15.1"),
2012:(93.0,6169,1.51,83.6,"company 'business income'; still holds a 12.4 reserve release"),
2013:(84.8,7048,1.20,89.4,"company 'business income'"),
2014:(106.9,7573,1.41,103.5,"company 'business income'"),
2015:(104.0,7880,1.32,99.0,"fund stakes +5.0"),
2016:(87.0,7479,1.16,91.5,"fund stakes -4.4"),
2017:(82.0,6468,1.27,85.2,"severance -3.2"),
2018:(11.1,6451,0.17,21.2,"property, leasing and software write-downs -10.0"),
2019:(86.1,6347,1.36,85.6,"non-financial gain +0.5"),
2020:(63.6,6608,0.96,63.3,"small gain +0.3"),
2021:(62.7,6713,0.93,62.7,""),
2022:(92.0,8901,1.03,92.0,""),
2023:(166.2,9821,1.69,166.2,""),
2024:(205.9,10967,1.88,205.9,""),
2025:(226.9,12018,1.89,218.7,"gains on loan and bond sales and derivatives +8.2"),
}
rows=[[y,ni,a,roa,c,round(c/a*100,2),w] for y,(ni,a,roa,c,w) in Y.items()]
with pathlib.Path(__file__).with_name("roa_clean_2026-12-29.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["year","net_income","average_assets","roa_stated_pct","net_income_without_one_time","roa_without_one_time_pct","taken_out"]); w.writerows(rows)
for a,b in ((2008,2012),(2013,2015),(2016,2025),(2016,2022),(2023,2025),(2008,2025)):
    q=[r for r in rows if a<=r[0]<=b]
    print(a,b,"stated avg %.2f mid %.2f min %.2f n>=1: %d | clean avg %.2f mid %.2f"%(s.mean(r[3] for r in q),s.median(r[3] for r in q),min(r[3] for r in q),sum(r[3]>=1 for r in q),s.mean(r[5] for r in q),s.median(r[5] for r in q)))

SPREAD=[1.68,1.84,1.48,1.21,1.19,1.13,1.15,1.39,1.84,1.75,1.67]   # 2015-25, %
NIM   =[1.84,2.08,1.85,1.71,1.74,1.41,1.32,1.71,2.49,2.47,2.36]
print("spread avg %.2f  margin avg 2015-25 %.2f; 2007-14 avg %.2f"%(s.mean(SPREAD),s.mean(NIM),s.mean([1.73,1.55,1.62,1.70,1.81,1.70,1.75,1.87])))

# ---- what high rates add: interest-free money x cost of funds
for y,ea,pf,c in ((2021,6578,5535,.96),(2024,10484,9211,5.61),(2025,11496,9957,4.93)):
    print(y,"interest-free money %.0f earns %.1f"%(ea-pf,(ea-pf)*c/100))

# ---- cases. Assets 16,480 at Sep 30, 2026, less the one-year $1.0B Panama loan = 15,480; about 97% earns interest
SH,BV,AT1,TA,TAX=37.23,42.77,15.0,16480,15480
EA,LOANS=15000,11320
def val(eps,roe,g1,g2,gt,r):
    v,e=0,eps
    for t in range(1,11):
        g=g1 if t<=5 else g2; e*=1+g; v+=e*(1-g/roe)/(1+r)**t
    return v+e*(1+gt)*(1-gt/roe)/(r-gt)/(1+r)**10
def case(name,nim,fees,costs,loss,g1,g2,gt,show=(0.09,0.10,0.11,0.12)):
    pre=EA*nim+fees-costs; ni=pre-LOANS*loss; eps=(ni-AT1)/SH; roe=eps/BV
    vs=[round(val(eps,roe,g1,g2,gt,r),1) for r in show]
    print(f"{name}: lending {EA*nim:.0f}, before losses {pre:.0f}, losses {LOANS*loss:.0f}, profit {ni:.0f}, ROA {ni/TAX*100:.2f}% ({ni/TA*100:.2f}% of all assets), to common {ni-AT1:.0f}, EPS {eps:.2f}, on book {roe*100:.1f}% -> value at 9/10/11/12%: {vs}; one-stage at 10% {BV*(roe-gt)/(.10-gt):.1f}")
    return eps,roe
case("weak",.0160,50,100,.0045,.02,.02,.02)
case("base",.0190,60,100,.0030,.05,.04,.03)
case("good",.0215,75,103,.0022,.08,.055,.03)
print("rates near zero for good (2020-21 margin 1.35%):"); case("zero",.0135,55,97,.0030,.0,.0,.0)

# ---- stress test: 10% of loans in trouble, 30% of that lost
pre=(223.3+52.8+4.8-71.4)/9*12
for n,l in (("all loans",12321),("without the Panama loan",11321)):
    print("stress",n,"loss %.0f vs yearly profit before losses %.0f; allowance about 105"%(l*.03,pre), "gap %.0f = %.1f%% of common equity"%(l*.03-pre,(l*.03-pre)/1592.2*100))

# ---- kept money, per share, 2016-25 (base year 2015)
E=[2.23,2.09,.28,2.17,1.60,1.62,2.54,4.55,5.60,6.11]; D=[1.54]*4+[1.135,1.0,1.25,1.25,2.125,2.5625]
k=sum(E)-sum(D); print("earned %.2f paid %.2f kept %.2f; per kept dollar: reported %.0fc, normal %.0fc"%(sum(E),sum(D),k,(6.11-2.67)/k*100,(5.25-2.67)/k*100))
