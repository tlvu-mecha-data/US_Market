"""Trip.com Group (TCOM) value model, 2026-12-24. RMB millions in, USD per ADS out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                      # yuan per dollar, Dec 24, 2026 central rate
BASIC, OPT, STRIKE = 618.4, 84.26, 24.22   # m shares (Q3 2026 basic average); options at Dec 31, 2025 and their average price

# --- cash at Sep 30, 2026
CASH = 53366 + 26891 + 18903       # cash incl. restricted, short-term investments, deposits held to maturity
FLOAT = (21371 + 23794 + 21140) - (19342 + 27497)   # owed to suppliers, travelers and others, less what others owe it and prepaid
DEBT = 30566 + 67                  # all borrowings, incl. $1.5B convertible and $0.5B notes exchangeable into H World shares
SPARE = CASH - FLOAT - DEBT        # net spare cash

# --- stakes in other companies
HKD = FX / 7.79
TONGCHENG = .27 * 18880 * HKD      # 27% at the Nov 27 market value [Reference]
MMYT = .17 * 5320 * FX             # 17% at the Dec 24 market value
BTG = 1600                         # 9%, carrying value at Dec 31, 2025
FAIR = 15820                       # shares at fair value, Dec 31, 2025 (H World, China Eastern and others)
OTHER = (4600 + 2500 + 970 + 340) * .5      # funds and unlisted, at half [Guess]
GIVEN = (13.8 * 53.48 - 500) * FX  # H World shares the note holders can take, worth more than the notes
STAKES = TONGCHENG + MMYT + BTG + FAIR + OTHER - GIVEN
NCI = 1682 + 184

LTM = 2534 + 3945 + 3718 + 122 + 5500       # operating profit, 4 quarters to Sep 30, 2026, before the 5,180 of antitrust fine and refund

def shares(p):                     # options count for what they are worth at price p
    return BASIC + OPT * max(0, 1 - STRIKE / p)

def solve(total):                  # price where price * shares(price) = total ($m)
    lo, hi = .5, 500
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * shares(m) < total else (lo, m)
    return lo

def dcf(oe, g1, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, hotel=1600, tickets=600, tax=.21, g1=.07, g2=.04, gt=.02, mult=12, cash_at=.7, stakes_at=.6,
         payout=1200, price=43.20, show=True):
    op = LTM - hotel - tickets
    oe0 = op * (1 - tax) / FX
    cash0 = SPARE / FX
    other = (STAKES * stakes_at - NCI) / FX
    value = solve(dcf(oe0, g1, g2, gt) + cash0 * cash_at + other)
    oe, cash = oe0, cash0
    for _ in range(5):
        oe *= 1 + g1
        cash += oe + cash * .02 * .8 - payout       # 2% interest, taxed
    end = oe * mult + cash * cash_at + other
    pv = lambda r: sum(payout / (1 + r) ** t for t in range(1, 6)) + end / (1 + r) ** 5
    lo, hi = -.5, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m) > price * shares(price) else (lo, m)
    p20 = solve(pv(.20))
    if show:
        print(f"{name:36} op {op:6.0f} OE ${oe0:5.0f}m value ${value:5.2f} -40% ${value*.6:5.2f} 20%/yr ${p20:5.2f} BUY ${min(value*.6,p20):5.2f} return at ${price} {lo:5.1%}")
    return op, oe0, other, value, p20, lo

if __name__ == "__main__":
    s = shares(43.2)
    print(f"cash {CASH} float {FLOAT} debt {DEBT} spare {SPARE} = ${SPARE/FX:.0f}m ${SPARE/FX/s:.2f}/sh; stakes {STAKES:.0f} (Tongcheng {TONGCHENG:.0f}, MMYT {MMYT:.0f}, given {GIVEN:.0f}); LTM {LTM}; shares {s:.1f} mcap ${43.2*s:.0f}m")
    case("Base")
    case("Weak", hotel=3600, tickets=1500, tax=.25, g1=.03, g2=.02, gt=.01, mult=9, cash_at=.5, stakes_at=.4, payout=900)
    case("Good", hotel=800, tickets=200, tax=.19, g1=.10, g2=.06, gt=.03, mult=15, cash_at=.9, stakes_at=.8, payout=1800)
    print("-- one change at a time")
    case("No fee loss at all", hotel=0, tickets=0)
    case("Hotel fee falls 2 points", hotel=3600); case("Hotel fee falls 3 points", hotel=5400)
    case("Growth 4%", g1=.04); case("Growth 10%", g1=.10); case("Exit 10x", mult=10); case("Exit 14x (old study)", mult=14)
    case("Net cash at half", cash_at=.5); case("Net cash at full value", cash_at=1)
    case("Stakes at zero", stakes_at=0); case("Stakes at full value", stakes_at=1)
    case("Tax 17% (old study)", tax=.17); case("Tax 25%", tax=.25)
    case("Pays out $2,000m a year", payout=2000); case("Pays out $800m a year", payout=800)
