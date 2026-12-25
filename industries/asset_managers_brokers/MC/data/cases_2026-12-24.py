"""MC checks and cases, 2026-12-24. USD millions unless noted. Inputs: research.md sections 2 to 9."""
SH, PRICE, CASH, STAKE = 86.4, 45.38, 230, 40  # all shares incl. partner units and unvested stock; spare cash; MA Financial


def owner_earnings(revenue, margin, tax=.31):
    return round(revenue * margin * (1 - tax))


def value(oe, g, g2, gt, c, r=.10, sh=SH):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 + c) / sh


def ev_at(oe, g, x, pay=.95, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(oe, g, x, c, pay=.95):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g, x, pay, m) > SH * PRICE - c else (lo, m)
    return lo


C = CASH + STAKE
YEARS = range(2016, 2026)
REV = dict(zip(YEARS, (613.4, 684.6, 885.8, 746.5, 943.3, 1540.6, 985.3, 854.7, 1194.5, 1516.8)))
OP = dict(zip(YEARS, (161.1, 164.3, 226.8, 114.5, 265.7, 495.9, 216.1, -40.4, 172.9, 273.9)))
PAY = dict(zip(YEARS, (360.9, 401.4, 513.9, 488.4, 560.8, 913.9, 618.2, 714.7, 830.2, 1017.1)))
STOCK = dict(zip(YEARS, (77.1, 96.3, 123.0, 124.2, 133.6, 167.9, 128.9, 158.2, 161.4, 230.3)))
DIV = dict(zip(YEARS, (154.7, 255.7, 313.8, 209.2, 282.9, 480.0, 174.7, 182.2, 184.2, 208.7)))
BUY = dict(zip(YEARS, (3.3, 12.3, 33.5, 51.2, 44.3, 104.2, 147.5, 47.0, 10.8, 74.6)))
NI = dict(zip(YEARS, (141.9, 126.5, 208.0, 135.7, 218.4, 423.0, 168.7, -27.5, 151.5, 259.6)))
FD = {2017: 63.65, 2018: 67.34, 2019: 68.52, 2020: 71.95, 2021: 76.04, 2022: 76.36, 2023: 74.74, 2024: 82.71, 2025: 85.70}
s = lambda d: sum(d.values())
print("margin", {y: f"{OP[y] / REV[y]:.1%}" for y in YEARS})
print("staff pay / revenue", {y: f"{PAY[y] / REV[y]:.0%}" for y in YEARS}, f"ten years {s(PAY) / s(REV):.1%}")
print(f"margin: pooled ten years {s(OP) / s(REV):.1%}, simple average {sum(OP[y] / REV[y] for y in YEARS) / 10:.1%}, "
      f"without 2021 {(s(OP) - OP[2021]) / (s(REV) - REV[2021]):.1%}, 2022-25 {sum(OP[y] for y in range(2022, 2026)) / sum(REV[y] for y in range(2022, 2026)):.1%}")
print(f"profit {s(NI):,.0f}, dividends and tax payouts {s(DIV):,.0f}, buybacks {s(BUY):,.0f}, stock pay {s(STOCK):,.0f}, buybacks / stock pay {s(BUY) / s(STOCK):.0%}")
print("operating profit per share after 27% tax", {y: round(OP[y] * .73 / FD[y], 2) for y in FD}, f"last 12 months {323.2 * .73 / 86.4:.2f}")
print(f"shares {86.42 / 63.65 - 1:.0%} since 2017 = {(86.42 / 63.65) ** (1 / 8.75) - 1:.1%} a year")

base = owner_earnings(1550, .18)
print(f"normal year {base:.0f} (${base / SH:.2f}); regular dividend $2.60 x {SH - 5:.0f}m = {2.6 * (SH - 5):.0f} -> covered {base / (2.6 * (SH - 5)):.0%}")
for name, rev, m, g, g2, gt, x in [("Weak: long slump, pay stays high", 1300, .13, .03, .03, .025, 12),
                                   ("Base", 1550, .18, .05, .04, .03, 16),
                                   ("Good: record pipeline lasts, pay ratio falls", 1800, .21, .07, .05, .03, 18)]:
    oe = owner_earnings(rev, m)
    ev = SH * PRICE - C
    print(f"{name}: OE {oe:.0f} (${oe / SH:.2f}), EV {ev:,.0f} = {ev / oe:.1f}x, value ${value(oe, g, g2, gt, C):.2f}, "
          f"20% price ${(ev_at(oe, g, x) + C) / SH:.2f}, return {irr(oe, g, x, C):.1%}")

print("Steps from the old 20% price:")
for name, oe, g, x, pay, c, sh in [("old study", 250, .06, 16, .9, 300, 84), ("normal profit 250 -> 193", base, .06, 16, .9, 300, 84),
                                   ("share count 84 -> 86.4", base, .06, 16, .9, 300, SH), ("spare cash 230 + stake 40", base, .06, 16, .9, C, SH),
                                   ("growth 6% -> 5%, payout 95%", base, .05, 16, .95, C, SH)]:
    print(f"  {name}: ${(ev_at(oe, g, x, pay) + c) / sh:.2f}")
print(f"one turn of sale multiple ${(ev_at(base, .05, 17) - ev_at(base, .05, 16)) / SH:.2f}; one point of margin ${(ev_at(owner_earnings(1550, .19), .05, 16) - ev_at(base, .05, 16)) / SH:.2f}")
for label, oe in [("last 12 months as normal", owner_earnings(1643, .197)), ("2025 margin on 2025 sales", owner_earnings(1517, .181))]:
    print(f"{label}: OE {oe}, value ${value(oe, .05, .04, .03, C):.2f}, 20% price ${(ev_at(oe, .05, 16) + C) / SH:.2f}, less 35% ${value(oe, .05, .04, .03, C) * .65:.2f}, return {irr(oe, .05, 16, C):.1%}")
print(f"base value less 35% ${value(base, .05, .04, .03, C) * .65:.2f}, less 30% ${value(base, .05, .04, .03, C) * .7:.2f}")
bought = (320, 719, 1331, 1202, 1914, 3204, 1108, 196, 1133)
issued = (1709, 3123, 5686, 4764, 3715, 3489, 3556, 3602, 4683)
print(f"2017-25 shares bought {sum(bought) / 1e3:.1f}m, issued for pay {sum(issued) / 1e3:.1f}m = {sum(bought) / sum(issued):.0%}")
mds = {2016: 106, 2017: 121, 2018: 128, 2019: 126, 2020: 127, 2021: 136, 2022: 151, 2023: 160, 2024: 169, 2025: 178}
print("revenue per managing director", {y: round(REV[y] / mds[y], 1) for y in YEARS})
