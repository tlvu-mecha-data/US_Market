"""FHI checks and cases, 2026-12-25. USD millions unless noted. Sources: research.md."""
# --- long-term (stock, bond, private, mixed) client flows, from year-end releases and the Q3 2026 release
YEARS = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, "9M26"]
EQ = {2016: 5762, 2017: -3995, 2018: -8446, 2019: -1572, 2020: -6258, 2021: -4932, 2022: -1615, 2023: -7010, 2024: -10655, 2025: 4588, "9M26": 2976}
FI = {2016: -1712, 2017: 10517, 2018: -3214, 2019: -119, 2020: 11145, 2021: 12882, 2022: -6710, 2023: 2917, 2024: 209, 2025: -3867, "9M26": 101}
LT = {2018: -12276, 2019: -3268, 2020: 4629, 2021: 8968, 2022: -8536, 2023: -4387, 2024: -12394, 2025: -691, "9M26": 2531}
MKT = {2018: -7997, 2019: 22143, 2020: 11861, 2021: 13825, 2022: -19524, 2023: 8303, 2024: 15646, 2025: 17898, "9M26": 9522}
FX = {2018: 0, 2019: 726, 2020: 2001, 2021: -1484, 2022: -4259, 2023: 1647, 2024: -1660, 2025: 3393, "9M26": -737}
ACQ = {2018: 45986, 2019: 2705, 2020: 380, 2021: 560, 2022: 3524, 2023: 0, 2024: 0, 2025: 109, "9M26": 3237}
OTH = {2018: -3, 2019: -37, 2020: 0, 2021: 0, 2022: -114, 2023: 9, 2024: 8, 2025: 42, "9M26": -6}
START, END = 132356, 234527
tot = START + sum(sum(d.values()) for d in (LT, MKT, FX, ACQ, OTH))
print(f"long-term money {START:,} (end 2017) -> {END:,}; rebuilt {tot:,}, gap {END - tot:,}")
for n, d in (("clients", LT), ("markets", MKT), ("currency", FX), ("purchases", ACQ)):
    print(f"  {n}: {sum(d.values()):+,}")
print(f"stock flows 2016-9M26 {sum(EQ.values()):+,}; 2018-24 {sum(EQ[y] for y in range(2018, 2025)):+,}; bond flows {sum(FI.values()):+,}")

# --- fee per $100 of average money, cents: revenue by class / average assets
REV = {2018: (414.7, 470.4, 180.2), 2020: (570.8, 551.0, 193.6), 2021: (239.3, 677.9, 237.7), 2022: (575.3, 527.0, 206.8),
       2023: (754.1, 483.7, 189.3), 2024: (837.9, 473.1, 195.8), 2025: (948.0, 513.3, 197.2), "9M26": (761.75, 458.4, 147.3)}
AVG = {2018: (267.1, 70.68, 63.45), 2020: (436.9, 80.59, 74.40), 2021: (418.6, 98.04, 91.56), 2022: (433.0, 84.79, 89.78),
       2023: (511.6, 81.35, 89.08), 2024: (588.7, 79.89, 96.77), 2025: (643.0, 88.63, 99.45),
       "9M26": ((690.45 + 677.685 + 660.526) / 3, (102.037 + 107.031 + 112.104) / 3, (100.996 + 100.041 + 100.137) / 3)}
for y in REV:
    f = 273 / 365 if y == "9M26" else 1
    print(y, "cents per $100: money %.1f, stocks %.1f, bonds %.1f" % tuple(r / a / f * 10 for r, a in zip(REV[y], AVG[y])))

# --- what near-zero rates cost: net pre-tax hit / average money-fund assets
W = {2009: (34.2, None), 2012: (71.2, 274.2), 2013: (105.1, 273.7), 2014: (119.0, 254.3), 2015: (85.9, 246.5), 2021: (143.2, 418.6)}
for y, (h, a) in W.items():
    if a:
        print(f"{y}: net hit {h / a * 10:.1f} cents per $100 -> on $655B today ${h / a * 655:.0f}M")

