"""Johnson Outdoors: ten-year sums behind research.md. Run: python3 data/ten_year.py  (USD millions; 10-Ks FY2015-FY2026; years end about 1 October)"""
Y = list(range(2015, 2027))
S = dict(zip(Y, [430.5,433.7,490.6,544.3,562.4,594.2,751.7,743.4,663.8,592.8,592.4,629.0]))
FISH = dict(zip(Y, [262.5,274.9,328.1,391.1,412.1,449.9,553.0,526.6,492.9,452.3,459.2,492.0]))
OP = dict(zip(Y, [17.9,22.9,45.6,63.0,63.8,71.1,111.3,66.3,11.7,-43.5,-16.2,6.1]))
FOP = dict(zip(Y, [26.1,43.1,58.7,83.7,84.1,95.9,122.5,65.4,41.3,-6.6,19.6,42.2]))
# one-offs inside operating profit (+ = add back): FY15 Garmin patent case, FY16 diving goodwill, FY24 fishing goodwill, FY26 tariff refund
ONE = {2015:7.3, 2016:6.2, 2024:11.2, 2026:-15.6}
FONE = {2015:7.3, 2024:11.2, 2026:-12.5}
DC = dict(zip(Y, [-.1,1.1,2.1,1.7,.6,2.5,5.3,-5.9,3.2,7.0,3.4,3.3]))   # gains on the staff savings plan: a cost in operating profit, the same gain sits in other income
C = {y: OP[y] + ONE.get(y,0) + DC[y] for y in Y}
print("year sales fishing% | op clean margin | fishing clean margin")
for y in Y: print(y, S[y], f"{FISH[y]/S[y]:.0%} | {C[y]:.1f} {C[y]/S[y]:.1%} | {(FOP[y]+FONE.get(y,0)):.1f} {(FOP[y]+FONE.get(y,0))/FISH[y]:.1%}")
def avg(ys): return sum(C[y] for y in ys)/sum(S[y] for y in ys)
for n, ys in (("FY17-26", range(2017,2027)), ("without FY20-22", [2017,2018,2019,2023,2024,2025,2026]), ("FY23-26", range(2023,2027)), ("FY17-19", range(2017,2020)), ("FY20-22", range(2020,2023))): print(n, f"{avg(ys):.1%}", "on $629M:", round(avg(ys)*629,1))
NI=[35.2,40.7,51.4,55.2,83.4,44.5,19.5,-26.5,-34.3,8.3]; EQ=[207.5,243.0,279.2,324.5,378.1,458.5,488.0,499.7,463.4,418.4,413.4]
roe=[n/e for n,e in zip(NI,EQ)]; print("ROE start", [f"{r:.1%}" for r in roe], "avg", f"{sum(roe)/10:.1%}")
CFO=[46.4,63.4,45.8,61.5,58.3,-62.1,41.7,41.0,56.2,-9.5]; CX=[11.6,19.2,16.8,15.6,21.4,31.7,22.7,22.0,16.0,23.7]; DIV=[3.6,4.4,5.6,6.8,8.4,12.1,12.6,13.4,13.5,13.7]
DA=[13.1,13.1,14.0,14.9,13.4,14.2,16.3,19.6,20.6,19.8]
print("CFO",round(sum(CFO),1),"capex",round(sum(CX),1),"D&A",round(sum(DA),1),"div",round(sum(DIV),1),"capex last5",sum(CX[5:])/5,"D&A last5",sum(DA[5:])/5)
print("NI",round(sum(NI),1),"kept",round(sum(NI)-sum(DIV),1),"clean op FY16->FY26",round(C[2026]-C[2016],1), "to $20M", round(20-C[2016],1))
print("one customer share", {y: f"{c/S[y]:.1%}" for y,c in {2017:80.8,2018:90.6,2019:93.1,2020:93.5,2021:114.0,2022:97.2,2024:113.5,2025:119.5,2026:120.2}.items()})
sh=10.456; print("net current assets less all debts but staff plan", round((415.7-(202.6-32.7))/sh,2), "leases out", round((415.7-(202.6-32.7-49.4))/sh,2), "tangible book", round((413.4-10.9-8.9)/sh,2), "fire sale", round((127.2*.95+48.8*.85+226.3*.5+98.2*.2-(202.6-32.7))/sh,2))
print("half years: H1", 140.9+194.5, "vs", 107.6+168.3, " H2", 189.7+103.9, "vs", 180.7+135.8)
