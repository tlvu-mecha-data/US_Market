# CTBI: yearly ROA with and without one-time items, share of deposits by county, and the three value cases. Run: python3 roa_and_cases_2026-12-30.py
# Net income ($M), company ROA (% of average assets), one-time items before tax (+ = helped profit), one-time after tax, note. Company 10-Ks and results releases.
import csv, pathlib, statistics as s
def tax(y): return .35 if y<2018 else (.21 if y<2021 else .25)
Y={
2005:(34.412,1.22,0,0,""),
2006:(39.064,1.33,0,0,""),
2007:(36.627,1.23,2.7,0,"break-up fee +1.2; bonus accrual reversed +1.5"),
2008:(23.073,0.79,-15.3,0,"Freddie/Fannie auction-rate securities -14.5; related trust-client charge -0.8"),
2009:(25.059,0.82,0,0,"FDIC special fee not split out, left in"),
2010:(33.034,1.03,0,0,""),
2011:(38.827,1.11,0.2,0,"foreclosed-property write-downs of 6.4 left in as a cost of lending"),
2012:(44.862,1.23,1.2,0,"securities gains +1.2"),
2013:(45.172,1.24,-5.3,0,"overdraft refunds -6.2; life insurance +0.9"),
2014:(43.251,1.18,0.3,0,"part of the overdraft accrual returned +0.8; new refund accrual -0.5"),
2015:(46.432,1.23,0,0,""),
2016:(47.346,1.21,0.5,0,"securities gain +0.5"),
2017:(51.493,1.27,-0.9,2.8,"tax-law change +2.8 after tax; staff bonus -0.9"),
2018:(59.228,1.41,-2.1,0,"add-on product refunds -3.6; extra life insurance +1.5"),
2019:(64.540,1.49,0.8,2.7,"Kentucky tax change +2.7 after tax; securities +0.8"),
2020:(59.504,1.23,-1.3,0,"securities +1.8; own debt bought cheaply +0.6; retiree-benefit charge -2.4; COVID pay -1.3; the 16.0 of reserves is left in"),
2021:(87.939,1.63,20.4,0,"reserve release +6.4; COVID loan income about +9; loan-sale gains about 5 above normal"),
2022:(81.814,1.50,-0.3,0,"returned-item fee refunds -1.4; old loan recovered +1.1"),
2023:(78.004,1.40,-0.2,0,"securities +1.0; staff payment -1.2"),
2024:(82.813,1.41,2.3,0,"securities +0.6; extra life insurance +1.7"),
2025:(98.058,1.53,0.5,0,"securities +0.4; branch sale and gift +0.1"),
}
PEER={r["year"]:r["banks_1_10bn_roa_pct"] for r in csv.DictReader((pathlib.Path(__file__).parents[2]/"CHCO/data/roa_clean_2026-12-29.csv").open())}
rows=[]
for y,(ni,roa,pre,aft,why) in Y.items():
    clean=ni-pre*(1-tax(y))-aft
    rows.append([y,ni,roa,round(clean,1),round(clean/(ni/roa),2),PEER.get(str(y),""),why])
