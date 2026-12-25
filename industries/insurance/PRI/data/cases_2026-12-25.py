"""PRI checks and cases, 2026-12-25. USD millions unless noted. Sources: ../research.md section 14."""
import math
# 1. Four quarters to Sep 2026, before tax
term = 621.1 + 456.0 - 474.5; isp = 355.5 + 319.2 - 254.9; corp = -2.0 + 4.3 + 1.9
gain = 37.4 + 24.2 - 32.3
asset, sales, acct = 660 + 594 - 479, 477 + 413 - 346, 97 + 72 - 73
print(f"four quarters pretax: Term {term:.0f} (of it {gain:.0f} reserve gains), ISP {isp:.0f} ({isp / (term + isp + corp):.0%}), corporate {corp:.0f}, total {term + isp + corp:.0f}")
print(f"net income {751.2 + 601.5 - 554.2:.1f}; on 30.5M shares ${(751.2 + 601.5 - 554.2) / 30.5:.2f}; sum of reported quarters ${22.91 + 19.18 - 16.79:.2f}")
print(f"ISP revenue: asset {asset}, sales {sales}, account {acct}")
KA, KS = 1 - 335 / 660, 1 - 333 / 477   # share of revenue left after commissions, 2025
print(f"kept after commissions: asset {KA:.0%}, sales {KS:.0%}")
# 2. Normal year
mk = -(asset * .10 * KA + sales * .15 * KS)
norm = term + isp + corp - gain + mk - 10
print(f"normal: reserve gains -{gain:.0f}, markets 10% lower {mk:.0f}, higher costs -10 = {norm:.0f}; after 22.5% tax {norm * .775:.0f}; per share ${norm * .775 / 30.5:.2f}")
# 3. Shares down 30%: clients' assets -25% (some bonds), sales -25% to -40%
for s in (.25, .40):
    d = asset * .25 * KA + sales * s * KS
    print(f"30% market fall, sales -{s:.0%}: ISP -{d:.0f} ({d / isp:.0%} of ISP, {d / (term + isp + corp):.0%} of all), ${d * .775 / 30.5:.2f} a share")
# 4. Per-share growth 2015-25
ni, eps, sh = 751.2 / 189.9, 22.91 / 3.70, (189.9 / 3.70) / (751.2 / 22.91)
print(f"2015-25: net income x{ni:.2f} ({ni ** .1 - 1:.1%}/yr), EPS x{eps:.2f} ({eps ** .1 - 1:.1%}/yr); buybacks {math.log(sh) / math.log(eps):.0%} of the growth")
bb = [(4.169467, 200), (1.91138, 150), (2.036188, 210.1), (1.870521, 225), (2.184259, 231.4), (.124233, 18.8), (2.864394, 375), (2.025774, 375), (1.767682, 425), (450 / 267, 450)]
n = sum(a for a, _ in bb); c = sum(b for _, b in bb)
print(f"bought {n:.1f}M shares Aug 2015-Dec 2025 for ${c:,.0f}M, average ${c / n:.0f}")
# 5. Kept-dollar test, per share
E = [4.59, 7.61, 7.33, 8.62, 9.57, 11.99, 12.33, 15.94, 13.71, 22.91]; D = [.70, .78, 1.0, 1.36, 1.6, 1.88, 2.2, 2.6, 3.3, 4.16]
k = sum(E) - sum(D)
for nm, e in (("2025 profit", 22.91), ("normal $23", 23.0), ("normal, less ~$3 from the accounting change", 20.0)):
    print(f"kept ${k:.0f} a share 2016-25; {nm}: {(e - 3.70) / k:.0%}")
# 6. Sales force
print(f"2025: left {151611 + 48722 - 151524:,} = {(151611 + 48722 - 151524) / 151611:.0%} of licensed reps; {48722 / 358316:.0%} of recruits got a licence; {331787 / 152117:.1f} policies a rep a year; pay {8199 * 152117 / 1e9:.2f}B")
# 7. Cash to the parent
div = [256.9, 302.9, 398.1, 378.1, 387.4, 450.9, 556, 520, 556]; N = [254.8, 324.1, 366.4, 386.2, 373.4, 373, 591.2, 720.1, 751.2]
print(f"subsidiary dividends / net income 2017-25 {sum(div) / sum(N):.0%}; 2023-25 {sum(div[-3:]) / sum(N[-3:]):.0%}; dividends+buybacks 2023-25 {(94 + 113 + 136 + 375 + 425 + 450) / sum(N[-3:]):.0%}")
# 8. Cases (same arithmetic as tools/valuation.py)
P = 261.79
def price(e, g, pay, pe, x, n=5):
    v = 0
    for t in range(1, n + 1): v += e * pay / (1 + x) ** t; e *= 1 + g
    return v + e * pe / (1 + x) ** n
def worth(e, g, roe=.248, gt=.03, r=.10):
    v = 0
    for t in range(1, 11): gr = g if t <= 5 else (g + gt) / 2; e *= 1 + gr; v += e * (1 - gr / roe) / (1 + r) ** t
    return v + e * (1 + gt) * (1 - gt / roe) / (r - gt) / (1 + r) ** 10
for nm, e, g, pe in (("weak", 18.5, .01, 8.5), ("base", 23.0, .04, 10.5), ("today's profit lasts", 26.0, .05, 11), ("good", 26.0, .07, 12.5)):
    pay = 1 - g / .248; lo, hi = -.5, 1.
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if price(e, g, pay, pe, m) > P else (lo, m)
    print(f"{nm}: worth ${worth(e, g):.0f}, 20% price ${price(e, g, pay, pe, .20):.2f}, return at ${P} {m:.1%}")
