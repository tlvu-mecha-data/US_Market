"""Forestar sums from its annual reports (USD millions unless noted). Run: python3 data/ten_year.py"""
# FY: lots, avg price $K, lots to DHI, $ to DHI, revenue, cost of sales, SG&A, pre-tax, net income, equity end, cash from ops, real estate end, interest incurred, interest charged to cost
R = {
 2019:(4132, 84.2, 3728, 311.7, 428.3, 362.7, 28.9, 45.7, 33.0, 808.3,-391.2,1028.9,None,None),
 2020:(10373,84.6,10164, 859.7, 931.8, 813.7, 45.7, 78.1, 60.8, 870.9,-168.4,1309.7,None,None),
 2021:(15915,81.6,14839,1212.2,1325.8,1096.6, 68.4,146.6,110.2,1014.9,-303.1,1905.2,41.5,None),
 2022:(16837,86.3,14895,1230.0,1519.1,1195.1, 93.6,235.8,178.8,1198.3, 108.7,2028.2,32.9,None),
 2023:(14040,90.9,12249,1094.7,1436.9,1132.8, 97.7,221.6,166.9,1368.9, 364.1,1790.3,32.8,None),
 2024:(15068,96.6,13267,1271.4,1509.4,1150.1,118.5,270.1,203.4,1594.1,-158.4,2266.2,32.6,28.1),
 2025:(14240,108.4,11751,1277.6,1662.4,1298.9,154.4,219.3,167.9,1767.9,-197.7,2645.1,45.5,30.7),
 2026:(13545,111.2,11629,1292.2,1635.1,1312.7,151.0,192.1,142.6,1916.2, 289.5,2530.8,49.9,31.5)}
OTHER = {2021:(1076,86.5),2022:(1942,223.7),2023:(1791,181.0),2024:(1801,185.0),2025:(2489,265.6),2026:(1916,214.5)}   # lots, $M; includes lots sold to a lot banker that resells to D.R. Horton
BANK = {2022:(943,131.1),2023:(252,28.2),2026:(146,None)}
eq = 673.3; re0 = 498.0
for y,(l,p,dl,dm,rev,cos,sga,pt,ni,e,cfo,re,ii,ic) in R.items():
    print(y, f"lots {l} DHI {dl/l:.0%} gm {1-cos/rev:.1%} sga {sga/rev:.1%} pretax/lot ${pt/l*1e6:,.0f} NI/start equity {ni/eq:.1%} pretax/avg real estate {pt/((re+re0)/2):.1%} DHI price ${dm/dl*1e6:,.0f}", f"others ${OTHER[y][1]/OTHER[y][0]*1e6:,.0f}" if y in OTHER else "")
    eq = e; re0 = re
for y in (2022,2023): print(y, "others without lot banker $%.0f" % ((OTHER[y][1]-BANK[y][1])/(OTHER[y][0]-BANK[y][0])*1e6))
ni = {y:v[8] for y,v in R.items()}; cfo = {y:v[10] for y,v in R.items()}
print("profit 2019-26", round(sum(ni.values()),1), "cash from operations", round(sum(cfo.values()),1))
print("20-cent test from 2019:", round((ni[2026]-ni[2019])/sum(v for y,v in ni.items() if y>2019),3), "from 2021:", round((ni[2026]-ni[2021])/sum(v for y,v in ni.items() if y>2021),3), "from 2020", round((ni[2026]-ni[2020])/sum(v for y,v in ni.items() if y>2020),3))
print("interest incurred less charged 2024-26", round(sum(R[y][12]-R[y][13] for y in (2024,2025,2026)),1))
print("write-off table, book per share with tax relief / without")
for w in (0,.1,.25,.44): print(f"{w:.0%}", round((1916.2-2530.8*w*.745)/51.07,2), round((1916.2-2530.8*w)/51.07,2))
print("DHI closings on Forestar lots", round(11629/84202,3))