with pathlib.Path(__file__).with_name("roa_clean_2026-12-30.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["year","net_income","roa_reported_pct","net_income_without_one_time","roa_without_one_time_pct","banks_1_10bn_roa_pct","one_time_items_pre_tax_unless_noted"]); w.writerows(rows)
for r in rows: print(r[:6])
for a,b in ((2005,2007),(2008,2012),(2013,2017),(2016,2025),(2008,2025),(2021,2025)):
    q=[r for r in rows if a<=r[0]<=b]
    print(a,b,"reported avg %.2f mid %.2f min %.2f| clean avg %.2f mid %.2f min %.2f"%(s.mean(r[2] for r in q),s.median(r[2] for r in q),min(r[2] for r in q),s.mean(r[4] for r in q),s.median(r[4] for r in q),min(r[4] for r in q)))
nco={2005:.37,2006:.29,2007:.27,2008:.38,2009:.66,2010:.58,2011:.58,2012:.37,2013:.30,2014:.31,2015:.25,2016:.28,2017:.24,2018:.20,2019:.18,2020:.18,2021:0,2022:.02,2023:.08,2024:.13,2025:.16}
print("losses %% of loans: 21y %.2f, 2016-25 %.2f, 2008-12 %.2f"%(s.mean(nco.values()),s.mean(v for k,v in nco.items() if k>2015),s.mean(v for k,v in nco.items() if 2008<=k<=2012)))
# kept money test, per share
eps={2015:2.66,2016:2.70,2017:2.92,2018:3.35,2019:3.64,2020:3.35,2021:4.94,2022:4.58,2023:4.36,2024:4.61,2025:5.43}
dps={2015:1.22,2016:1.26,2017:1.30,2018:1.38,2019:1.48,2020:1.53,2021:1.57,2022:1.68,2023:1.80,2024:1.86}
kept=sum(eps[y]-dps[y] for y in dps); print("earned %.2f paid %.2f kept %.2f gain %.2f = %.1f cents; to normal 5.77: %.1f"%(sum(eps[y] for y in dps),sum(dps.values()),kept,eps[2025]-eps[2015],100*(eps[2025]-eps[2015])/kept,100*(5.77-2.66)/kept))
# county deposits, $000: bank 2016, all 2016, bank 2026, all 2026 (FDIC Summary of Deposits, June 30)
C={"Pike":(713250,1100619,1155646,1576696),"Floyd":(149559,507428,254637,652998),"Letcher":(141422,244017,260342,363197),"Perry":(105167,587677,245484,928335),
"Knott":(29660,184192,68697,280057),"Johnson":(15036,389013,42752,508266),"Bell":(88650,418923,135338,317071),"Whitley":(96134,407320,177319,569853),
"Fleming":(111673,275627,197440,438488),"Boyd":(144561,839415,210316,1117506),"Fayette (Lexington)":(197216,6801400,563356,12016535),"Laurel":(58016,786844,184533,1296576),"Madison":(128156,1044992,191030,1991162),
"Clark":(83692,688675,173341,947347),"Montgomery":(76809,594660,152970,811687),"Woodford":(73736,411854,138350,574989),"Mercer":(39351,264044,114042,377418),"Boyle":(53880,603011,131153,1047308),"Rockcastle":(80560,188962,141677,320396)}
with pathlib.Path(__file__).with_name("county_deposits_2016_2026.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["county_KY","bank_2016_000","all_banks_2016_000","bank_2026_000","all_banks_2026_000","share_2016_pct","share_2026_pct"])
    for k,(a,b,c,d) in C.items(): w.writerow([k,a,b,c,d,round(100*a/b,1),round(100*c/d,1)]); print(k,"%.1f -> %.1f"%(100*a/b,100*c/d))
m=list(C)[:8]; t=[sum(C[k][i] for k in m) for i in range(4)]; print("8 mountain counties share %.1f -> %.1f; bank +%.0f%%, all +%.0f%%"%(100*t[0]/t[1],100*t[2]/t[3],100*(t[2]/t[0]-1),100*(t[3]/t[1]-1)))
# cases
SH,ASSETS,EA,LOANS,BV,TBV=18.168,7062,6720,5303,48.29,44.69
def case(name,nim,fees,costs,loss,tx,g1,g2,gt=.03,r=.10):
    pre=EA*nim-1.2+fees-costs; ni=(pre-LOANS*loss)*(1-tx); eps=ni/SH; roe=eps/BV
    def val(ret):
        v,e=0,eps
        for t in range(1,11):
            g=g1 if t<=5 else g2; e*=1+g; v+=e*(1-g/ret)/(1+r)**t
        return v+e*(1+gt)*(1-gt/ret)/(r-gt)/(1+r)**10
    v=val(roe)
    print(f"{name} r={r}: lending income {EA*nim-1.2:.1f}, before losses {pre:.1f}, losses {LOANS*loss:.1f}, profit {ni:.1f}, ROA {ni/ASSETS*100:.2f}%, EPS {eps:.2f}, on book {roe*100:.1f}%, value {v:.1f} ({v/eps:.1f}x, {v/BV:.2f}x book), tangible basis {val(eps/TBV):.1f}, simple {(roe-gt)/(r-gt)*BV:.1f}")
for r in (.09,.10):
    case("weak",.0325,65,151,.0050,.235,.02,.02,.02,r)
    case("base",.0350,67,149.5,.0028,.233,.045,.035,.03,r)
    case("good",.0370,69,149,.0020,.233,.06,.045,.03,r)
print("stress: 10%% of loans x 30%% = %.1f"%(LOANS*.03))
