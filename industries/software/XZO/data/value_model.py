"""XZO cases, Dec 25, 2026. USD millions, 89.5M shares (89.52M out on Oct 30, 2026; the 6.35M options at $23 are far
above the price). No dividend has ever been paid, so spare cash and yearly profit are NOT counted as received on day one:
they pile up at 3% a year after tax and reach holders at the end of year five."""
SH, P = 89.5, 13.86
CASH = 116.4 + 233.8          # cash and US Treasuries at market, Sep 30, 2026
SPARE = CASH - 3.4 - 30 - 37  # October buyback, cash to run the firm, cost of services already paid for (half of 74.8)
OP, TAX = 106.5, 0.255        # operating profit, last four quarters, after stock pay
# TypTap: 21.5% + 3.5% claims, less ~9.1% to agents = ~16% of ~$480M written premium. HCI's own reciprocals pay 11%.
TYPTAP_CUT = 0.05 * 480       # 24.0
HCPCI_OLD = 50                # what goes if Homeowners Choice went back to its terms before January 2025
C = 0.03                      # yield on kept cash after tax

def oe(op): return op * (1 - TAX)

def value(o, g1, g2, gt, spare=SPARE, r=0.10):
    pv = 0
    for t in range(1, 11):
        o *= 1 + (g1 if t <= 5 else g2)
        pv += o / (1 + r) ** t
    return (pv + o * (1 + gt) / (r - gt) / (1 + r) ** 10 + spare * ((1 + C) / (1 + r)) ** 5) / SH

def end5(o, g, mult, spare=SPARE):
    pile = spare
    for _ in range(5):
        o *= 1 + g
        pile = pile * (1 + C) + o
    return (pile + o * mult) / SH

def price_for(o, g, mult, spare=SPARE, h=0.20): return end5(o, g, mult, spare) / (1 + h) ** 5
def ret(o, g, mult, spare=SPARE, price=P): return (end5(o, g, mult, spare) / price) ** 0.2 - 1

B = oe(OP - TYPTAP_CUT)
CASES = {  # owner earnings, growth 1-5, 6-10, after, sale multiple, spare cash
    "base: TypTap at 11%": (B, .03, .02, .02, 10, SPARE),
    "weak: HCPCI old terms too": (oe(OP - TYPTAP_CUT - HCPCI_OLD), 0, .02, .02, 8, SPARE),
    "good: fees hold, outside grows": (oe(OP), .08, .04, .02, 14, SPARE),
    "today's fees, rest as base": (oe(OP), .03, .02, .02, 10, SPARE),
    "today's fees, 12x": (oe(OP), .03, .02, .02, 12, SPARE),
    "half the fee cut": (oe(OP - TYPTAP_CUT / 2), .03, .02, .02, 10, SPARE),
    "one 2022-size waiver ($44M)": (B, .03, .02, .02, 10, SPARE - 44 * (1 - TAX)),
    "no growth": (B, 0, .02, .02, 10, SPARE),
    "growth 6%": (B, .06, .04, .02, 10, SPARE),
    "sale at 8x": (B, .03, .02, .02, 8, SPARE),
    "sale at 13x": (B, .03, .02, .02, 13, SPARE),
    "spare cash lent or lost: half": (B, .03, .02, .02, 10, SPARE / 2)}
if __name__ == "__main__":
    print(f"spare cash {SPARE:.1f}, owner earnings base {B:.1f}, as reported {oe(OP):.1f}")
    ev = P * SH - SPARE
    print(f"market value {P*SH:.0f}, less spare cash {ev:.0f} = {ev/B:.1f}x base, {ev/oe(OP):.1f}x as reported")
    for n, (o, g1, g2, gt, m, s) in CASES.items():
        v, a = value(o, g1, g2, gt, s), price_for(o, g1, m, s)
        print(f"{n:32s} OE {o:5.1f} value {v:6.2f}  x0.6 {v*.6:6.2f}  20%/yr {a:6.2f}  lowest {min(v*.6,a):6.2f}  return at {P}: {ret(o,g1,m,s):6.1%}")
    pb = min(value(*CASES['base: TypTap at 11%'][:4]) * .6, price_for(B, .03, 10))
    print("paying the reference price", round(pb, 2), {k[:4]: f"{ret(c[0],c[1],c[4],c[5],pb):.0%}" for k, c in list(CASES.items())[:3]})
    # HCI as the other way in
    hci, sh, ex = 181.00, 12.71, 75.0
    print("HCI market value", round(hci*sh), "its Exzeo", round(ex*P), "rest", round(hci*sh-ex*P), "Exzeo shares per HCI share", round(ex/sh, 2), "worth", round(ex/sh*P, 1), "at reference", round(ex/sh*pb, 1))
