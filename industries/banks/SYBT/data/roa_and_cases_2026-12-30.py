"""Stock Yards Bancorp: ROA without one-time items, money set aside for bad loans, the 20-cent test, the stress test, what purchases
earned and the three value cases. Same method as ../../data/second_look_2026-12-30.py, so the banks can be compared.
Run: python3 roa_and_cases_2026-12-30.py   (writes roa_clean_2026-12-30.csv next to it). USD millions unless noted."""
import csv, importlib.util, pathlib, statistics as s
here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("second", here.parents[1] / "data" / "second_look_2026-12-30.py")
second = importlib.util.module_from_spec(spec); spec.loader.exec_module(second)
T0, T1 = 0.35, 0.22      # tax on one-time items before / after the 2018 tax cut [Guess]
# year: net income, average assets, pre-tax one-time items (gain +, cost -), after-tax items, net charge-offs, average loans, set aside, what they are
Y = {
2007:(24.052,1414,0,0.648,2.278,1159,3.525,"deferred tax correction +0.6"),
2008:(21.676,1568,-0.607-0.866,0,2.119,1296,4.050,"bank shares written down -0.6; bank stake -0.9"),
2009:(16.308,1717,-0.786-0.339+0.711,0,8.156,1392,12.775,"special FDIC charge -0.8; securities -0.3; private fund +0.7 (the 4.1 fraud loan stays in)"),
2010:(22.953,1847,0.159+0.606,0,5.926,1469,11.469,"securities +0.2; private fund +0.6"),
2011:(23.604,1960,-0.380-0.404,0.7,8.398,1530,12.600,"write-down -0.4; private fund -0.4; tax catch-up +0.7"),
2012:(25.801,2071,-1.060+0.637,0,9.364,1564,11.500,"loan prepayment penalty -1.1; private fund +0.6"),
2013:(27.170,2233,0,-1.117,9.909,1657,6.550,"Oldham costs, bargain gain, bond issue costs: company's own clean figure 28.3"),
2014:(34.822,2398,0,0,3.202,1768,-0.400,"reserve release, left in"),
2015:(37.187,2574,-0.103,0,3.229,1915,0.750,""),
2016:(41.027,2886,0,0,1.434,2160,3.000,""),
2017:(38.043,3038,-0.232,-5.9,1.672,2309,2.550,"tax-law change -5.9"),
2018:(55.517,3160,-0.312,0,2.056,2504,2.705,"tax rate cut from here on"),
2019:(66.067,3481,0,3.6,-0.257,2703,1.000,"Kentucky tax-law change, net of deal costs +3.6 (company figure)"),
2020:(58.869,4218,13.6,1.5,1.645,3305,18.418,"pandemic loan income +13.6; Kentucky tax +1.5 (the large set-aside is left in)"),
2021:(74.645,5627,22.0-19.025-7.4-0.474,0,6.176,3951,-0.753,"pandemic loan income +22.0; deal costs -19.0; day-one loan reserve -7.4"),
2022:(92.972,7439,-19.5-4.4+4.369-0.870,0,-0.001,4819,10.257,"deal costs -19.5; day-one loan reserve -4.4; buildings +4.4; Landmark sale -0.9"),
2023:(107.748,7776,0.487,0,6.628,5423,13.796,"Visa +0.5"),
2024:(114.539,8377,0,0,1.231,6086,9.725,""),
2025:(140.150,9140,0.628,0,0.626,6799,6.700,"old interest on a repaid loan +0.6"),
}
PEER={2008:-0.24,2009:-0.35,2010:0.18,2011:0.76,2012:1.12,2013:1.13,2014:1.04,2015:1.03,2016:0.96,2017:1.01,2018:1.27,2019:1.26,2020:1.04,2021:1.34,2022:1.27,2023:1.12,2024:1.09,2025:1.25}  # FDIC, US banks of $1-10bn, from the City Holding study
rows=[]
for y,(ni,aa,pre,aft,nco,al,prov,why) in Y.items():
    t=T0 if y<2018 else T1
    clean=ni-pre*(1-t)-aft
    rows.append([y,ni,round(ni/aa*100,2),round(clean,1),round(clean/aa*100,2),PEER.get(y),nco,round(nco/al*100,2),prov,round(prov/al*100,2),why])
