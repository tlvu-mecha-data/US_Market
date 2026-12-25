"""TIMB cases, 2026-12-25. Reais first, then dollars. Run: python3 cases_2026-12-25.py   (R$ millions unless noted)"""
FX = 5.65                  # R$ per $, Dec 23, 2026 close
SHARES = 2376.8            # million shares: R$435M / R$0.18302 a share (Dec 14, 2026 notice)
ADS = SHARES / 5           # 1 ADS = 5 shares
PRICE = 19.44              # Dec 24, 2026 close

# ---- history: owner cash after network, rents and interest (cash flow statements, 20-F)
#        cfo, capex, lease principal + interest - incentives, loan interest, TFF fee booked in costs but not paid
H = {2018: (6129, 3832, 252, 193, 0), 2019: (7065, 3853, 1586, 97, 0), 2020: (8674, 3891, 1722, 73, 509),
     2021: (10078, 5284, 2013, 79, 534), 2022: (9429 + 2379, 4730, 2870, 158, 550), 2023: (12421, 4504, 3233, 206, 560),
     2024: (12332, 4550, 3209, 144, 563), 2025: (13440, 4541, 3132, 106, 538),
     "TTM Q3 26": (13440 - 9170 + 9522, 4541 - 3195 + 3267, 3132 - (1178 + 1211 - 24) + (1169 + 1398 - 146), 106 - 59 + 102, 540)}
print("owner cash a year (2022 leaves out R$2,379M paid for the 2021 5G duties):")
for y, (c, x, l, i, t) in H.items():
    print(f"  {y}: {c:,} - {x:,} - {l:,} - {i} - {t} = {c - x - l - i - t:,}")

# ---- normal owner cash today, before interest that is not rent (2026 run rate)
EBITDA_AL = 10573 - 8243 / 1.077 + 8243          # 12 months to Sep 2026, after rents
CAPEX, SPECTRUM, LEGAL_WC = 4600, 600, 350       # spectrum: ~R$7.4bn spent 2014-25 without Oi = ~R$620M a year; auditors now want auctions, not renewals [Guess]
DA_EX_LEASE = 5500
RATE = 0.16
TAX = RATE * (EBITDA_AL - DA_EX_LEASE)
OC = EBITDA_AL - CAPEX - SPECTRUM - LEGAL_WC - TAX
print(f"EBITDA after rents {EBITDA_AL:,.0f}; tax {TAX:,.0f}; owner cash R${OC:,.0f}M = ${OC / FX:,.0f}M = ${OC / FX / ADS:.2f} an ADS")
OC = 4700
for r in (.16, .25, .34):
    print(f"  tax {r:.0%}: owner cash {EBITDA_AL - CAPEX - SPECTRUM - LEGAL_WC - r * (EBITDA_AL - DA_EX_LEASE):,.0f}")

# ---- net claims ahead of the owners, Sep 30, 2026
TFF, TFF_TAX = 5066, 1732
def claims(tff_share=1.0):
    cash = 3216 + 1964 + 30
    return (1975 - (323 - 74)                    # loans less hedges
            + 339 + 1212                         # licences still to pay
            + tff_share * (TFF - TFF_TAX)        # unpaid regulator fee, after the tax saving when paid
            + 1483 - 679 - 501                   # court cases set aside, less deposits and tax
            + 460 + 435                          # payouts declared, not yet paid (incl. December)
            + 560 - cash)                        # 2% of revenue kept to run the business
print(f"claims ahead of owners: R${claims():,.0f}M (R${claims() * 5 / SHARES:.2f} an ADS, ${claims() / FX / ADS:.2f}); without TFF {claims(0):,.0f}")
MC = PRICE * ADS * FX
print(f"market value R${MC:,.0f}M (${PRICE * ADS:,.0f}M); EV {MC + claims():,.0f}; EV / owner cash {(MC + claims()) / OC:.1f}x; price / 2025 profit {MC / 4312:.1f}x")


def flows(oc, g, real, tax, years):
    return [oc * (1 + g) ** t * (1 - tax) / (1 + real) ** t for t in range(1, years + 1)]


def worth(want, oc=OC, g=.07, real=.035, tax=.11, mult=9.5, tff=1.0, years=5, payout=1.0):
    """Highest price per ADS that still earns `want` a year in dollars, money paid out each year after Brazilian tax."""
    cl = claims(tff)
    pv = sum(f * payout / (1 + want) ** t for t, f in enumerate(flows(oc, g, real, tax, years), 1))
    end = (oc * (1 + g) ** years * mult) / (1 + real) ** years
    return (pv + end / (1 + want) ** years - cl) / FX / ADS


def ret(price, **k):
    lo, hi = -.9, 3.
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if worth(m, **k) > price else (lo, m)
    return m


CASES = {"weak": dict(oc=4200, g=.02, real=.06, tax=.13, mult=7), "base": {}, "good": dict(oc=5100, g=.09, real=.01, tax=.10, mult=11, tff=.5)}
for n, k in CASES.items():
    print(f"{n}: 10%/yr price ${worth(.10, **k):.2f}; 20%/yr price ${worth(.20, **k):.2f}; return at ${PRICE}: {ret(PRICE, **k):.1%}")
print(f"base, real never falls: 20% ${worth(.2, real=0):.2f}, return {ret(PRICE, real=0):.1%}")
print(f"base, TFF never paid: 20% ${worth(.2, tff=0):.2f}")
print(f"base, full 34% tax: 20% ${worth(.2, oc=EBITDA_AL - CAPEX - SPECTRUM - LEGAL_WC - .34 * (EBITDA_AL - DA_EX_LEASE)):.2f}")
for mu in (8, 9.5, 11, 12.5):
    print(f"  exit {mu}x: 20% ${worth(.2, mult=mu):.2f}  return {ret(PRICE, mult=mu):.1%}")
