"""Tencent Music (TME) value model, 2026-12-24. RMB millions in, USD per ADS out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                       # yuan per dollar, Dec 24, 2026
SH = 1579.9                      # diluted ADS, m (Q3 2026)

# --- operating profit of the business itself: reported less interest income less other gains
Q = {"Q4 25": (2840, 258, -33), "Q1 26": (2647, 246, 66), "Q2 26": (3035, 229, 152), "Q3 26": (2720, 256, 173)}
CLEAN = {k: a - b - c for k, (a, b, c) in Q.items()}
LTM = sum(CLEAN.values())
RUN = CLEAN["Q3 26"] * 4

# --- cash at Sep 30, 2026
CASH = 22633 + 12719 + 16140     # cash, term deposits short and long
PREPAID = 4844 + 480             # members' money already paid for service still owed
DEBT = 10034 + 5878 + 5855       # notes and bank loans
SPARE = (CASH - PREPAID - DEBT) / FX

# --- stakes: Spotify at Dec 24 price, the rest at Sep 30 book
SPOT_SH = 4.276                  # m shares: half of the 8.55m issued in the 2017 swap [Inference from 20-F: ~2.5%, and year-end values]
SPOTIFY = SPOT_SH * 621.60
UMG = 18608 / FX - SPOT_SH * 487.38
OTHER = (2759 + 1019 + 55) / FX  # SM Entertainment and other associates, small investments
STAKES = SPOTIFY + UMG + OTHER
MINORITY = 276 * 12 / FX         # outside owners' share of profit, last 12 months, at 12x

def dcf(oe, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, op=9500, tax=.22, g1=.03, g2=.03, gt=.02, mult=11, cash=.75, stakes=.6, payout=900, price=10.60, show=True):
    oe0 = op * (1 - tax) / FX
    other = STAKES * stakes - MINORITY
    value = (dcf(oe0, g1, g2, gt) + SPARE * cash + other) / SH
    oe, c = oe0, SPARE
    for _ in range(5):
        oe *= 1 + g1
        c += oe + c * .02 * .8 - payout          # 2% interest, taxed
    end = oe * mult + c * cash + other
    pv = lambda r: sum(payout / (1 + r) ** t for t in range(1, 6)) + end / (1 + r) ** 5
    lo, hi = -.5, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(mid) > price * SH else (lo, mid)
    p20 = pv(.20) / SH
    if show:
        print(f"{name:42} OE ${oe0:5.0f}m  value ${value:5.2f}  -40% ${value*.6:5.2f}  20%/yr ${p20:5.2f}  BUY ${min(value*.6, p20):5.2f}  return at ${price} {lo:5.1%}")
    return oe0, value, p20, lo

if __name__ == "__main__":
    print("clean operating profit", CLEAN, "LTM", LTM, "Q3 x4", RUN)
    print(f"cash {CASH}, spare ${SPARE:.0f}m = ${SPARE/SH:.2f}/ADS; stakes ${STAKES:.0f}m = ${STAKES/SH:.2f}/ADS (Spotify {SPOTIFY:.0f}, UMG {UMG:.0f}, other {OTHER:.0f}); minority ${MINORITY:.0f}m")
    case("Base")
    case("Weak", op=7500, tax=.25, g1=-.02, g2=0, gt=0, mult=7, cash=.5, stakes=.4, payout=600)
    case("Good", op=10500, tax=.19, g1=.07, g2=.04, gt=.03, mult=14, cash=.9, stakes=.8, payout=1200)
    print("-- one change at a time")
    case("Last 12 months as is (9,895)", op=LTM); case("Q3 pace x4 (9,164)", op=RUN)
    case("Add back purchase write-offs (+900)", op=10400)
    case("Growth 0%", g1=0, g2=0); case("Growth 6% then 4%", g1=.06, g2=.04)
    case("Exit 9x", mult=9); case("Exit 13x (old study)", mult=13)
    case("Cash and stakes at full value", cash=1, stakes=1); case("Cash at half, stakes at zero", cash=.5, stakes=0)
    case("Tax 17% (no tax on leaving China)", tax=.17); case("Payout $1.2B a year", payout=1200)
