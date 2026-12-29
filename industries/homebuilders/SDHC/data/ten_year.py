"""Smith Douglas Homes (SDHC) figures and the sums quoted in research.md. USD millions unless noted.
Source: prospectus of 10 Jan 2024 (2021, 2022), 10-K FY2023, FY2024, FY2025, 10-Q Q2 and Q3 2026, releases (sec.gov).
Nothing before 2021 is published except 2015 homes (526) and revenue (109.3). Before 2024 the company paid no income tax itself."""
Y    = [2021, 2022, 2023, 2024, 2025]
HOMES= [1848, 2200, 2297, 2867, 2908]
REV  = [518.9, 755.4, 764.6, 975.5, 971.1]
GP   = [122.9, 222.8, 216.3, 255.5, 212.2]
SGA  = [64.2, 83.3, 92.4, 136.4, 139.8]
PRE  = [62.5-5.1, 140.4, 123.2, 116.9, 70.9]      # 2021 without the forgiven $5.1M pandemic loan
EQ   = [74.0, 95.5, 164.5, 208.9, 401.7, 444.1]   # end 2020 ... end 2025; 2023 = 164.5 + 123.2 - 78.8 (ours)
CFO  = [30.9, 132.1, 76.3, 19.1, -31.3]
DIST = [41.0, 71.4, 78.8, 40.0, 28.4]             # paid to the founders' side
TAX  = [.255, .255, .255, .246, .246]
# quarters Q1 25 ... Q3 26
QREV=[224.7,223.9,262.0,260.4,206.4,273.0,262.5]; QGP=[53.5,51.9,55.1,51.6,40.5,47.9,42.8]; QSGA=[33.0,34.7,36.1,36.0,35.9,41.9,40.4]
QHOMES=[671,669,788,780,624,839,831]; QPRE=[19.6,17.2,17.2,16.9,4.3,1.9,3.3]
N9 = dict(rev=742.0, homes=2294, pre=9.5, gp=131.2, sga=118.2); P9 = dict(rev=710.7, homes=2128, pre=54.0, gp=160.6, sga=103.8)
if __name__ == "__main__":
    for i, y in enumerate(Y):
        n = PRE[i]*(1-TAX[i])
        print(y, "margin %.1f%% overhead %.1f%% gap %.1f | pretax/home $%.0f | full-tax profit %.1f | on start equity %.0f%%" % (100*GP[i]/REV[i], 100*SGA[i]/REV[i], 100*(GP[i]-SGA[i])/REV[i], 1e6*PRE[i]/HOMES[i], n, 100*n/EQ[i]))
    t = {k: dict(rev=971.1, homes=2908, pre=70.9, gp=212.2, sga=139.8)[k]-P9[k]+N9[k] for k in N9}
    tn = t["pre"]*(1-.272)
    print("TTM", {k: round(v, 1) for k, v in t.items()}, "margin %.1f overhead %.1f; full-tax profit %.1f, on Sep 2025 equity ~433: %.1f%%; pretax/home $%.0f; write-offs in TTM 12.8+ -> %.1f" % (100*t["gp"]/t["rev"], 100*t["sga"]/t["rev"], tn, 100*tn/433, 1e6*t["pre"]/t["homes"], t["pre"]+10.2))
    print("2024 on equity with the IPO money from day one: %.0f%%" % (100*116.9*.754/(208.9+125.2)))
    print("quarters margin", [round(100*a/b, 1) for a, b in zip(QGP, QREV)], "overhead", [round(100*a/b, 1) for a, b in zip(QSGA, QREV)])
    print("equity end 2021 95.5 -> Sep 2026 436.7: +%.0f; full-tax profit 2021 %.1f -> normal 45.8: %.1f cents per dollar added; -> TTM %.1f cents" % (436.7-95.5, PRE[0]*.745, 100*(45.8-PRE[0]*.745)/(436.7-95.5), 100*(tn-PRE[0]*.745)/(436.7-95.5)))
    print("cash from operations 2021-25 %.0f, 9M26 -28.5; to founders %.0f by end 2023, %.0f by Sep 2026 (+47.6 at the IPO)" % (sum(CFO), sum(DIST[:3]), sum(DIST)+9.5))
    print("lots+houses+deposits per $ of sales: end 2024 %.2f, end 2025 %.2f, Sep 2026 %.2f" % ((277.8+103)/975.5, (298.6+138.8)/971.1, (386.5+140.6)/t["rev"]))
    print("assets per $: 2021 %.2f 2022 %.2f 2025 %.2f Jun 2026 %.2f" % (201.2/518.9, 223.4/755.4, 557.6/971.1, 592.1/1001.9))
    print("unsold: Sep26 %d of 1514 = %.0f%%; Sep25 %d of 1098 = %.0f%%" % (1514-947, 100*567/1514, 1098-760, 100*338/1098))
    print("help per home at 7.4%% of list ~ $%.0f; Q3 25 6.1%% ~ $%.0f" % (316000/(1-.074)*.074, 333000/(1-.061)*.061))
    print("price 6.76: all shares %.0f; EV %.0f = %.2fx sales; / book %.2f; / Class A book %.2f; / normal %.1fx" % (6.76*50.81, 6.76*50.81+101.4+14.5+9.4, (6.76*50.81+125.3)/t["rev"], 6.76*50.81/436.7, 6.76/9.72, 6.76/.88))
    print("sales at 0.54x and 0.8x-1.2x book: %.2f, %.2f, %.2f a share" % ((.54*t["rev"]-125.3)/51.8, .8*436.7/51.8, 1.2*436.7/51.8))
    print("Devon paid 84.9 for 324 homes and 19.3 pretax in 2022: %.1fx; goodwill 25.7" % (84.9/19.3))