for g in (.03, .05, .07, .09):
    print(f"  growth {g:.0%}: 20% ${worth(.2, g=g):.2f}  return {ret(PRICE, g=g):.1%}")

# ---- what changed from the old price (same formula as tools/valuation.py)
def tool(oc_usd, claims_usd, shares, g, payout, mult, h=.20, n=5):
    pv = sum(oc_usd * (1 + g) ** t * payout / (1 + h) ** t for t in range(1, n + 1))
    return (pv + oc_usd * (1 + g) ** n * mult / (1 + h) ** n - claims_usd) / shares
G = 1.07 / 1.035 - 1
steps = [("old study", (1000, -71, 479, .03, .9, 10)),
         ("own exchange rate and share count", (5480 / FX, -71 * 5.48 / FX, ADS, .03, .9, 10)),
         ("claims the old study missed", (5480 / FX, claims() / FX, ADS, .03, .9, 10)),
         ("owner cash 5,480 -> 4,700", (OC / FX, claims() / FX, ADS, .03, .9, 10)),
         ("growth 7% in reais less 3.5% real loss", (OC / FX, claims() / FX, ADS, G, .9, 10)),
         ("all paid out, 11% Brazilian tax", (OC / FX, claims() / FX, ADS, G, .89, 10)),
         ("sold at 9.5x, not 10x", (OC / FX, claims() / FX, ADS, G, .89, 9.5))]
last = None
for n, a in steps:
    v = tool(*a); print(f"  {n}: ${v:.2f}" + ("" if last is None else f" ({v - last:+.2f})")); last = v

# ---- ten years against inflation and the dollar
IPCA = {2015: 10.67, 2016: 6.29, 2017: 2.95, 2018: 3.75, 2019: 4.31, 2020: 4.52, 2021: 10.06, 2022: 5.79, 2023: 4.62, 2024: 4.83, 2025: 4.26}
import math
def infl(a, b): return math.prod(1 + v / 100 for y, v in IPCA.items() if a < y <= b)
AVGFX = {2014: 2.3512, 2015: 3.3360, 2016: 3.4839, 2017: 3.1910, 2018: 3.6513, 2019: 3.9440, 2020: 5.1587, 2021: 5.3958, 2022: 5.1605, 2023: 4.9946, 2024: 5.3872, 2025: 5.5891}
REV = {2014: 19502, 2015: 17142, 2016: 15617, 2017: 16234, 2018: 16981, 2019: 17377, 2020: 17268, 2021: 18058, 2022: 21531, 2023: 23834, 2024: 25448, 2025: 26625}
NI = {2014: 1549, 2015: 2085, 2016: 750, 2017: 1235, 2018: 2545, 2019: 3622, 2020: 1828, 2021: 2957, 2022: 1671, 2023: 2837, 2024: 3154, 2025: 4312}
PAID = {2015: 469, 2016: 149, 2017: 293, 2018: 850, 2019: 995, 2020: 1083, 2021: 1047.5, 2022: 2000, 2023: 2910, 2024: 3500, 2025: 4748}
for y in AVGFX: print(f"  {y}: revenue ${REV[y] / AVGFX[y]:,.0f}M, profit ${NI[y] / AVGFX[y]:,.0f}M")
for a in (2014, 2015, 2016): print(f"{a}-2025: inflation {infl(a, 2025) - 1:.0%}; revenue {REV[2025] / REV[a] - 1:.0%}, after inflation {REV[2025] / REV[a] / infl(a, 2025) - 1:.0%}; real vs dollar a year {(AVGFX[a] / FX) ** (1 / (2026.98 - a - .5)) - 1:.1%}")
print("2016-25 profit", sum(NI[y] for y in range(2016, 2026)), "paid", sum(PAID[y] for y in range(2016, 2026)))
kept = sum(NI[y] - PAID[y] for y in range(2016, 2025)); print("kept 2016-24", kept, "gain/kept R$", (NI[2025] - 750) / kept, "from 2015-17 avg", (NI[2025] - (2085 - 1211 * .66 + 750 + 1235) / 3) / kept)
ku = sum((NI[y] - PAID[y]) / AVGFX[y] for y in range(2015, 2025)); print("kept 2015-24 $", ku, "gain/kept $ from 2014", (NI[2025] / AVGFX[2025] - NI[2014] / AVGFX[2014]) / ku)

# ---- the best argument against us: today's 5,300 of owner cash lasts, the unpaid fee is never paid, same multiple as now
for r, name in ((.035, "real falls 3.5% a year"), (0, "real steady")):
    k = dict(oc=5300, tff=0, mult=(MC + claims(0)) / 5300, real=r)
    print(f"against us, {name}: sold at {k['mult']:.1f}x, return {ret(PRICE, **k):.1%}, 20% price ${worth(.2, **k):.2f}")
print("payout yield at R$5,400M:", f"{5400 / MC:.1%} before and {5400 * .89 / MC:.1%} after Brazilian tax; EV / EBITDA after rents {(MC + claims()) / EBITDA_AL:.1f}x")
print("each R$1bn of claims that turns real:", f"${1000 / FX / ADS:.2f} an ADS")
print("yaml inputs: owner cash after payout tax", round(OC / FX * .89, 1), "exit", round(9.5 / .89, 3), "growth", round(G, 5), "debts", round((claims() - 560 + 5210) / FX, 1), "cash", round(5210 / FX, 1), "kept", round(560 / FX, 1))
