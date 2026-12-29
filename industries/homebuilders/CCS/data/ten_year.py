"""Century Communities (CCS) ten-year figures and the sums quoted in research.md. USD millions unless noted.
Source: 10-K FY2014-FY2025, 10-Q Q3 2026, Q3 2026 release (sec.gov). Year-end prices: Webull, dividend-adjusted, put back to the price paid that day
by the ratio of the two series where known (small before 2021, when no dividend was paid: the whole gap is later dividends)."""
Y    = list(range(2014, 2026))
HOMES= [1046,2401,2825,3640,6099,8000,9453,10805,10594,9568,11007,10387]
HREV = [351.8,725.4,978.7,1405.4,2110.1,2481.5,3027.2,4033.0,4393.8,3604.4,4302.6,3926.4]
GM   = [21.4,20.2,19.7,17.9,17.5,17.7,18.4,24.2,24.5,21.2,21.5,17.6]          # home margin %, after write-offs and purchase accounting
ADJ  = [23.4,21.9,21.7,21.4,21.6,20.3,20.8,25.9,26.0,22.5,23.3,19.9]          # the company's own adjusted margin
INTC = [2.4,10.1,19.5,32.9,48.7,61.2,72.0,66.8,54.7,45.9,60.3,60.7]           # interest that sits inside building costs
SGA  = [46.8,87.8,122.2,176.3,264.0,301.5,341.7,389.6,430.7,447.3,516.5,504.9]
PRE  = [31.0,60.3,73.1,84.2,128.5,132.6,270.2,641.1,676.9,350.8,440.1,194.4]
NI   = [20.0,39.9,49.5,50.3,96.5,113.0,206.2,498.5,525.1,259.2,333.8,147.6]
EPS  = [1.03,1.88,2.33,2.03,3.17,3.62,6.13,14.47,15.92,8.05,10.40,4.86]
EQ   = [365.2,409.5,473.6,735.2,859.4,1061.7,1280.7,1764.5,2150.2,2386.9,2620.9,2591.7]
SH   = [20.88,21.30,21.62,29.50,30.16,33.07,33.35,33.76,31.77,31.78,30.96,29.05]
INV  = [556,810,858,1390,1848,1996,1930,2457,2831,3017,None,3361]             # land and houses (2024: page not read)
OWN  = [7001,8995,8663,15752,21010,18714,20801,32855,32112,30623,35756,34800]
CTRL = [4462,4165,9633,15032,16909,20228,29164,47004,21007,43097,44876,26116]
CFO  = [None,-162.7,-45.8,-111.3,-195.6,-68.8,340.6,-201.2,315.3,41.6,125.7,153.1]
CAPEX= [None,5.8,7.8,17.6,15.8,16.1,9.0,8.9,20.2,43.3,39.0,28.8]
RENT = [0,0,0,0,0,0,0,0,30.3,88.5,126.6-91.3,0]                                # rental buildings, less one sale in 2024 (2025 sale is inside operating cash)
REPO = [0,0,0,48.3,56.2,69.5,85.0,72.8,-134.3,41.7,-6.5,56.5]                  # borrowing against mortgages held for sale, which funds part of operating cash use
DEAL = [232.6,0,15,130.0+21+151.9,28.0+94.2,0,0,0,0,0,159.7,0]                 # builders bought, with their debt repaid (15 = guess-free: price paid for half of Wade Jurney)
STOCK= [81.6,0,11.4,98.1+4.18*25.80,30.9,79.1,0,0,0,0,0,0]                     # shares sold, and the 4.18M given for UCP
BUY  = [9.7,0,2.4,0,11.0,1.4,0,0,120.6,19.2,83.8,143.6]
BSH  = [0,0,0,0,.604,0,0,0,2.305,.278,1.028,2.268]
DIV  = [0,0,0,0,0,0,0,15.2,26.0,29.4,32.8,34.7]
SBC  = [2.2,5.2,6.7,9.5,13.7,15.3,18.3,14.4,20.0,36.8,27.9,20.1]
N26  = dict(homes=6961, hrev=2474.1, gp=419.4, sga=362.3, pre=98.2, ni=73.2, intc=45.4, div=27.5, buy=71.2, bsh=1.14, fin=23.7)
N25  = dict(homes=7357, hrev=2815.4, gp=519.2, sga=369.5, pre=147.4, ni=111.6, intc=42.0, fin=11.6)
F25  = dict(homes=10387, hrev=3926.4, gp=.176*3926.4, sga=504.9, pre=194.4, ni=147.6, intc=60.7, fin=19.2)
T    = {k: F25[k] - N25[k] + N26[k] for k in F25}
EQ_NOW, INV_NOW, SH_NOW = 2561.0, 3744.0, 28.265
NORMAL = 183.0
s = sum
if __name__ == "__main__":
    print("last 12 months", {k: round(x, 1) for k, x in T.items()}, "margin %.1f%% sga %.1f%% net %.1f%% pretax/home $k %.1f" % (100*T['gp']/T['hrev'], 100*T['sga']/T['hrev'], 100*T['ni']/T['hrev'], 1000*T['pre']/T['homes']))
    print("net margin %", [round(100*a/b, 1) for a, b in zip(NI, HREV)])
    print("pretax/home $k", [round(1000*a/b, 1) for a, b in zip(PRE, HOMES)])
    print("selling+office %", [round(100*a/b, 1) for a, b in zip(SGA, HREV)])
    print("ROE start equity %", [round(100*NI[i]/EQ[i-1], 1) for i in range(1, 12)], "last 12m on Sep 2025 equity ~2,570: %.1f" % (100*T['ni']/2570))
    print("  avg 2016-19 %.1f; 2020-25 %.1f" % (s(100*NI[i]/EQ[i-1] for i in range(2, 6))/4, s(100*NI[i]/EQ[i-1] for i in range(6, 12))/6))
    pre_i = [g + 100*i/r for g, i, r in zip(GM, INTC, HREV)]
    print("margin before interest, after write-offs %", [round(x, 1) for x in pre_i], "2015-19 avg %.1f, 2015-20 avg %.1f, last 12m %.1f" % (s(pre_i[1:6])/5, s(pre_i[1:7])/6, 100*(T['gp']+T['intc'])/T['hrev']))
    print("equity/share", [round(a/b, 2) for a, b in zip(EQ, SH)], "now %.2f" % (EQ_NOW/SH_NOW))
    print("land and houses per $ of home sales", [round(a/b, 2) if a else None for a, b in zip(INV, HREV)], "avg 2015-25 %.2f" % (s(a/b for a, b in list(zip(INV, HREV))[1:] if a)/10), "now %.2f" % (INV_NOW/T['hrev']))
    print("lots", [a+b for a, b in zip(OWN, CTRL)], "owned %", [round(100*a/(a+b)) for a, b in zip(OWN, CTRL)], "years owned", [round(a/b, 1) for a, b in zip(OWN, HOMES)], "years all", [round((a+c)/b, 1) for a, b, c in zip(OWN, HOMES, CTRL)])
    a = slice(1, 12); b = slice(2, 12)
    for lab, z in (("2015-25", a), ("2016-25", b)):
        free = s(CFO[z]) - s(CAPEX[z]) - s(RENT[z])
        print("%s: NI %.0f CFO %.0f (mortgage borrowing %.0f) capex %.0f rentals %.0f left %.0f = %.0f%%; builders bought %.0f; dividends %.0f buybacks %.0f; shares sold/given %.0f; stock pay %.0f" % (lab, s(NI[z]), s(CFO[z]), s(REPO[z]), s(CAPEX[z]), s(RENT[z]), free, 100*free/s(NI[z]), s(DEAL[z]), s(DIV[z]), s(BUY[z]), s(STOCK[z]), s(SBC[z])))
    put = s(NI[b]) - s(DIV[b]) - s(BUY[b]) + s(STOCK[b]); now = put + N26['ni'] - N26['div'] - N26['buy']
    kept = s(NI[b]) - s(DIV[b]) - s(BUY[b])
    print("kept 2016-25 %.0f (+%.0f new shares): profit +%.0f = %.1fc; to Sep 26 kept %.0f, last 12m +%.0f = %.1fc; normal %.0f -> %.1fc" % (kept, s(STOCK[b]), NI[-1]-NI[1], 100*(NI[-1]-NI[1])/put, now, T['ni']-NI[1], 100*(T['ni']-NI[1])/now, NORMAL, 100*(NORMAL-NI[1])/now))
    print("since 2018 (before the boom): kept %.0f, last 12m +%.0f" % (s(NI[5:])-s(DIV)-s(BUY[5:])+N26['ni']-N26['div']-N26['buy'], T['ni']-NI[4]))
    print("per share: EPS %.2f (2015) -> %.2f last 12m; kept per share ..." % (EPS[1], T['ni']/28.9))
    b22 = s(BUY[8:])+N26['buy']; n22 = s(BSH[8:])+N26['bsh']
    print("buybacks 2022 to Sep 26 $%.0fM for %.1fM shares, $%.1f; average share sold 2014-19: $%.0fM" % (b22, n22, b22/n22, s(STOCK)))
