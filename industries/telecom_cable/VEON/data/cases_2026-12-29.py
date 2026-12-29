"""VEON cases, 2026-12-29. USD millions unless noted; shares in millions of ADS (1 ADS = 25 ordinary). Run: python3 cases_2026-12-29.py"""
PRICE = 75.305                                   # Dec 29, 2026 close (Webull)

# ---- shares
ord_sep = 1699.77                                # outside treasury, Sep 30, 2026
spent_after = 306 - 126                          # 2026 buybacks announced Dec 29 less those booked by Sep 30
bought_after = spent_after / (218.8 / 2.9)       # at the programme's average price per ADS
basic = ord_sep / 25 - bought_after
dil = 1.5                                        # Q3 diluted average less basic average: promised shares, warrants
SH = basic + dil
print(f"ADS out ~{basic:.1f}M, diluted ~{SH:.1f}M; programme average ${218.8/2.9:.0f}; LetterOne {(840.6-12.25-20.706)/25/basic:.1%} of shares outside treasury")
print(f"market value {PRICE*SH:,.0f}")

# ---- cash that is really free, and debt, outside Ukraine
cash = 2033 - 532 - 444                          # less Pakistani bank customers' money, less Ukraine
cash -= 47                                       # Kyivstar's money abroad is inside the Kyivstar value
loans = 3286 - 25                                # loans and bonds, less Kyivstar's own; rents are paid in owner cash, not counted here
after = {"buyback after Sep 30": spent_after, "Perfectum": 207, "OLX Kazakhstan": 75, "Abu Dhabi partner promise": 18, "JungoTV cash": 5}
DEBT = loans - cash + sum(after.values()) - 74   # 74 still to come from the Pakistani tower sale
print(f"free cash outside Ukraine {cash:,}; loans {loans:,}; spent since {sum(after.values()):.0f}; net debt {DEBT:,.0f}")

# ---- owner cash of everything outside Ukraine, 12 months to Sep 2026
REV, EB, HQ = 4950 - 1332, 860 + 373 + 196 + 124, 104
RENT = 480 - 45                                  # group rent cost less Ukraine's to outsiders
CAPEX = .154 * REV
LIC = 130                                        # known licence bills outside Ukraine since 2013, about 1,770 with Bangladesh, a year
TAX, MIN = 190, 45                               # group tax expense ~265 less Kyivstar 78; Kazakh and insurance partners
now = EB - RENT - HQ - CAPEX - LIC - TAX - MIN
print(f"outside Ukraine: EBITDA {EB} - rents {RENT} - head office {HQ} - network {CAPEX:.0f} - licences {LIC} - tax {TAX} - partners {MIN} = {now:.0f} before interest")
print("check: whole-group free cash without asset sales, 12 months ~205, less Kyivstar 286 =", 205 - 286, "after interest of ~", 123 + 130)

def rest(g1, g2, m5, cap, rate, mult, lic=LIC, hq_g=.02):
    """ten years of owner cash, then sold at mult x"""
    pv, rev, m0 = 0, REV, (EB - RENT) / REV
    for t in range(1, 11):
        rev *= 1 + (g1 if t <= 5 else g2)
        m = m0 + (m5 - m0) * min(t, 5) / 5
        c = cap if t > 2 else .154
        pre = rev * m - HQ * (1 + hq_g) ** t
        tax = .37 * (rev * m - .125 * rev - 170 * (1 + g1 / 2) ** t)
        f = pre - c * rev - lic * (1.02 ** t) - tax - MIN * rev / REV
        pv += f / (1 + rate) ** t
        if t in (1, 5, 10): print(f"     year {t}: revenue {rev:,.0f}, after rents {rev*m:,.0f}, owner cash {f:,.0f}")
    print(f"     sold in year 10 for {f*mult:,.0f} = {f*mult/pre:.1f}x profit before depreciation after rents")
    return pv + f * mult / (1 + rate) ** 10

K = 192.967 - 2.35                               # Kyivstar shares after the JungoTV deal
CASES = {  # Kyivstar per share from its own study; towers in Ukraine; rest; deals at cost share
 "weak":   (3.13, 60, dict(g1=.02, g2=.02, m5=.30, cap=.150, rate=.12, mult=7), .5),
 "normal": (10.43, 185, dict(g1=.07, g2=.05, m5=.325, cap=.145, rate=.12, mult=10), 1),
 "good":   (19.04, 350, dict(g1=.11, g2=.07, m5=.345, cap=.140, rate=.12, mult=12), 1)}
