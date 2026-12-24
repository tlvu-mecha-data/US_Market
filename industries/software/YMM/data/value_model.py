"""Full Truck Alliance (YMM) value model, 2026-12-24. RMB millions in, USD per ADS out. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                      # yuan per dollar, Dec 24, 2026 central rate
SH = 1042.1                     # diluted ADS, m (Q3 2026: 20,842.5m shares / 20)

# --- cash at Sep 30, 2026
GROSS = 35500 - 586 - 330 - 2000   # cash, deposits, wealth products; less October dividend, restricted cash, day-to-day needs [Guess]
USD_PART = 2902 - 262.5 - 50 + 80  # $m: dollars at Dec 31, 2025 less 2026 payouts plus interest [Inference: all payouts came from here]
SPARE = GROSS / FX                 # $m
CNY_PART = SPARE - USD_PART

# --- operating profit, last 12 months to Sep 30, 2026
REPORTED = 1027.9 + 1006.0 + 1486.1 + 1609.8
SPREAD = 227 + 333 + 397 + 523     # freight brokerage revenue less its taxes net of grants [Inference]
CREDIT = 978 - 407                 # loan revenue (part estimated) less provisions
TRANSACTION = 1487.5 + 1393.1 + 1766.4 + 1819.6

def dcf(oe, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, keep_spread=.5, credit_left=150, step=400, fee_cut=0, tax=.28, g1=.08, g2=.04, gt=.02, mult=12,
         usd=.9, cny=.6, loans=.85, stakes=.5, payout=450, price=9.10, show=True):
    op = REPORTED - SPREAD * (1 - keep_spread) - (CREDIT - credit_left) + step - TRANSACTION * fee_cut
    oe0 = op * (1 - tax) / FX
    share = (USD_PART * usd + CNY_PART * cny) / SPARE       # part of the cash we count
    other = (2095 * loans + 1128 * stakes - 1408) / FX      # loans still out, stakes in other companies, less outside owners
    value = (dcf(oe0, g1, g2, gt) + SPARE * share + other) / SH
    oe, cash = oe0, SPARE
    for _ in range(5):
        oe *= 1 + g1
        cash += oe + cash * .025 * .8 - payout              # 2.5% interest, taxed
    end = oe * mult + cash * share + other
    pv = lambda r: sum(payout / (1 + r) ** t for t in range(1, 6)) + end / (1 + r) ** 5
    lo, hi = -.5, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(mid) > price * SH else (lo, mid)
    p20 = pv(.20) / SH
    if show:
        print(f"{name:34} op {op:5.0f}  OE ${oe0:4.0f}m  cash@{share:3.0%}  value ${value:5.2f}  -40% ${value*.6:5.2f}  20%/yr ${p20:5.2f}  BUY ${min(value*.6, p20):5.2f}  return at ${price} {lo:5.1%}")
    return op, oe0, share, other, value, p20, lo

if __name__ == "__main__":
    print(f"spare cash ${SPARE:.0f}m (${SPARE/SH:.2f}/ADS): dollars {USD_PART:.0f}, yuan {CNY_PART:.0f}; LTM op {REPORTED:.0f}, brokerage {SPREAD}, loans {CREDIT}")
    case("Base")
    case("Weak", keep_spread=0, credit_left=0, step=0, fee_cut=2/11, tax=.30, g1=.03, g2=.02, gt=.01, mult=8, usd=.7, cny=.4, loans=.7, stakes=.2)
    case("Good", keep_spread=1, step=600, tax=.25, g1=.11, g2=.05, gt=.03, mult=15, usd=.95, cny=.8, loans=.95, stakes=1, payout=600)
    print("-- one change at a time")
    case("No brokerage profit", keep_spread=0); case("All brokerage profit stays", keep_spread=1)
    case("Commission cut like Huolala (2/11)", fee_cut=2/11)
    case("Growth 5%", g1=.05); case("Growth 11%", g1=.11); case("Exit 10x", mult=10); case("Exit 15x", mult=15)
    case("All cash at half", usd=.5, cny=.5); case("All cash at full value", usd=1, cny=1)
    case("Tax 20% (old study)", tax=.20)
    case("Payout $900m a year", payout=900)
