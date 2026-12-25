"""VRTS checks and cases, 2026-12-25. USD millions unless noted; client money in $B. Sources: research.md."""
Y = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, "9M26"]
NET = [-4.672, -0.218, -3.720, -0.772, 5.353, 3.132, -13.443, -7.220, -10.433, -18.876, -20.215]
MKT = [3.170, 8.974, -4.522, 19.337, 19.224, 19.352, -37.083, 24.831, 15.829, 5.859, 1.108]
OTH = [-0.517, 36.841, 9.309, -1.691, -1.287, 32.508, 12.716, 5.272, -2.654, -2.491, 1.020]
END = [45.366, 90.963, 92.030, 108.904, 132.194, 187.186, 149.376, 172.259, 175.001, 159.493, 141.406]
b = 47.385
for y, n, m, o, e in zip(Y, NET, MKT, OTH, END):
    print(f"{y}: start {b:.1f} net {n:+.1f} ({n / b:+.1%}) market {m:+.1f} other {o:+.1f} end {e:.1f} gap {e - b - n - m - o:+.3f}")
    b = e
BOUGHT = [40.1, 11.3, 29.5, 5.1, 14.7, 7.8, 2.3]
print(f"ten years and nine months: clients {sum(NET):+.1f}, markets {sum(MKT):+.1f}, other {sum(OTH):+.1f}, of which bought {sum(BOUGHT):.1f}")
print(f"since start of 2022: clients {sum(NET[6:]):+.1f}")
# --- money spent on buying managers (cash flow statements)
ACQ = {2017: 393.4 + 51.7, 2018: 127.0, 2021: 155.6, 2022: 20.6 + 33.0 + 11.1, 2023: 109.0 + 11.6 + 27.2 + 20.8,
       2024: 24.2 + 29.0, 2025: 41.1 + 23.1 + 24.9, "9M26": 196.1 + 21.9 + 5.5}
print(f"cash spent on managers {sum(ACQ.values()):,.0f} + 21.7 stock = {sum(ACQ.values()) + 21.7:,.0f}")
BB = [233.8, 7.5, 27.5, 40.0, 32.5, 57.5, 90.0, 45.0, 44.9, 60.0, 30.5]
SBC = [11.9, 20.3, 23.1, 22.2, 21.5, 26.2, 24.0, 26.8, 32.8, 24.0, 19.8]
DV = [13.8, 12.6 + 6.3, 14.0 + 8.3, 17.0 + 8.3, 22.8 + 2.1, 31.4, 47.3, 52.0, 58.1, 64.6, 50.1]
NI = [48.5, 37.0, 75.5, 95.6, 80.0, 208.1, 117.5, 130.6, 121.7, 138.4, 74.5]
print(f"buybacks {sum(BB):.0f} (2017 on {sum(BB[1:]):.0f}), stock pay {sum(SBC):.0f}, dividends {sum(DV):.0f}, net income {sum(NI):.0f}")
EPS = {2016: 6.20, 2017: 3.96, 2018: 7.88, 2019: 10.71, 2020: 10.02, 2021: 26.01, 2022: 15.50, 2023: 17.71, 2024: 16.89, 2025: 19.97}
DPS = {2017: 1.80, 2018: 2.00, 2019: 2.44, 2020: 2.98, 2021: 4.64, 2022: 6.30, 2023: 7.10, 2024: 8.30, 2025: 9.30}
TTM = 19.97 - 14.81 + 10.96
kept = sum(EPS[y] - DPS[y] for y in range(2017, 2025))
kept5 = sum(EPS[y] - DPS[y] for y in range(2021, 2026))
print(f"kept per share 2017-24 {kept:.1f}; EPS 6.20 -> 19.97 = {(19.97 - 6.20) / kept:.0%}; to last four quarters {TTM:.2f} = {(TTM - 6.20) / (kept + 19.97 - 9.30):.0%}")
print(f"kept per share 2021-25 {kept5:.1f}; EPS 2020 10.02 -> TTM {TTM:.2f} = {(TTM - 10.02) / kept5:.0%}; vs 2021 26.01 it fell")
print(f"total return end-2016 86.40 -> 102.81: {(102.81 / 86.403) ** (1 / 9.98) - 1:.1%} a year; end-2021 238.55: {(102.81 / 238.546) ** (1 / 4.98) - 1:.1%}")
# --- owner earnings
AUM, BP, OTHER = 130.3, 44, 70
rev = AUM * BP / 10 + OTHER
print(f"fees {AUM * BP / 10:.0f} + other {OTHER} = {rev:.0f}; fee check after the $7B account: {(43 * 141.4 - 7 * 18) / 134.4:.1f} bp")
op = rev * (1 - .56) - 125 - 7
print(f"operating profit {op:.0f}, margin {op / rev:.1%}; last four quarters {61.1 + 43.8 + 47.9 + 51.8:.1f} on {188.9 + 182.3 + 183.6 + 180.8:.1f}")
print(f"owner earnings {(150 - 7) * (1 - .253) - 3:.0f}")
# --- tax savings left on past purchases, 25.3% tax, 15-year write-off
T = .253
def pv(a, n, r=.10): return a * (1 - (1 + r) ** -n) / r
sh = pv(485 / 15 * T, 5.4) + pv(129.5 / 15 * T, 6.5) + pv(169 / 15 * T, 9.8) + pv(130 / 15 * T, 9.2) + pv(113.4 / 15 * T, 11.3) + pv(308 / 15 * T, 14.2)
print(f"tax savings now worth ~{sh:.0f} (we count 110)")
CLAIMS = 411 + 116 + 119 - 50 - 180 - 110
SH, P = 6.774, 102.81
print(f"claims {CLAIMS}; market value {SH * P:.0f}; EV {SH * P + CLAIMS:.0f} = {(SH * P + CLAIMS) / 104:.1f}x")

