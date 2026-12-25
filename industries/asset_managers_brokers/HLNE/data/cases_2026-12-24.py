"""HLNE checks and cases, 2026-12-24. USD millions unless noted. Inputs: research.md sections 2, 4 and 10."""
TAX, INTEREST, SH, PRICE = .234, 14, 55.8, 76.21
DEBT, CASH, STAKES, TECH = 269, 200, 767, 228


def owner_earnings(clean, paper, carry):
    """clean fee profit after stock pay; paper-gain fees (39% to staff); ordinary performance fees (50% to staff)"""
    return round((clean + paper * .61 + carry * .5 - INTEREST) * (1 - TAX))


def claims(stakes=.65, tech=.70):
    return DEBT - CASH - STAKES * stakes - TECH * tech


def value(oe, g, g2, gt, c, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 - c) / SH


def ev_at(oe, g, x, pay=.7, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe * pay / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(oe, g, x, c):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g, x, h=m) > SH * PRICE + c else (lo, m)
    return lo


grow = (235 * 1.12 ** 5 + 420 * 1.04 ** 5) / 655
print(f"fee growth from evergreen +12%, rest +4%: {grow ** .2 - 1:.1%} a year")
for name, parts, g, g2, gt, x, stk in [
    ("Weak: money runs out of the funds, few paper gains", (245, 10, 40), .02, .02, .02, 10, (.5, .5)),
    ("Base", (265, 95, 110), .07, .05, .03, 13, (.65, .70)),
    ("Good: inflows return, funds keep performing", (300, 130, 130), .12, .06, .03, 17, (.8, .9))]:
    oe, c = owner_earnings(*parts), claims(*stk)
    ev = SH * PRICE + c
    print(f"{name}: OE {oe:.0f} (${oe / SH:.2f}/sh), EV {ev:,.0f} = {ev / oe:.1f}x, value ${value(oe, g, g2, gt, c):.2f}, "
          f"20% price ${(ev_at(oe, g, x) - c) / SH:.2f}, return at ${PRICE} {irr(oe, g, x, c):.1%}")

print("Steps from the old 20% price:")
b, cl = owner_earnings(265, 95, 110), claims()
for name, oe, g, x, c, s in [
    ("old study", 280, .08, 18, 269 - 340, 57.1),
    ("own fund and tech stakes counted apart, spare cash only, right share count", b, .08, 18, cl, SH),
    ("growth 8% -> 7%", b, .07, 18, cl, SH), ("sale at 13x, not 18x", b, .07, 13, cl, SH)]:
    print(f"  {name}: ${(ev_at(oe, g, x) - c) / s:.2f}")

print("Other checks")
print(f"  one turn of the sale multiple: ${(ev_at(b, .07, 14) - ev_at(b, .07, 13)) / SH:.2f}; stakes at zero: ${(STAKES * .65 + TECH * .7) / SH:.2f} a share off")
eps, dps = [2.81, 3.98, 3.01, 3.69, 5.41], [1.25, 1.40, 1.60, 1.78, 1.96]
kept = sum(eps) - sum(dps)
extra = 102.5 * .61 * (1 - TAX) / 54
print(f"  kept FY21-25 ${kept:.2f}, EPS +{5.92 - 2.81:.2f} = {(5.92 - 2.81) / kept:.0%}; without paper-gain fees (${extra:.2f}) {(5.92 - 2.81 - extra) / kept:.0%}")
hit = 40 * .77 + 28 * .61
print(f"  a fifth of evergreen money leaving: fees -40, paper-gain fees -28 -> pre-tax about -{hit:.0f}, ${hit * (1 - TAX) / SH:.2f} a share of ${b / SH:.2f}")
print(f"  US fund 6 months to Sep 2026: money out {136.2 / 6300:.1%} of assets (cap ~10% for two quarters), in ${679:.0f}m; paper gain {6910 / 5412 - 1:.0%} over cost")
