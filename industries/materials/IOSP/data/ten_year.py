"""Innospec: ten-year sums behind research.md. Run: python3 data/ten_year.py  (USD millions; source: 10-Ks FY2015-FY2025, 10-Q Q3 2026)"""
Y = list(range(2015, 2026)) + ["TTM"]
# segment operating income: performance chemicals, fuel, oilfield, octane (leaded motor petrol, ended 2020), corporate
OP = {2015:(16.3,102.1,9.0,24.7,-38.3),2016:(16.0,111.1,-4.7,22.7,-54.9),2017:(32.6,107.7,9.5,26.7,-48.8),2018:(44.7,116.3,22.1,9.9,-52.4),
      2019:(48.7,116.6,39.7,-0.7,-54.4),2020:(54.8,84.5,-9.5,-2.8,-52.2),2021:(70.9,104.6,10.4,0,-55.6),2022:(95.3,121.7,41.7,0,-71.4),
      2023:(54.5,109.7,78.6,0,-81.2),2024:(82.9,129.6,38.8,0,-70.2),2025:(61.0,144.8,23.3,0,-72.8)}
OP["TTM"] = tuple(round(a-b+c,1) for a,b,c in zip(OP[2025],(43.3,107.6,15.1,0,-56.8),(44.0,109.7,21.0,0,-62.5)))
S = {2015:(155.0,532.8,265.0,59.5),2016:(138.7,509.6,191.7,43.4),2017:(419.5,523.8,304.4,59.1),2018:(468.1,574.5,400.6,33.7),2019:(428.7,583.7,479.9,21.0),
     2020:(425.4,512.7,255.0,0),2021:(525.3,618.3,339.8,0),2022:(639.7,730.2,593.8,0),2023:(561.6,695.9,691.3,0),2024:(653.7,701.1,490.6,0),2025:(681.4,701.5,395.1,0)}
S["TTM"] = tuple(round(a-b+c,1) for a,b,c in zip(S[2025],(513.0,507.4,302.0,0),(540.2,548.0,330.0,0)))
print("year  sales  op before one-offs  margin | margins PC fuel oil | without octane")
for y in Y:
    s, o = S[y], OP[y]; print(y, round(sum(s),1), round(sum(o),1), f"{sum(o)/sum(s):.1%}", "|", *(f"{o[i]/s[i]:.1%}" for i in range(3)), "|", round(sum(o)-o[3],1))
for i, n in enumerate(("PC","fuel","oil")):
    m = [OP[y][i]/S[y][i] for y in range(2016,2026)]; print(n, "avg margin 2016-25", f"{sum(m)/10:.1%}", "2019-25", f"{sum(m[3:])/7:.1%}")
# cash 2016-2025
C = dict(ni=[81.3,61.8,85.0,112.2,28.7,93.1,133.0,139.1,35.6,116.6], cfo=[104.5,82.7,104.9,161.6,145.9,93.2,81.7,207.3,184.5,138.3],
 sbc=[3.3,4.1,4.9,6.6,5.8,4.4,6.7,8.0,8.5,8.1], da=[38.1,50.4,49.6,47.6,46.0,42.7,40.1,39.3,43.5,43.6], capex=[16.5,23.3,28.9,29.9,29.7,39.1,39.6,62.1,41.4,50.3],
 soft=[0,4.7,1.2,1.1,0,0,2.7,15.1,20.9,25.2], buyco=[241.4,-2.6,5.4,0,0,0,0,34.7,.2,.7], div=[15.9,18.6,21.7,25.0,25.6,28.8,31.7,35.1,38.8,42.4],
 bb=[6.3,-5.7,-.8+1.1,1.2,-.1,-9.3,3.7,.2,-1.4,23.4])
for k, v in C.items(): print(k, round(sum(v),1), "last five", round(sum(v[5:]),1), "last three", round(sum(v[7:]),1))
f = [a-b-c-d for a,b,c,d in zip(C["cfo"],C["sbc"],C["capex"],C["soft"])]
print("free cash after stock pay", [round(x) for x in f], round(sum(f)), "avg", round(sum(f)/10,1), "last5", round(sum(f[5:])/5,1), "last3", round(sum(f[7:])/3,1))
print("TTM free cash after stock pay", round((138.3-77.9+42.2)-(50.3-35.7+42.4)-(25.2-18.6+5.1)-(8.1-5.0+5.2),1))
kept = sum(C["ni"])-sum(C["div"])-sum(C["bb"]); print("kept", round(kept,1))
EQ=[605.3,653.8,794.3,825.5,918.9,944.9,1033.0,1040.4,1149.6,1216.1,1332.9]
print("ROE start", [f"{n/e:.1%}" for n,e in zip(C["ni"],EQ)], "TTM", f"{140.4/1332.9:.1%}")
for y0,y1 in ((2015,"TTM"),(2016,"TTM"),(2019,"TTM")):
    a,b=sum(OP[y0]),sum(OP[y1]); print("op gain",y0,"->TTM",round(b-a,1),"per $ kept (all ten years)",round((b-a)/kept,3),"after 25.5% tax",round((b-a)*.745/kept,3))
print("without octane 2015->TTM", round((sum(OP['TTM'])-(sum(OP[2015])-24.7))/kept,3))
k19=sum(C["ni"][4:])-sum(C["div"][4:])-sum(C["bb"][4:]); print("kept 2020-25",round(k19,1),"per $",round((sum(OP["TTM"])-sum(OP[2019]))/k19,3))
