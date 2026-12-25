"""Uber (UBER) value model, 2026-12-24. USD millions in, USD per share out. Run: python3 value_model.py
Year-by-year check, because tools/valuation.py cannot see money that is promised but not yet spent
(Delivery Hero, ezCater, driverless cars) or tax savings that run out."""
SHARES = 2050.3                    # diluted, Q3 2026. The 2028 convertible ($72.54) counts as debt below that price
PRICE = 61.67

# --- profit, 4 quarters to Sep 30, 2026
LTM_OP = 7034                      # operating profit after stock pay (2,074) and after legal and tax reserves (553, near the 2019-2025 average of ~470)
ONE_TIME = 250                     # restructuring 186 and deal costs ~64
TAX = .23                          # company guides 22-24%

# --- money at Sep 30, 2026
CASH = 9558 + 510
WORKING = 2000                     # money owed to drivers and merchants 1,936
INSURANCE_GAP = 13709 - 11372      # claims owed less cash and investments set aside for them
LEGAL_OWED = 2205 * (1 - TAX)      # legal and tax claims already booked
VAT_TO_PAY = 1500                  # rest of the UK VAT bill, due in Q4 2026; 1,900 already paid
VAT_TOTAL = 3400
EZCATER = 2300                     # paid Dec 16, 2026
DEBT = 15787                       # face value
MINORITY = 1304
NET = CASH - WORKING - INSURANCE_GAP - LEGAL_OWED - VAT_TO_PAY - EZCATER - DEBT

# --- Delivery Hero
DH_ALL = 14800                     # 100% at EUR 41.50
DH_LEFT = DH_ALL * (1 - .245 - .117)        # shares owned and swaps already paid for
DH_DEBT = 2600 + 2256 * 1.136 - 2100 * 1.136        # its term loan and convertibles less its cash (end 2025) [Inference]
DH_SALE = 1600                     # 14 overlapping markets sold, mostly on credit from Uber

# --- other stakes: Didi 2,061, private 2,297, Grab 1,667, Aurora 870 (pledged), listed 1,080 (Lime locked, Lucid), equity method 126, loans 745
STAKES = 2061 + 2297 + 1667 + 870 + 1080 + 126 + 745
AV_SPEND = 9000                    # left of the >$10B promised for cars and partners' shares [Inference]
DEALS = 800                        # other companies bought each year; 2020-2026 averaged ~1,200 in cash without Delivery Hero. Their profit is inside the growth rate [Guess]

def run(g1=.14, g2=.07, gt=.03, mult=15, stakes_at=.6, bought_at=.6, vat_back=.5, dh=(0, 100, 300, 600, 900), dh_g=.08,
        av_at=.5, shield=900, shield_end=1500, payout=.5, core_cut=0, deals=DEALS, deal=True):
    """returns (value at 10%, function giving value at any rate, details)"""
    oe0 = (LTM_OP + ONE_TIME) * (1 - core_cut) * (1 - TAX)
    side = STAKES * stakes_at + VAT_TOTAL * vat_back + EZCATER * bought_at - MINORITY
    net = NET
    if deal:
        net += -DH_LEFT - DH_DEBT + DH_SALE * .8
    else:
        net += 3372 + 1477
    flows, oe = [], oe0
    for t in range(5):
        oe *= 1 + g1
        d = dh[t] if deal else 0
        free = oe + d + shield + net * .04 * (1 - TAX) - AV_SPEND / 5 - deals
        paid = max(0, payout * free)
        net += free - paid
        flows.append(paid)
    y5 = oe + (dh[4] if deal else 0)
    def at(r, exit_multiple=True):
        pv = sum(f / (1 + r) ** (i + 1) for i, f in enumerate(flows))
        extra = net + side + AV_SPEND * av_at + shield_end
        if exit_multiple:
            end = y5 * mult
        else:
            a, b, end = oe, (dh[4] if deal else 0), 0
            for k in range(1, 6):
                a *= 1 + g2; b *= 1 + max(g2, dh_g if deal else 0)
                end += (a + b) / (1 + r) ** k
            end += (a + b) * (1 + gt) / (r - gt) / (1 + r) ** 5
        return (pv + (end + extra) / (1 + r) ** 5) / SHARES
    return oe0, y5, net, at

def case(name, mos=.40, show=True, **k):
    oe0, y5, net, at = run(**k)
    value, p20 = at(.10, False), at(.20)
    lo, hi = -.6, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if at(m) > PRICE else (lo, m)
    buy = min(value * (1 - mos), p20)
    if show:
        print(f"{name:40} OE {oe0:5.0f} yr5 {y5:6.0f} net yr5 {net:7.0f} value ${value:6.2f} -{mos:.0%} ${value*(1-mos):5.2f} 20%/yr ${p20:5.2f} BUY ${buy:5.2f} return at ${PRICE} {lo:5.1%}")
    return value, p20, buy, lo

WEAK = dict(g1=.03, g2=.02, gt=.01, mult=10, stakes_at=.35, bought_at=.3, vat_back=0, dh=(0, 0, 100, 200, 300), dh_g=.04, av_at=.2, shield=700, shield_end=0)
GOOD = dict(g1=.20, g2=.10, gt=.03, mult=18, stakes_at=.85, bought_at=1, vat_back=1, dh=(0, 200, 600, 1000, 1400), dh_g=.10, av_at=1, shield=1100, shield_end=2500)

if __name__ == "__main__":
    print(f"net before Delivery Hero {NET:.0f}; insurance gap {INSURANCE_GAP}; Delivery Hero left to pay {DH_LEFT:.0f} + its net debt {DH_DEBT:.0f}; stakes {STAKES}")
    case("Base"); case("Weak: robotaxis take a third of US rides", **WEAK); case("Good: robotaxis need Uber", **GOOD)
    print("-- one change at a time")
    for n, k in [("Growth 8%", dict(g1=.08)), ("Growth 11%", dict(g1=.11)), ("Growth 17%", dict(g1=.17)), ("Growth 20%", dict(g1=.20)),
                 ("Exit 12x", dict(mult=12)), ("Exit 18x", dict(mult=18)),
                 ("Delivery Hero never earns", dict(dh=(0, 0, 0, 0, 0))), ("Delivery Hero as management hopes", dict(dh=(0, 200, 600, 1200, 1500))),
                 ("No Delivery Hero, stake kept", dict(deal=False)), ("Driverless money all lost", dict(av_at=0)), ("Driverless money worth its cost", dict(av_at=1)),
                 ("Stakes at zero", dict(stakes_at=0)), ("Stakes at full value", dict(stakes_at=1)), ("UK VAT all lost", dict(vat_back=0)),
                 ("No more companies bought", dict(deals=0)), ("No tax savings", dict(shield=0, shield_end=0)), ("Profit 10% lower today", dict(core_cut=.10)), ("Nothing paid out", dict(payout=0)), ("All paid out", dict(payout=1))]:
        case(n, **k)