def val(oe, g, g2, gt, c=CLAIMS, r=.10):
    s = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2); s += oe / (1 + r) ** t
    return (s + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 - c) / SH

def ev20(oe, g, x, h=.20):
    s = 0
    for t in range(1, 6):
        oe *= 1 + g; s += oe / (1 + h) ** t
    return s + oe * x / (1 + h) ** 5

def irr(oe, g, x, c=CLAIMS, p=P):
    lo, hi = -.6, 1.
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev20(oe, g, x, m) > SH * p + c else (lo, m)
    return lo

def flows(oe, g, x):
    """Yearly cash to shareholders with debt at its own cost (6.4% on $411M, taxed), owed deal money paid as due."""
    owed = [65 + 8, 30 + 13, 40, 40, 39]
    tax = [22, 22, 22, 22, 21]
    f = []
    for t in range(5):
        oe *= 1 + g
        f.append(oe + tax[t] - 411 * .064 * (1 - T) - owed[t])
    f[4] += oe * x + 180 + 50 + 55 - 411
    return f

def lev(oe, g, x, h=.20): return sum(v / (1 + h) ** (t + 1) for t, v in enumerate(flows(oe, g, x))) / SH
def levirr(oe, g, x):
    lo, hi = -.9, 1.
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if lev(oe, g, x, m) > P else (lo, m)
    return lo

for n, oe, g, g2, gt, x in [
    ("Weak: clients keep leaving at 2026's pace, a market fall", 60, -.05, -.02, 0, 6),
    ("Base: outflows slow to ~7% a year, markets +6%", 104, -.02, 0, .01, 8),
    ("Base, sold at 9x", 104, -.02, 0, .01, 9),
    ("Flat: clients out as fast as markets add", 104, 0, .01, .01, 9),
    ("Good: quality funds recover, outflows stop", 125, .04, .02, .02, 10)]:
    print(f"{n}: OE {oe}, value ${val(oe, g, g2, gt):.2f}, 20% price ${(ev20(oe, g, x) - CLAIMS) / SH:.2f}, return {irr(oe, g, x):.1%} | debt at own cost: 20% price ${lev(oe, g, x):.2f}, return {levirr(oe, g, x):.1%}")
print("each $10B of client money: owner earnings", round(10 * 4.4 * .60 * .747, 1))