with (here/"roa_clean_2026-12-30.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["year","net_income","roa_reported_pct","net_income_without_one_time","roa_without_one_time_pct","banks_1_10bn_roa_pct","net_charge_offs","net_charge_offs_pct","set_aside","set_aside_pct_of_average_loans","one_time_items"]); w.writerows(rows)
for r in rows: print(r[:10])
for a,b in ((2008,2012),(2008,2025),(2016,2025)):
    q=[r for r in rows if a<=r[0]<=b]; L=sum(Y[r[0]][5] for r in q)
    print(a,b,"ROA avg %.2f mid %.2f min %.2f | clean avg %.2f mid %.2f min %.2f | peers %.2f | lost %.3f%% | set aside weighted %.3f%% simple %.3f%%"%(
      s.mean(r[2] for r in q),s.median(r[2] for r in q),min(r[2] for r in q),s.mean(r[4] for r in q),s.median(r[4] for r in q),min(r[4] for r in q),s.mean(r[5] for r in q),
      sum(r[6] for r in q)/L*100,sum(r[8] for r in q)/L*100,s.mean(r[9] for r in q)))
# 20-cent test, per share, after the 2016 split (2015-24 earned, paid; profit gained by 2025)
eps=[1.65,1.80,1.66,2.42,2.89,2.59,2.97,3.21,3.67,3.89]; div=[.64,.72,.80,.96,1.04,1.08,1.10,1.14,1.18,1.22]; kept=sum(eps)-sum(div)
print("earned %.2f paid %.2f kept %.2f"%(sum(eps),sum(div),kept),"cents per kept dollar: 2025 %.1f, last 12 months %.1f, normal %.1f"%tuple((e-1.65)/kept*100 for e in (4.75,5.19,4.38)))
# growth
g=lambda a,b,n:(b/a)**(1/n)-1
print("EPS 2018-25 %.1f%%, 2019 without tax help (2.73) to 2025 %.1f%%, 2.42 in 2018 to normal 4.38 %.1f%%"%tuple(100*x for x in (g(2.42,4.75,7),g(2.73,4.75,6),g(2.42,4.38,8))))
print("tangible book 2015-25 %.1f%%; without bond losses 2020-Sep 26 %.1f%%"%(100*g(12.70,29.50,10),100*g(18.39,(1267.27-270.63+74.74)/31.066,5.75)))
# balance sheet Sep 30, 2026
SH, ASSETS, EA, LOANS = 31.2, 10217, 9474, 7988
TBV=1267.27-239.862-30.770; CAP=TBV+74.737
rwa=1078.0/.1219
print("tangible book %.1f (%.2f a share), before bond losses %.1f (%.2f)"%(TBV,TBV/31.066,CAP,CAP/31.066),"| core capital after all bond losses %.2f%%"%((1078.0-78.772-22.623*.78)/rwa*100))
print("property let, building and apartments / total capital %.0f%%; building alone %.0f%%"%((1542.7+549.1+765.6)/1184.2*100,765.6/1184.2*100))
pre=[ (92.604+27.633-64.114+.678), (87.828+26.747-63.806+2.283), (78.421+24.594-55.242), (79.250+25.128-54.806)]
print("profit before losses, last 12 months %.1f; stress loss 3%% of loans %.1f; reserve 107.9 -> left %.1f before reserve, %.1f after it"%(sum(pre),LOANS*.03,sum(pre)-LOANS*.03,sum(pre)-LOANS*.03+107.9))
# purchases: yearly profit on price paid at closing plus deal costs after tax
print("Field & Main: %.1f%% on price now, %.1f%% on price and deal costs with the promised cost cuts"%(3.2*4/112.2*100,(3.2*4+5*.78)/(112.2+16.9*.78)*100))
print("Kentucky Bancshares: %.1f%% before cost cuts, %.1f%% with them, on price and deal costs"%tuple(100*((20.0+7.0-15.3)*12/7+x)*.78/(232.9+18.1*.78) for x in (0,.265*26.2)))
# wealth: client money fell 19% in 2008 and 14% from March to September 2022
for f in (.15,.20,.30): print("client money -%d%%: fees -%.1f, profit after tax -%.1f, a share -%.2f"%(f*100,51.4*f,51.4*f*.78,51.4*f*.78/SH))
# ---- cases: margin, fees after the card-fee cap, costs, loss rate, growth 1-5, 6-10, after, share of bond income counted
SHORT=(723.0+180.8)*(.050-.0214); TE=.35; TAX=.22; AMORT=30.77*.78/SH*.75   # deposit and client lists are written off without using cash; three quarters of the after-tax sum as today's value
C={"weak":(.0340,95,252,.0040,.03,.03,.025,0),"base":(.0370,98.5,250,.0030,.06,.05,.03,.5),"good":(.0385,102,250,.0020,.08,.06,.03,1)}
for n,(m,fee,cost,loss,g1,g2,gt,sh) in C.items():
    b4=EA*m-TE+fee-cost; p=(b4-LOANS*loss)*(1-TAX)
    f=lambda r,q=sh:second.value(p,SH,CAP,g1,g2,gt,r,SHORT,6,q,TAX)+AMORT
    print(f"{n}: before losses {b4:.1f}, losses {LOANS*loss:.1f}, profit {p:.1f}, EPS {p/SH:.2f}, ROA {p/ASSETS:.2%}, on capital {p/CAP:.1%}, on book {p/1267.27:.1%}; 9% {f(.09):.1f} 10% {f(.10):.1f} 10.5% {f(.105):.1f} 11% {f(.11):.1f}; no bond income {f(.10,0):.1f}; return at 65.25 {second.yearly_return(65.25,f):.1%}")
m,fee,cost,loss,g1,g2,gt,sh=C["base"]; p=(EA*m-TE+fee-cost-LOANS*loss)*(1-TAX)
for a,b in ((.04,.04),(.05,.04),(.06,.05),(.07,.06),(.08,.06)): print("growth",a,b,"-> %.1f"%(second.value(p,SH,CAP,a,b,.03,.10,SHORT,6,.5,TAX)+AMORT))
for mm in (.0350,.0360,.0370,.0380,.0388):
    q=(EA*mm-TE+fee-cost-LOANS*loss)*(1-TAX); print("margin %.2f%% EPS %.2f value %.1f"%(mm*100,q/SH,second.value(q,SH,CAP,g1,g2,gt,.10,SHORT,6,.5,TAX)+AMORT))
print("formula: %.2f times book = %.1f"%(((p/1267.27)-.03)/.07,((p/1267.27)-.03)/.07*40.79))
# loan growth, FDIC net loans 2015-end to Sep 2026 and last 12 months
L={"SYBT":(2017384,6843341,7888909),"LKFN":(3040613,5181176,5613442),"GABC":(1560671,5712506,5916143),"CHCO":(2842384,4392559,4534469),"RBCAA":(3304376,5241879,5361800),"CTBI":(2839039,4735263,5237959),"FFIN":(3308716,8163682,8450417),"ONB":(6910822,47476078,50598861),"PRK":(4974454,7900864,9662893)}
for k,(a,b,c) in L.items(): print(k,"%.1f%% a year since 2015, %.1f%% last year"%(100*g(a,c,10.75),100*(c/b-1)))
