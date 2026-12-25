"""Kanzhun (BZ) value model, 2026-12-25. RMB millions in, USD per ADS out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                      # yuan per dollar, Dec 24, 2026 central rate

# --- shares, millions of ADS (1 ADS = 2 ordinary shares), Dec 16, 2026 exchange return
ISSUED = 831.32 + 111.00        # Class A + Class B
RESERVED, BOUGHT = 25.34, 25.35 # held for staff awards; bought back, not yet cancelled
OUT = (ISSUED - RESERVED - BOUGHT) / 2
OPT, STRIKE, RSU = 21.0, 3.19, 1.29 + 17.06 + 1.56   # options, their average price (US$ a share), share awards incl. Dec 15 grant
SH = OUT + (OPT * (1 - STRIKE / (15.45 / 2)) + RSU) / 2
NOTE, NOTE_ADS = 495 * 1.0176, 495 * 116.0607 / 1000 / 2     # $m due Dec 14, 2027; ADS if swapped into shares
CONV = 67.5 / 7.79 * 2          # swap price, $ per ADS

# --- cash at Sep 30, 2026
LIQUID = 19602.1                # cash, deposits, short-term investments without listed shares
LONG = 3501.9 - 192.3           # long-term investments (mostly notes), less unlisted stakes at their Dec 2025 carrying value
GROSS = LIQUID + LONG - 1551.4  # less the dividend paid in October
AHEAD = 3446.2                  # paid ahead by employers, service still owed
SPARE = (GROSS - AHEAD) / FX - 180 + 495 - 5 - NOTE          # $m, after the December buyback and the note, net of the note
LISTED = 20296 - 19602.1        # listed shares (company that listed in January 2026)
USD_PART = 1300 + 240 - 231 - 305 - 180 + 490 - NOTE + 45    # $m dollars at Dec 31, 2025 [Fact 1.3B + Inference on long notes], less 2026 payouts, plus the note net

REPORTED = 686.0 + 623.6 + 863.2 + 844.8                     # operating profit, last 12 months to Sep 30, 2026

def dcf(oe, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10

def per_ads(total):             # note swapped into shares when that is worth more to its holders
    v = total / SH
    return (total + NOTE) / (SH + NOTE_ADS) if v > CONV else v

def case(name, adj=0, tax=.22, g1=.06, g2=.03, gt=.02, mult=12, usd=.9, cny=.6, listed=.6, ahead=1.0, payout=450, price=15.45, show=True):
    op = REPORTED + adj
    oe0 = op * (1 - tax) / FX
    spare = SPARE + AHEAD * (1 - ahead) / FX
    share = (USD_PART * usd + (spare - USD_PART) * cny) / spare
    other = (LISTED * listed + 192.3 * .5) / FX
    value = per_ads(dcf(oe0, g1, g2, gt) + spare * share + other)
    oe, cash = oe0, spare
    for _ in range(5):
        oe *= 1 + g1
        cash += oe + cash * .025 * .8 - payout               # 2.5% interest, taxed
    end = oe * mult + cash * share + other
    pv = lambda r: sum(payout / (1 + r) ** t for t in range(1, 6)) + end / (1 + r) ** 5
    lo, hi = -.5, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(mid) > price * SH else (lo, mid)
    p20 = pv(.20) / SH
    if show:
        print(f"{name:40} op {op:5.0f} OE ${oe0:4.0f}m cash@{share:3.0%} value ${value:5.2f} -40% ${value*.6:5.2f} 20%/yr ${p20:5.2f} BUY ${min(value*.6, p20):5.2f} return at ${price} {lo:5.1%}")
    return op, oe0, share, other, value, p20, lo

def pfic():                     # cash and investments as a share of total value (market value + what it owes)
    rows = [("Mar 31", 23745.4, 5092.7, 6.898, 13.39, 460), ("Jun 30", 24616.3, 5827.5, 6.785, 12.87, 454), ("Sep 30", 23797.5, 6405.2, 6.7045, 14.80, 448)]
    out = [(n, p / fx / (px * sh + l / fx)) for n, p, l, fx, px, sh in rows]
    passive = 23797.5 / FX - 231 + 490 - 180 + 200
    owed = (6405.2 - 1551.4) / FX + NOTE
    out.append(("Dec 24", passive / (15.45 * OUT + owed)))
    return out, sum(x for _, x in out) / 4, passive / (10 * OUT + owed)

if __name__ == "__main__":
    print(f"ADS out {OUT:.1f}m, full {SH:.1f}m, value ${SH*15.45:.0f}m; swap price ${CONV:.2f}, {NOTE_ADS:.1f}m ADS; note due ${NOTE:.0f}m")
    print(f"gross cash {GROSS:.0f} RMB m, spare after note ${SPARE:.0f}m (${SPARE/SH:.2f}/ADS): dollars {USD_PART:.0f}, yuan {SPARE-USD_PART:.0f}; listed stake {LISTED:.0f}; LTM op {REPORTED:.0f}")
    b = case("Base")
    case("Weak", adj=-500, tax=.25, g1=.01, g2=.01, gt=.01, mult=8, usd=.7, cny=.4, listed=.3)
    case("Good", adj=200, tax=.19, g1=.10, g2=.05, gt=.03, mult=15, usd=.95, cny=.8, listed=1, payout=600)
    print("-- one change at a time")
    case("Growth 3%", g1=.03); case("Growth 8% then 5% (old study)", g1=.08, g2=.05)
    case("Marketing back to 27% of revenue", adj=-.04 * 8962); case("World Cup cost taken out (+200)", adj=200)
    case("Sign-ups stopped again (op -30%)", adj=-.3 * REPORTED)
    case("Exit 10x", mult=10); case("Exit 14x", mult=14)
    case("Tax 18% (old study)", tax=.18)
    case("All cash at half", usd=.5, cny=.5); case("All cash in full", usd=1, cny=1)
    case("Only half of prepaid money held back", ahead=.5)
    case("Pays out $700m a year", payout=700); case("Pays out $300m a year", payout=300)
    adjcash = SPARE * b[2] + b[3]
    print(f"at 15.45: (value - counted cash)/OE = {(SH*15.45-adjcash)/b[1]:.1f}x; all spare cash in full {(SH*15.45-SPARE)/b[1]:.1f}x")
    print("cash share for the US tax test:", [(n, f"{x:.0%}") for n, x in pfic()[0]], f"average {pfic()[1]:.1%}, at $10 {pfic()[2]:.0%}")
