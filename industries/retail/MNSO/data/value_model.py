"""MINISO (MNSO) value model, 2026-12-24. RMB millions in, USD per ADS out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                      # yuan per dollar, Dec 24, 2026 central rate
SH = 299.0                      # ADS, m: Q3 2026 average ~1,180m shares + ~3.0m options + 12.4m stock units, / 4 [Inference]

# --- Sep 30, 2026, unless noted
CASH = 7378                     # cash, deposits, wealth products, restricted
DEPOSITS = 2014                 # money held for store partners and distributors (Jun 30, 2026)
FLOAT = 700                     # day-to-day needs, about 12 days of sales [Guess]
DEBT = 9173 + 1247              # borrowings as booked, plus what the equity linked securities owe above the booked amount
TOPTOY_INV = 603                # TOP TOY investors can ask for their money back in 2028 if it has not listed
YH_MKT = 2668.1 * 2.87          # Yonghui stake at the Dec 18, 2026 share price
AI = 287                        # MiniMax fund
INTEREST = 340                  # yearly interest on loans and securities [Inference: 9M 2026 net finance cost 338 less lease interest, full year]

def dcf(oe, g1, g2, gt, keep1, keep2, r=0.10):
    """keep = share of owner earnings put back into stores to get that growth"""
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe * (1 - (keep1 if t <= 5 else keep2)) / (1 + r) ** t
    return pv + oe * (1 + gt) * (1 - gt / .20) / (r - gt) / (1 + r) ** 10

def case(name, op=3290, sbc=130, wealth=80, lease_int=190, tax=.26, g1=.05, g2=.03, gt=.02, keep1=.40, keep2=.25,
         mult=11, yh=.5, ai=.7, spare=1.0, price=9.62, show=True):
    norm = op - sbc - wealth - lease_int                      # after stock pay, after all rent, without interest on cash
    oe0 = norm * (1 - tax) / FX
    cash = (CASH - DEPOSITS - FLOAT) * spare
    net = (cash + YH_MKT * yh + AI * ai - DEBT - TOPTOY_INV) / FX   # below zero = net debt
    value = (dcf(oe0, g1, g2, gt, keep1, keep2) + net) / SH
    oe, bal, payout = oe0, net, []
    for _ in range(5):                                        # free cash after growth and interest is paid to holders
        oe *= 1 + g1
        payout.append(oe * (1 - keep1) - INTEREST / FX * (1 - tax))
    end = oe * mult + net
    pv = lambda r: sum(p / (1 + r) ** (t + 1) for t, p in enumerate(payout)) + end / (1 + r) ** 5
    lo, hi = -.6, 1.5
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(mid) > price * SH else (lo, mid)
    p20 = pv(.20) / SH
    if show:
        print(f"{name:40} norm {norm:5.0f} OE ${oe0:4.0f}m net ${net:6.0f}m value ${value:6.2f} -40% ${value*.6:5.2f} 20%/yr ${p20:5.2f} BUY ${max(0,min(value*.6, p20)):5.2f} ret {lo:5.1%} payout1 {payout[0]:.0f}")
    return norm, oe0, net, value, p20, lo

if __name__ == "__main__":
    print(f"Yonghui at market RMB {YH_MKT:.0f}m = ${YH_MKT/FX:.0f}m = ${YH_MKT/FX/SH:.2f}/ADS; market value ${9.62*SH:.0f}m")
    case("Base")
    case("Weak", op=2700, tax=.30, g1=.02, g2=.02, gt=.01, keep1=.25, keep2=.15, mult=8, yh=.2, ai=.4, spare=.85)
    case("Good", op=3700, tax=.25, g1=.10, g2=.05, gt=.03, keep1=.45, keep2=.25, mult=14, yh=1, ai=1)
    print("-- one change at a time")
    case("Yonghui worth nothing", yh=0); case("Yonghui at market", yh=1)
    case("Profit back to 2025 level (3,613)", op=3613); case("Profit 2,900", op=2900)
    case("Exit 9x", mult=9); case("Exit 12x", mult=12); case("Exit 14x", mult=14)
    case("Growth 2%", g1=.02, keep1=.2); case("Growth 8%", g1=.08); case("Growth 10% (old study)", g1=.10, g2=.06, gt=.03)
    case("Partners' deposits counted as cash", spare=(7378-700)/(7378-2014-700))
    case("Tax 23.6%", tax=.236)
    case("Joins Yonghui's share sale (930 in, half counted)", yh=(.5 * YH_MKT - 465) / YH_MKT)
    print("-- bridge from the old $8.46")
    def rule(oe, claims, sh, g=(.10, .06, .03), keep=(.5, 0, 0), mult=12, interest=0):
        pv = x = 0; o = oe; r = 0
        for t in range(1, 11):
            o *= 1 + (g[0] if t <= 5 else g[1])
            pv += o * (1 - (keep[1] if t <= 5 else keep[2])) / 1.1 ** t
            if t <= 5:
                x += (o * (1 - keep[0]) - interest) / 1.2 ** t
            if t == 5:
                x += o * mult / 1.2 ** 5
        term = o * (1 + g[2]) * (1 - (g[2] / .20 if keep[1] else 0)) / (.1 - g[2]) / 1.1 ** 10
        return min(.6 * (pv + term - claims) / sh, (x - claims) / sh)      # the old tool counts net debt as paid on day one
    old = 3332 * .75
    steps = [("Old study", rule(352, 581 + 1416 - 755 + 16 - 410, 303.5))]
    c = 14180 - (7378 - 2000) + 114 - 2911
    steps.append(("Today's yuan, 299m ADS", rule(old / FX, c / FX, SH)))
    c -= 5008; oe = (3332 - 190) * .75
    steps.append(("Rent counted once", rule(oe / FX, c / FX, SH)))
    c += 1247 + 603 - 114
    steps.append(("Securities at what they owe, TOP TOY investors", rule(oe / FX, c / FX, SH)))
    c += 714
    steps.append(("Partners' deposits are not spare cash", rule(oe / FX, c / FX, SH)))
    c += 2911 - .5 * YH_MKT - .7 * AI
    steps.append(("Yonghui at half its market value", rule(oe / FX, c / FX, SH)))
    oe = 2890 * .74
    steps.append(("Lower 2026 profit, stock pay, tax", rule(oe / FX, c / FX, SH)))
    steps.append(("Growth 5%/3%/2%, 40% kept to get it, exit 11x", rule(oe / FX, c / FX, SH, (.05, .03, .02), (.4, .4, .25), 11, INTEREST / FX * .74)))
    b = case("", show=False); steps.append(("Net debt repaid at the end, not on day one", min(b[3] * .6, b[4])))
    prev = None
    for n, v in steps:
        print(f"{n:50} ${v:5.2f}" + ("" if prev is None else f"  {v - prev:+.2f}")); prev = v
