"""Chagee Holdings (CHA) value model, 2026-12-25. RMB millions in, USD per share out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                      # yuan per dollar, Dec 24, 2026 central rate
SHARES = 190.8                  # m shares (1 ADS = 1 share), Q3 2026 diluted average; options are counted in it
PRICE = 14.01

# --- operating profit, 4 quarters to Sep 30, 2026, after stock pay of 188
LTM = -35.5 + 547.2 + 524.7 + 605.7
ONEOFF = 320                    # Q4 2025 cost of closing, moving and buying shops and changing the fee model, as management gave it

# --- cash at Sep 30, 2026
CASH = 4741 + 32 + 634 + 3012 + 500
DEBT = 742
OWED = 680 + 253 + 145 + 1191   # suppliers, customers' and owners' prepayments, taxes, staff + deposits + other
DUE = 149 + 277 + 438 + 3       # receivables, stock, prepaid, related parties
FLOAT = OWED - DUE
DIVIDEND = 1.95 * 190.8 * FX    # paid about Dec 4, 2026
NCI = 217
SPARE = CASH - DEBT - FLOAT - DIVIDEND - NCI

def dcf(fcf, g1, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        fcf *= 1 + (g1 if t <= 5 else g2)
        pv += fcf / (1 + r) ** t
    return pv + fcf * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, op=LTM + ONEOFF, tax=.31, g1=.05, g2=.03, gt=.02, mult=10, cash_at=.7, payout=.75, price=PRICE, show=True):
    """payout = share of profit left after building and buying shops; that part is paid to holders each year."""
    oe0 = op * (1 - tax) / FX
    cash0 = SPARE / FX
    value = (dcf(oe0 * payout, g1, g2, gt) + cash0 * cash_at) / SHARES
    oe, cash, paid = oe0, cash0, []
    for _ in range(5):
        oe *= 1 + g1
        cash += cash * .015 * (1 - tax)
        paid.append(oe * payout)
    end = oe * mult + cash * cash_at
    pv = lambda r: (sum(p / (1 + r) ** (t + 1) for t, p in enumerate(paid)) + end / (1 + r) ** 5) / SHARES
    lo, hi = -.5, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m) > price else (lo, m)
    p20 = pv(.20)
    if show:
        print(f"{name:44} op {op:5.0f} OE ${oe0:4.0f}m value ${value:5.2f} -40% ${value*.6:5.2f} 20%/yr ${p20:5.2f} BUY ${min(value*.6,p20):5.2f} return at ${price} {lo:5.1%}")
    return op, oe0, value, p20, lo

if __name__ == "__main__":
    mc = PRICE * SHARES
    ev = mc - SPARE / FX * .7
    print(f"LTM {LTM:.0f}, normal {LTM+ONEOFF:.0f}; cash {CASH} owed {OWED} due {DUE} float {FLOAT} dividend {DIVIDEND:.0f} spare {SPARE:.0f} = ${SPARE/FX:.0f}m ${SPARE/FX/SHARES:.2f}/share; mcap ${mc:.0f}m; EV/OE {ev/((LTM+ONEOFF)*.69/FX):.1f}x")
    case("Base")
    case("Weak: profit back to 2025, no growth", op=1347, g1=0, g2=0, gt=0, mult=7, cash_at=.5, payout=.9)
    case("Good: 2026 pace holds, shops recover", op=2240, g1=.09, g2=.04, gt=.025, mult=13, cash_at=.9)
    print("-- one change at a time")
    case("Profit as reported (1,642)", op=LTM); case("2026 pace (9 months x 4/3, 2,238)", op=2238)
    case("2024 boom profit (2,887)", op=2887)
    case("Growth 0%", g1=0); case("Growth 3%", g1=.03); case("Growth 8%", g1=.08)
    case("Exit 8x", mult=8); case("Exit 9x (old study)", mult=9); case("Exit 12x (as Atour)", mult=12)
    case("Tax 23%, no exit tax", tax=.23)
    case("Spare cash at half", cash_at=.5); case("Spare cash in full", cash_at=1)
    case("Shops need 10% of profit, not 25%", payout=.9); case("Shops need 40% of profit", payout=.6)
    case("Old study: op 2,000 g4/3/2 9x tax 23%", op=2000, g1=.04, mult=9, tax=.23, cash_at=1)
    print("-- PFIC: passive cash / (market value + liabilities), US$ bn, quarter ends 2026 (prices before the special dividend adjustment)")
    q = [("Mar", 7947.6/6.90, 191.1*7.927/.8515, 521.2), ("Jun", 8201.3/6.785, 191.4*10.235/.8515, 554.1), ("Sep", 8919/6.73, 190.8*9.962/.8515, 4352/6.73), ("Dec", (8919-DIVIDEND+400)/FX, mc, 4352/FX)]
    s = [c/(m+l) for _, c, m, l in q]
    print({n: f"{x:.0%}" for (n, *_), x in zip(q, s)}, f"average {sum(s)/4:.0%}")
    for p in (8, 10): print(f"at ${p}: {(8919-DIVIDEND+400)/FX/(p*SHARES+4352/FX):.0%}")
