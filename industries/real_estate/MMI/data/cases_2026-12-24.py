"""MMI checks and cases, 2026-12-24. USD millions unless noted. Inputs: research.md sections 2 to 7."""
PRICE, SH = 21.74, 39.7          # shares with every unvested award counted
HELD, OWED, RUNNING = 370.8, 111.4, 60
FREE = HELD - OWED - RUNNING     # money not owed and not needed to run the firm
CASH = round(FREE * .85)         # counted at 85%: it comes out over several years, if at all
TAX = .27

Y = range(2016, 2026)
d = lambda *v: dict(zip(Y, v))
REV = d(717.5, 719.7, 814.8, 806.4, 716.9, 1296.4, 1301.7, 645.9, 696.1, 755.2)
COS = d(444.8, 446.6, 502.9, 498.9, 447.9, 840.2, 850.9, 406.6, 431.5, 470.5)
SGA = d(161.8, 171.6, 193.3, 203.1, 204.5, 255.2, 300.0, 285.0, 280.9, 286.3)
OP = d(106.5, 96.1, 112.3, 96.4, 53.6, 189.4, 137.4, -59.4, -32.9, -13.7)
NI = d(64.7, 51.5, 87.3, 76.9, 42.8, 142.5, 104.2, -34.0, -12.4, -1.9)
EQ = {2015: 189.0, **d(258.9, 314.9, 409.6, 494.9, 546.8, 696.3, 713.5, 645.3, 630.8, 603.1)}
DEALS = d(6476, 6562, 7079, 7042, 6288, 9652, 9111, 5475, 5447, 6038)
PROS = d(1527, 1649, 1726, 1843, 1920, 1925, 1817, 1744, 1610, 1577)
DIV = d(0, 0, 0, 0, 0, 0, 60.4, 20.5, 20.0, 20.3)
BUY = d(0, 0, 0, 0, 0, 0, 29.6, 38.9, 0.6, 26.9)
SBC = d(7.0, 9.1, 12.0, 9.3, 9.9, 10.4, 17.3, 24.1, 23.8, 24.2)
s = lambda x: sum(x.values())


def value(oe, g, g2, gt, r=.10, c=CASH):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 + c) / SH


def ev_at(oe, g, x, pay=.8, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(oe, g, x, pay=.8, c=CASH):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g, x, pay, m) > SH * PRICE - c else (lo, m)
    return lo


print(f"free cash {FREE:.0f}, counted {CASH} = ${CASH / SH:.2f} a share")
print("broker share", {y: f"{COS[y] / REV[y]:.1%}" for y in Y}, f"ten years {s(COS) / s(REV):.1%}")
print("overhead / revenue", {y: f"{SGA[y] / REV[y]:.1%}" for y in Y})
print(f"ten-year pooled margin {s(OP) / s(REV):.1%}; average profit {s(OP) / 10:.1f} on {s(REV) / 10:.0f}; without 2021-22 {(s(OP) - OP[2021] - OP[2022]) / 8:.1f}")
print("ROE", {y: f"{NI[y] / EQ[y - 1]:.1%}" for y in Y}, f"average {sum(NI[y] / EQ[y - 1] for y in Y) / 10:.1%}, last five {sum(NI[y] / EQ[y - 1] for y in range(2021, 2026)) / 5:.1%}")
print(f"earned {s(NI):.0f}, dividends {s(DIV):.0f}, buybacks {s(BUY):.0f}, kept {s(NI) - s(DIV) - s(BUY):.0f}, kept before buybacks {s(NI) - s(DIV):.0f}, stock pay {s(SBC):.0f}")
print("deals per broker", {y: round(DEALS[y] / PROS[y], 2) for y in Y}, f"average deals {s(DEALS) / 10:.0f}")
print("revenue per broker $k", {y: round(REV[y] / PROS[y] * 1000) for y in Y})
# last 12 months to Sep 2026
rev12, op12 = 826.7, 10.9
# what the ten-year average number of deals would earn at today's costs
COSP, SGA_N, DA = .625, 292, 10
op_at = lambda rev: rev * (1 - COSP) - SGA_N - DA
rev_n = s(DEALS) / 10 * .1074 + 130
print(f"break-even revenue {(SGA_N + DA) / (1 - COSP):.0f}; average deals at today's fee: revenue {rev_n:.0f}, profit {op_at(rev_n):.0f}")
print("profit at revenue", {r: round(op_at(r)) for r in (800, 850, 900, 925, 950, 1000, 1100)})
print(f"midpoint of {op_at(rev_n):.0f} and {s(OP) / 10:.0f} = {(op_at(rev_n) + s(OP) / 10) / 2:.0f}")
EV = SH * PRICE - CASH
print(f"market value {SH * PRICE:.0f}, business {EV:.0f}")
for name, op, g, g2, gt, x in [("Weak: rates stay high", 20, .03, .03, .025, 10), ("Base", 45, .05, .04, .03, 14), ("Good: strong recovery, costs held", 80, .06, .04, .03, 15)]:
    oe = op * (1 - TAX)
    p20 = (ev_at(oe, g, x) + CASH) / SH
    print(f"{name}: profit before tax {op}, after {oe:.1f} (${oe / SH:.2f}), {EV / oe:.1f}x, value ${value(oe, g, g2, gt):.2f}, 20% price ${p20:.2f}, return {irr(oe, g, x):.1%}")
print("steps from the old 20% price")
for n, oe, g, c, sh, x in [("old study", 45, .08, 313, 38.3, 12), ("after-tax normal profit 45 -> 33", 32.85, .08, 313, 38.3, 12), ("growth 8% -> 5%", 32.85, .05, 313, 38.3, 12),
                        ("cash 313 -> %d" % CASH, 32.85, .05, CASH, 38.3, 12), ("shares 38.3 -> 39.7", 32.85, .05, CASH, 39.7, 12), ("sale at 14x, not 12x", 32.85, .05, CASH, 39.7, 14)]:
    print(f"  {n}: ${(ev_at(oe, g, x) + c) / sh:.2f}")
b = .73 * 45
print(f"base less 40% ${value(b, .05, .04, .03) * .6:.2f}; less 30% ${value(b, .05, .04, .03) * .7:.2f}")
for op in (30, 45, 60, 69):
    print(f"  if normal is {op}: value less 40% ${value(op * .73, .05, .04, .03) * .6:.2f}, 20% price ${(ev_at(op * .73, .05, 14) + CASH) / SH:.2f}")
print(f"cash at full {FREE:.0f}: value less 40% ${value(b, .05, .04, .03, c=FREE) * .6:.2f}")
lo, hi = 1, 300
for _ in range(60):
    m = (lo + hi) / 2
    lo, hi = (lo, m) if value(m * .73, .05, .04, .03) > PRICE else (m, hi)
print(f"profit the price needs at 10%: {lo:.0f}")
bs = .864 + 1.260 + .017 + .933 + .913
print(f"2022-9M26: bought {bs:.2f}m for {29.6 + 38.9 + .6 + 26.9 + 24.0:.1f} at ${120.0 / bs:.2f}; stock pay {17.3 + 24.1 + 23.8 + 24.2 + 20.2:.1f}; shares 39.69 -> 37.95 = {37.95 / 39.69 - 1:.1%}")
