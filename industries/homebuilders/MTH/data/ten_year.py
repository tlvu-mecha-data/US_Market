"""Meritage Homes (MTH) ten-year figures and the sums quoted in research.md. USD millions unless noted; shares and per-share
figures adjusted for the 2-for-1 split of 2 Jan 2025.
Source: 10-K FY2015-FY2025, Q4 releases, 10-Q Q3 2026; 10-K FY2005-12 for the slump (sec.gov). Year-end prices: Webull."""
Y    = list(range(2015, 2026))
HOMES= [6522,7355,7709,8531,9267,11834,12801,14106,13976,15611,15026]
HREV = [2531.6,3003.4,3186.8,3474.7,3604.6,4464.4,5094.9,6207.5,6056.8,6341.5,5763.6]
GM   = [19.0,17.6,17.6,18.2,18.9,22.0,27.8,28.6,24.8,24.9,19.7]                 # home margin %, after write-offs
INTC = [44.4,58.2,64.8,74.6,81.9,87.2,65.2,56.6,63.4,53.6,51.4]                 # interest that sits inside building costs
SELL = [188.4,215.1,221.6,241.9,246.7,287.9,285.4,323.3,384.9,409.1,404.4]
GNA  = [112.8,123.8,124.0,138.5,146.1,159.0,181.4,193.0,231.7,230.9,211.8]
PRE  = [189.5,218.1,247.5,283.3,302.9,533.6,954.8,1289.3,949.4,1002.9,584.6]
NI   = [128.7,149.5,143.3,227.3,249.7,423.5,737.4,992.2,738.7,786.2,453.0]
EPS  = [1.54,1.78,1.70,2.79,3.21,5.50,9.65,13.37,9.96,10.72,6.35]
CFO  = [-3.3,-103.4,-87.1,262.2,346.8,530.4,-152.1,405.3,355.6,-227.6,118.3]
CAPEX= [16.1,16.7,18.1,33.4,24.4,19.9,25.7,27.0,38.2,28.7,25.7]
JV   = [.5,7.2,.7,.8,1.1,0,1.7,5.8,6.0,18.5,32.7]
SBC  = [15.8,13.7,12.1,17.2,19.6,20.0,20.1,22.3,22.5,25.8,19.7]
DIV  = [0,0,0,0,0,0,0,0,39.5,108.6,121.1]
BUY  = [0,0,0,100.0,16.0,69.6,61.0,109.3,59.1,125.9,295.0]
BSH  = [0,0,0,5.168,.618,2.20,1.28,2.33,.88,1.465,4.290]
EQ   = [1258.9,1421.5,1576.8,1720.8,1974.0,2347.9,3044.4,3949.6,4611.9,5141.6,5195.6]
SH   = [79.34,80.06,80.66,76.15,76.40,75.0,74.7,73.1,72.85,71.92,68.17]
RE   = [2098,2422,2731,2743,2744,2778.0,3734.4,4358.3,4721.3,5728.8,5987.1]     # land and houses
LOTS = [27785,29815,34319,34553,41399,55502,75049,63182,64313,85613,77625]
OWN  = [19208,19380,23387,24009,26021,32768,48554,46317,46294,53335,55861]
# last 12 months to 30 Sep 2026 = FY2025 - 9M 2025 + 9M 2026
T = dict(hrev=5763.6-4357.1+3658.1, homes=15026-11271+9879, ni=453.0-369.0+213.7, pre=584.6-481.5+277.9, intc=51.4-37.2+41.1)
EQ_NOW, RE_NOW, SH_NOW, DIV9, BUY9, BSH9 = 5044.4, 6014.5, 64.42, 94.2, 285.0, 4.10
# slump: write-downs of land, options and land partnerships 2006-11; land and houses at end 2006; book value per share, split-adjusted
WD, RE06, BPS06, BPS11 = [78.3,398.3,263.4,129.0,6.7,15.3], 1531, 38.50/2, 15.05/2
s = sum
if __name__ == "__main__":
    print("last 12 months", {k: round(x, 1) for k, x in T.items()}, "pretax/home $k %.1f" % (1000*T['pre']/T['homes']))
    print("pretax/home $k", [round(1000*a/b, 1) for a, b in zip(PRE, HOMES)])
    print("ROE start equity %", [round(100*NI[i]/EQ[i-1], 1) for i in range(1, 11)], "last 12m on Sep 2025 equity ~5,290: %.1f" % (100*T['ni']/5290))
    print("selling+office %", [round(100*(a+b)/c, 1) for a, b, c in zip(SELL, GNA, HREV)])
    pre_i = [g + 100*i/r for g, i, r in zip(GM, INTC, HREV)]
    now = 100*T['intc']/T['hrev']
    print("margin before interest %", [round(x, 1) for x in pre_i], "| interest today %.1f%% of sales" % now)
    print("  2015-19 avg %.1f -> %.1f at today's interest; 2015-20 avg %.1f -> %.1f" % (s(pre_i[:5])/5, s(pre_i[:5])/5-now, s(pre_i[:6])/6, s(pre_i[:6])/6-now))
    print("land and houses per $ of home sales", [round(a/b, 2) for a, b in zip(RE, HREV)], "avg %.2f" % (s(a/b for a, b in zip(RE, HREV))/11), "now %.2f" % (RE_NOW/T['hrev']))
    free = s(CFO[1:]) - s(CAPEX[1:]) - s(JV[1:])
    print("2016-25: NI %.0f CFO %.0f capex %.0f JV %.0f left %.0f = %.0f%%; dividends %.0f buybacks %.0f; stock pay %.0f" % (s(NI[1:]), s(CFO[1:]), s(CAPEX[1:]), s(JV[1:]), free, 100*free/s(NI[1:]), s(DIV), s(BUY), s(SBC[1:])))
    kept = s(NI[1:]) - s(DIV) - s(BUY); k2 = kept + 213.7 - DIV9 - BUY9
    print("kept to FY25 %.0f -> +%.0f = %.1fc; kept to Sep 26 %.0f -> +%.0f = %.1fc; normal 365 -> %.1fc" % (kept, NI[-1]-NI[0], 100*(NI[-1]-NI[0])/kept, k2, T['ni']-NI[0], 100*(T['ni']-NI[0])/k2, 100*(365-NI[0])/k2))
    print("buybacks 2018 to Sep 26 $%.0fM, %.1fM shares, $%.1f; since 2024 $%.0fM at $%.1f" % (s(BUY)+BUY9, s(BSH)+BSH9, (s(BUY)+BUY9)/(s(BSH)+BSH9), BUY[-1]+BUY[-2]+BUY9, (BUY[-1]+BUY[-2]+BUY9)/(BSH[-1]+BSH[-2]+BSH9)))
    print("slump write-downs $%.0fM = %.0f%% of 2006 land and houses; book/share %.2f -> %.2f (%.0f%%)" % (s(WD), 100*s(WD)/RE06, BPS06, BPS11, 100*(BPS11/BPS06-1)))
    print("lots owned %", [round(100*a/b) for a, b in zip(OWN, LOTS)])
