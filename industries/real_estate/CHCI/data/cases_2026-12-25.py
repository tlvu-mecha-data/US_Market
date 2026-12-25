"""CHCI checks and cases, 2026-12-25. USD millions unless noted. Inputs: research.md sections 2 to 7."""
PRICE, SH = 14.76, 10.8          # Class A + B + every unvested award and option
TAX = .26                        # federal 21% + state, once the old losses are used [Inference]
Y = [2022, 2023, 2024, 2025]
REV = dict(zip(Y, (39.313, 44.721, 51.294, 62.861)))
OP = dict(zip(Y, (7.952, 9.164, 10.287, 11.930)))
DEAL = {2023: 7.570, 2024: 7.628, 2025: 10.811}      # revenue booked at one moment: leasing, loan, purchase, incentive, entitlement
EQ = {2021: 25.296, 2022: 28.854, 2023: 37.216, 2024: 52.369, 2025: 69.966}
for y in DEAL:
    print(y, f"operating profit {OP[y]:.1f}, deal fees {DEAL[y]:.1f}, left without them {OP[y] - DEAL[y]:.1f}")
op12 = OP[2025] - 4.181 + 9.853
deal12 = DEAL[2025] - 3.755 + 9.541
print(f"9M26: 9.9 less deal fees 9.5 = {9.853 - 9.541:.1f}; last 12 months {op12:.1f}, deal fees {deal12:.1f}, left {op12 - deal12:.1f}")
one = 3.3 + .8 + .5 + 1.6
print(f"last 12 months less Woodland 4.1, Reed 0.5, entitlement 1.6: {op12 - one:.1f}; average 2023-25 {(OP[2023] + OP[2024] + OP[2025]) / 3:.1f}")
for y in Y:
    print(y, f"ROE at a normal tax, on start-of-year equity {OP[y] * (1 - TAX) / EQ[y - 1]:.1%}")
NORMAL = 11.0
kept = EQ[2025] - EQ[2021]
print(f"kept-money test: operating profit 5.1 (2021) -> {NORMAL} normal; equity 25.3 -> 70.0 = {kept:.1f} kept; {(NORMAL - 5.1) / kept:.1%} before tax, {(NORMAL - 5.1) * (1 - TAX) / kept:.1%} after")
cash, need, promised = 22.7, 6.0, 4.6 + 10.7 + 2.0
print(f"cash {cash} - {need} to run - {promised:.1f} promised = {cash - need - promised:.1f} free")
jer = 34.18 * .135 / 1.4339
print(f"Jericho shares at market {jer:.1f} (booked 6.4)")
use = NORMAL * TAX
nol = sum(use / 1.1 ** t for t in range(1, 6))
print(f"tax saved {use:.1f} a year, five years, today {nol:.1f} = ${nol / SH:.2f} a share")
INV = 20.0 + promised


def extras(share):
    return INV * share + jer + nol


def value(oe, g, g2, gt, c, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 + c) / SH


def ev_at(oe, g, x, pay=.7, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(oe, g, x, c, pay=.7):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g, x, pay, m) > SH * PRICE - c else (lo, m)
    return lo


for name, op, g, g2, gt, x, s in [("Weak: few deals", 5, .02, .02, .02, 8, .25), ("Base", 11, .06, .03, .02, 11, .5), ("Good: deals keep coming", 16, .08, .04, .03, 13, .8)]:
    oe, c = op * (1 - TAX), extras(s)
    print(f"{name}: before tax {op}, after {oe:.2f} (${oe / SH:.2f}), extras {c:.1f}, {(SH * PRICE - c) / oe:.1f}x, value ${value(oe, g, g2, gt, c):.2f}, less 40% ${value(oe, g, g2, gt, c) * .6:.2f}, 20% price ${(ev_at(oe, g, x) + c) / SH:.2f}, return {irr(oe, g, x, c):.1%}")
print("steps from the old 20% price")
b, e = NORMAL * (1 - TAX), extras(.5)
for n, oe, g, c, sh, x, pay in [("old study", 10, .07, 44, 10.5, 11, .5), ("normal profit after a real tax bill, 10 -> 8.1", b, .07, 44, 10.5, 11, .5), ("cash and stakes, 44 -> 22", b, .07, e - nol, 10.5, 11, .5),
                        ("old tax losses counted apart, +11", b, .07, e, 10.5, 11, .5), ("shares 10.5 -> 10.8", b, .07, e, SH, 11, .5), ("growth 7% -> 6%", b, .06, e, SH, 11, .5), ("70% of profit reaches holders, not 50%", b, .06, e, SH, 11, .7)]:
    print(f"  {n}: ${(ev_at(oe, g, x, pay) + c) / sh:.2f}")
for s_ in (0, 1):
    c = extras(s_)
    print(f"stakes at {s_:.0%}: value less 40% ${value(b, .06, .03, .02, c) * .6:.2f}, 20% price ${(ev_at(b, .06, 11) + c) / SH:.2f}")
print(f"no tax-loss value: value less 40% ${value(b, .06, .03, .02, e - nol) * .6:.2f}; less 30% with it ${value(b, .06, .03, .02, e) * .7:.2f}")
for op in (8, 11, 14, 17.6):
    print(f"  if normal is {op}: value less 40% ${value(op * .74, .06, .03, .02, e) * .6:.2f}, 20% price ${(ev_at(op * .74, .06, 11) + e) / SH:.2f}, return at today's price {irr(op * .74, .06, 11, e):.1%}")
print(f"if CP ends the contract: base fees x2. 2025 asset-management revenue 36.6 less deal fees 10.8 = {36.62 - 10.811:.1f}, x2 = {2 * (36.62 - 10.811):.0f} before winding-down cost")