# --- buybacks, stock pay, purchases
BB = dict(zip(range(2016, 2026), [81.8, 48.6, 29.2, 15.7, 66.8, 228.3, 218.1, 177.1, 137.6, 262.8])); BB["9M26"] = 186.1
SP = dict(zip(range(2016, 2026), [22.4, 22.5, 28.1, 32.9, 35.5, 39.7, 35.5, 33.9, 28.8, 29.1])); SP["9M26"] = 24.5
AC = dict(zip(range(2016, 2026), [0, 4.4, 170.4, 57.3, -2.7, 171.2, 28.1, 2.1, 3.2, 12.8])); AC["9M26"] = 213.3
NI = dict(zip(range(2016, 2026), [208.9, 291.3, 220.3, 272.3, 326.4, 270.3, 239.5, 299.0, 268.3, 403.3]))
DV = dict(zip(range(2016, 2026), [205.5, 101.5, 106.9, 109.1, 207.8, 105.8, 97.9, 98.1, 184.8, 104.9]))
print(f"buybacks {sum(BB.values()):,.0f}, stock pay {sum(SP.values()):,.0f}, purchases (cash) {sum(AC.values()):,.0f} = {sum(AC.values()) / 10.75:.0f} a year")
print(f"2016-25 net income {sum(NI.values()):,.0f}, dividends {sum(DV.values()):,.0f}, buybacks {sum(v for k, v in BB.items() if k != '9M26'):,.0f}")
sh = [2.940267, 7.145838, 6.456625, 5.318442, 4.012017, 6.192433]; usd = [67.905, 239.728, 207.436, 179.296, 134.539, 265.638]
print(f"2020-25 bought {sum(sh):.1f}M shares at ${sum(usd) / sum(sh):.2f}")
EPS = [2.03, 2.87, 2.18, 2.69, 3.23, 2.75, 2.65, 3.40, 3.23]; DPS = [2.00, 1.00, 1.06, 1.08, 2.08, 1.08, 1.08, 1.11, 2.21]
k = sum(EPS) - sum(DPS)
print(f"per share 2016-24 kept ${k:.2f}; EPS 2015 1.62 -> 2025 5.13 = {(5.13 - 1.62) / k * 100:.0f}c per $1")

# --- owner earnings
TTM = 513.882 - 378.308 + 412.519
print(f"operating income last four quarters {TTM:.0f}")


def oe(op, amort, uk, rate, tax, deals):
    return (op + amort + uk - rate) * (1 - tax) - deals


BASE = oe(600, 20, 20, 70, .265, 45)
print(f"base owner earnings {BASE:.0f}")
SH, PRICE = 73.9, 59.71
CLAIMS = 350 + 92 + 55 - 100 - 50
print(f"claims {CLAIMS}, EV {SH * PRICE + CLAIMS:,.0f} = {(SH * PRICE + CLAIMS) / 375:.1f}x")


def value(oe, g, g2, gt, r=.10, c=CLAIMS):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 - c) / SH


def ev20(oe, g, x, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(oe, g, x, c=CLAIMS):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev20(oe, g, x, h=m) > SH * PRICE + c else (lo, m)
    return lo


for name, o, g, g2, gt, x in [
    ("Weak: rates near zero again and a stock fall", 225, 0, .02, .02, 10),
    ("Base: a quarter of years near zero", 375, .02, .02, .02, 11),
    ("Base without taking off money for deals", 420, .02, .02, .02, 11),
    ("Rates never near zero, nothing else changed", 425, .02, .02, .02, 11),
    ("Good: rates stay 3.5-4.5%, clients add money, London breaks even", 460, .04, .03, .03, 12)]:
    print(f"{name}: OE {o}, value ${value(o, g, g2, gt):.2f}, 20% price ${(ev20(o, g, x) - CLAIMS) / SH:.2f}, return at ${PRICE} {irr(o, g, x):.1%}")

print("steps from the old price")
for name, o, g, x, c, s in [
    ("old study, all profit counted as paid out", 415, .03, 12, 125, 71), ("right share count", 415, .03, 12, 125, 73.9),
    ("debts, minority owners, owed deal money, cash owed to staff", 415, .03, 12, CLAIMS, 73.9),
    ("owner earnings 415 -> 375", 375, .03, 12, CLAIMS, 73.9), ("growth 3% -> 2%", 375, .02, 12, CLAIMS, 73.9),
    ("sale at 11x, not 12x", 375, .02, 11, CLAIMS, 73.9)]:
    print(f"  {name}: ${(ev20(o, g, x) - c) / s:.2f}")
