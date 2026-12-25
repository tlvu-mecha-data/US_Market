"""Atour Lifestyle (ATAT) value model, 2026-12-25. RMB millions in, USD per ADS out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                      # yuan per dollar, Dec 24, 2026 central rate
SHARES = 136.5                  # m ADS (1 ADS = 3 shares): 404M basic Q3 2026 average + ~6M for options in the money

# --- operating profit, 4 quarters to Sep 30, 2026
LTM = 703.8 + 663.0 + 773.2 + 664.2     # after stock pay of 218
SUPPORT = 153.7 + 91.3 + 44.0 + 1.3     # other operating income: mostly government subsidies and VAT relief
SBC = 14.8 + 203.7

# --- cash at Sep 30, 2026
CASH = 2747 + 3510 + 22
DEBT = 237
OWED = 1044 + 502 + 546 + 348 + 1094 + 307 + 2 + 310   # suppliers, prepayments, staff, accrued, taxes, owner deposits
DUE = 349 + 706 + 226 + 265                            # receivables, prepaid, Trip.com, inventory
UPFRONT = 600                   # part of prepayments that is joining fees already kept (603 at Dec 31, 2025) [Inference]
FLOAT = OWED - DUE - UPFRONT
DIVIDEND = 69 * FX              # paid Dec 9, 2026
SPARE = CASH - DEBT - FLOAT - DIVIDEND

def dcf(oe, g1, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, support=0, cut=0, tax=.325, g1=.10, g2=.05, gt=.02, mult=12, cash_at=.7, payout=1.0, price=38.13, show=True):
    op = LTM - SUPPORT + support - cut
    oe0 = op * (1 - tax) / FX
    cash0 = SPARE / FX
    value = (dcf(oe0, g1, g2, gt) + cash0 * cash_at) / SHARES
    oe, cash, paid = oe0, cash0, []
    for _ in range(5):
        pay = oe * payout                  # share of last year's profit paid as dividends and buybacks (company aims at about 100%)
        oe *= 1 + g1
        cash += oe + cash * .015 * (1 - tax) - pay
        paid.append(pay)
    end = oe * mult + cash * cash_at
    pv = lambda r: (sum(p / (1 + r) ** (t + 1) for t, p in enumerate(paid)) + end / (1 + r) ** 5) / SHARES
    lo, hi = -.5, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m) > price else (lo, m)
    p20 = pv(.20)
    if show:
        print(f"{name:40} op {op:5.0f} OE ${oe0:4.0f}m value ${value:5.2f} -40% ${value*.6:5.2f} 20%/yr ${p20:5.2f} BUY ${min(value*.6,p20):5.2f} return at ${price} {lo:5.1%}")
    return op, oe0, value, p20, lo

if __name__ == "__main__":
    print(f"LTM {LTM:.0f} support {SUPPORT:.0f} normal {LTM-SUPPORT:.0f}; cash {CASH} owed {OWED} due {DUE} float {FLOAT} spare {SPARE:.0f} = ${SPARE/FX:.0f}m ${SPARE/FX/SHARES:.2f}/ADS; mcap ${38.13*SHARES:.0f}m")
    case("Base")
    case("Weak: retail fades, room prices fall", cut=600, g1=.03, g2=.02, gt=.01, mult=9, cash_at=.5)
    case("Good", support=150, g1=.15, g2=.07, gt=.03, mult=15, cash_at=.9)
    print("-- one change at a time")
    case("Growth 5%", g1=.05); case("Growth 7%", g1=.07); case("Growth 13%", g1=.13)
    case("Exit 10x", mult=10); case("Exit 14x (old study)", mult=14); case("Exit 18x (about today's)", mult=18)
    case("Support continues in full", support=SUPPORT); case("Half of support continues", support=SUPPORT / 2)
    case("Retail earns nothing (-725)", cut=725)
    case("Stock pay 500 a year, not 218", cut=500 - SBC)
    case("Tax 25%, no exit tax", tax=.25)
    case("Net cash at half", cash_at=.5); case("Net cash at full value", cash_at=1)
    case("Pays out 60%", payout=.6)
    case("If bought at $22.37", price=22.37)
