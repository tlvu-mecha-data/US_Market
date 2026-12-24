"""APAM checks and cases, 2026-12-24. USD millions unless noted."""
YEARS = range(2016, 2026)
START = 99_848  # client money (AUM) at the start of 2016
FLOWS = [-4824, -5408, -7419, -3288, 7154, 1678, -9813, -4076, -3699, -12662]
RETURNS = [1821, 24057, -11851, 28080, 30296, 17595, -36552, 27035, 15933, 33364]
PAYOUTS = [0, 0, 0, 0, -690, -2295, -497, -684, -1193, -1982]  # fund payouts not put back
AVG = [96281, 108754, 113769, 111023, 124901, 171767, 141516, 139321, 160232, 173004]
SH, CLAIMS, PRICE = 81.7, 189 + 26 - 130 - 70, 31.74

end = START + sum(FLOWS) + sum(RETURNS) + sum(PAYOUTS)
assert end == 179_928, end
print(f"AUM {START:,} -> {end:,}: markets {sum(RETURNS):+,}, clients {sum(FLOWS):+,}, payouts {sum(PAYOUTS):+,}")
print(f"average a year: clients {sum(f / a for f, a in zip(FLOWS, AVG)) / 10:.1%}, returns {sum(r / a for r, a in zip(RETURNS, AVG)) / 10:.1%}")
f9, a9 = FLOWS[6:] + [-24174], AVG[6:] + [181616 * .75]
print(f"2022 to Sep 2026: clients {sum(f9):+,}, {sum(f9) / sum(a9):.1%} a year")


def value(oe, g, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return (pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10 - CLAIMS) / SH


def ev20(oe, g, x, h=.20, n=5):
    pv = 0
    for t in range(1, n + 1):
        oe *= 1 + g
        pv += oe / (1 + h) ** t
    return pv + oe * x / (1 + h) ** n


def irr(*a):
    lo, hi = -.5, 1
    for _ in range(99):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev20(*a, h=m) > SH * PRICE + CLAIMS else (lo, m)
    return lo


for name, oe, g, g2, gt, x in [
    ("Weak: a normal market fall, clients still leaving", 190, -.01, 0, .02, 8),
    ("Base: markets +6.5%, clients and payouts -6.5%", 270, 0, .01, .02, 10),
    ("Good: clients stop leaving, credit grows", 310, .04, .035, .03, 12)]:
    v, b = value(oe, g, g2, gt), (ev20(oe, g, x) - CLAIMS) / SH
    print(f"{name}: value ${v:.2f}, 20% price ${b:.2f}, return at ${PRICE} {irr(oe, g, x):.1%}")

print("Steps from the old 20% price:")
for name, oe, g, x, c, s in [
    ("old study", 275, .02, 12, 0, 81.1), ("new run-rate, claims, shares", 270, .02, 12, CLAIMS, SH),
    ("growth 2% -> 0%", 270, 0, 12, CLAIMS, SH), ("sale at 10x, not 12x", 270, 0, 10, CLAIMS, SH)]:
    print(f"  {name}: ${(ev20(oe, g, x) - c) / s:.2f}")
