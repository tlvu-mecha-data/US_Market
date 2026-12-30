#!/usr/bin/env python3
"""RLI claims by accident year. USD thousands, net of reinsurance. Source: 10-K FY2025 note 5 (and FY2022 for the comparison at the same age).
Columns: first booked, booked at Dec 2025, IBNR at Dec 2025, paid to Dec 2025. Company's average payout by age. Run: python3 claims_2026-12-30.py"""
AY = list(range(2016, 2026))
G = {
 "primary":     dict(first=[101950,119741,141513,146011,145171,142797,155203,152443,160008,163478], now=[77108,93142,119149,113624,112488,124464,148462,146247,152141,163478], ibnr=[3277,4026,7601,12626,20297,30771,48428,70492,91774,131254], paid=[72502,83291,106039,95875,84827,82892,76275,52452,36872,12659], tot=(1250303,703684), pay=[12.3,13.7,12.6,14.6,12.5,9.4,6.6,4.2,3.1,1.3]),
 "excess":      dict(first=[56341,62863,69362,88078,107579,136433,153895,177328,225747,276051], now=[26610,37767,42267,64792,70950,114447,146752,185656,216555,276051], ibnr=[1732,2612,7036,14275,29836,39276,57227,74782,112188,228841], paid=[21269,30622,32241,45057,36232,69360,71225,72609,43197,5999], tot=(1181847,427811), pay=[3.9,14.6,13.9,12.4,9.1,7.0,8.7,8.8,4.8,0.3]),
 "claims made": dict(first=[59992,60572,66128,62918,60278,51219,58289,54679,58153,52488], now=[61983,59736,51972,42391,38324,34785,43446,45989,53050,52488], ibnr=[1125,1861,1815,5490,6333,8437,16236,20315,28323,37038], paid=[60112,55750,39398,34884,27320,18032,20487,11354,8735,2437], tot=(484164,278509), pay=[3.8,14.6,14.4,15.2,15.0,7.4,6.6,4.8,1.7,3.4]),
 "transport":   dict(first=[50430,55640,57597,58297,43573,51322,60862,66863,86321,84691], now=[56424,47285,36381,46722,28070,55349,57378,71443,80414,84691], ibnr=[505,562,691,1194,1584,5301,8108,14668,26140,32118], paid=[55510,45552,34530,43734,24426,44696,39366,34355,22006,7048], tot=(564157,351223), pay=[13.3,17.1,17.1,18.0,12.4,8.5,6.1,3.0,1.4,0.5]),
}
# IBNR and booked at Dec 2022, accident years 2017-22, for the same groups
I22 = {"primary":[10770,21681,38075,60440,81085,119846],"excess":[13877,22833,38161,61116,81568,107953],"claims made":[4455,10412,16958,29739,32103,43827],"transport":[1480,2428,4182,5844,14902,14645]}
B22 = {"primary":[90344,114414,109051,122785,128483,155203],"excess":[41620,49861,80147,90274,136354,153895],"claims made":[61546,47692,46500,46853,45854,58289],"transport":[46742,35442,41925,27665,51581,60862]}
CAS = [454.8,478.6,523.5,558.5,569.5,633.6,711.8,758.3,852.8,954.0]           # casualty premiums earned, USD m
EXC = [111.1,115.5,124.4,140.5,178.2,219.4,253.9,286.2,354.8,447.4]           # commercial excess + personal umbrella
if __name__ == "__main__":
    for g,d in G.items(): assert (sum(d["now"]),sum(d["paid"]))==d["tot"], (g,sum(d["now"]),sum(d["paid"]))
    print("table totals agree\n\nall casualty, % of premiums: year | first booked | now | reported so far")
    for i,a in enumerate(AY):
        f,n,b=(sum(d[k][i] for d in G.values())/10/CAS[i] for k in("first","now","ibnr")); print(a,round(f,1),round(n,1),round(n-b,1))
    print("\nexcess and umbrella, % of premiums: year | first | now | reported so far")
    for i,a in enumerate(AY): d=G["excess"]; print(a,*(round(x/10/EXC[i],1) for x in(d["first"][i],d["now"][i],d["now"][i]-d["ibnr"][i])))
    print("\nsame age, reported and IBNR as % of premiums: end 2022 against end 2025")
    for lab,P,gs in(("casualty",CAS,list(G)),("excess",EXC,["excess"])):
        for age in range(1,7):
            a22,a25=2023-age,2026-age; i,j=a22-2016,a25-2016
            ib22=sum(I22[g][a22-2017] for g in gs)/10/P[i]; r22=sum(B22[g][a22-2017] for g in gs)/10/P[i]-ib22
            ib25=sum(G[g]["ibnr"][j] for g in gs)/10/P[j]; r25=sum(G[g]["now"][j] for g in gs)/10/P[j]-ib25
            print(f"  {lab} age {age}: AY{a22} reported {r22:.1f} IBNR {ib22:.1f} | AY{a25} reported {r25:.1f} IBNR {ib25:.1f}")
    print("\nrough check, paid so far / company's average payout by age, against booked (USD m; + = booked is short), accident years 2019-24")
    T=0
    for g,d in G.items():
        s=0
        for i in range(3,9):
            c=sum(d["pay"][:10-i])/100; s+=d["paid"][i]/c-d["now"][i]
        T+=s; print(f"  {g}: {s/1e3:+.0f}")
    print(f"  casualty together: {T/1e3:+.0f}")