for n, (k, tow, r, d) in CASES.items():
    v = rest(**r); eq = k * K + tow + v + d * 282 - DEBT
    print(f"{n}: Kyivstar {k*K:,.0f} + towers {tow} + rest {v:,.0f} + new deals {d*282:.0f} - debt {DEBT:,.0f} = {eq:,.0f} = ${eq/SH:.2f}\n")
# ---- second look: profit
clean = 400
kyiv = 351 * .826
print(f"clean yearly profit {clean} = ${clean/SH:.2f}/ADS, {PRICE*SH/clean:.1f}x; Kyivstar's part {kyiv:.0f} = {kyiv/clean:.0%}; rest {clean-kyiv:.0f}")
for m in (8, 10, 12): print(f"  Kyivstar at study value + rest profit x{m}: ${(10.43*K + 185 + (clean-kyiv)*m)/SH:.2f}")
# ---- third look: rivals' prices
for m in (4, 4.7, 5.2):
    eq = (EB - HQ) * m - (1876 - 196) - DEBT - 282*0 + 12.24 * K + 185 - 350
    print(f"  rest at {m}x with rents as debt + Kyivstar at market: ${eq/SH:.2f}")
print("market price implies for the rest:", round(PRICE*SH + DEBT - 12.24*K - 185), "=", round((PRICE*SH + DEBT - 12.24*K - 185 + 1680 + 350)/(EB-HQ), 1), "x EBITDA with rents as debt and partners")

# ---- fair value used: halfway between owner cash (normal) and ten times profit
import io, contextlib
def eq(g1=.07, g2=.05, m5=.325, cap=.145, rate=.12, mult=10, k=10.43, tow=185, lic=LIC, extra=0):
    with contextlib.redirect_stdout(io.StringIO()):
        return (k*K + tow + rest(g1, g2, m5, cap, rate, mult, lic) + 282 - DEBT - extra) / SH
a, b = eq(), (10.43*K + 185 + (clean-kyiv)*10)/SH
FAIR = (a + b) / 2
print(f"\nFAIR ({a:.2f} + {b:.2f})/2 = {FAIR:.2f}; less 45% = {FAIR*.55:.2f}; less 40% {FAIR*.6:.2f}; less 30% {FAIR*.7:.2f}")
for g in (.03, .05, .07, .09, .11, .13): print(f"  growth {g:.0%} for five years, then {max(.02,g-.02):.0%}: ${eq(g1=g, g2=max(.02, g-.02)):.2f}")
for r in (.10, .12, .14): print(f"  rate {r:.0%}: ${eq(rate=r):.2f}")
for c in (.125, .135, .145, .155, .165): print(f"  network spending {c:.1%}: ${eq(cap=c):.2f}")
for k in (0, 7.05, 10.43, 12.24, 19.04): print(f"  Kyivstar at ${k}: ${eq(k=k):.2f}")
print("each 10% chance of losing Kyivstar costs", round((10.43*K+185)*.1/SH, 2))
kept = 415 + 532 + 408 - 8 - 105 - 126
print("kept 2024-Sep 2026", kept, "clean profit 307 ->", clean, "=", round((clean-307)/kept*100), "cents per dollar")
clean_op = (1439-1118+1060) - (402-401+86)
cap_ = 1651+398+3286+1876-1010-444-47
print("clean operating profit 12m", clean_op, "after 30% tax on capital", cap_, f"{clean_op*.7/cap_:.0%}; with currency losses of 6,200 put back {clean_op*.7/(cap_+6200):.0%}")
print("Kyivstar stake at market", round(K*12.24), round(K*12.24/SH,1), "a share; study", round(K*10.43), round(K*10.43/SH,1))
print("rest EBITDA 2020 1,173 (4 countries) -> 2025 1,461 -> 12m 1,553:", f"{(1461/1173)**.2-1:.1%}", f"{(1553/1173)**(1/5.75)-1:.1%}")
print("same five countries 2014", 386+484+349+219+461, "-> 12m", 860+723+373+196+124)
