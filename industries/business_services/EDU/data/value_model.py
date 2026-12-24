"""New Oriental (EDU) value model, 2026-12-24. USD millions, per ADS where stated. Run: python3 value_model.py
Year-by-year check of the return, because tools/valuation.py counts all spare cash as received on day one."""
SH = 156.9                       # diluted ADS, m (6-K Q1 FY2027: 1,568.8m shares / 10)
GROSS = 5618.6 - 840 - 155       # cash, term deposits, short-term investments at 31 Aug 2026, less East Buy's own cash (est.), less $1.00 dividend paid Dec 2026
FREE = GROSS - 2121              # less prepaid tuition

def dcf(oe, g1, g2, gt, r=0.10):
    pv = 0
    for t in range(1, 11):
        oe *= 1 + (g1 if t <= 5 else g2)
        pv += oe / (1 + r) ** t
    return pv + oe * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, op=612, tax=.30, growth_capex=68, g1=.08, g2=.04, gt=.02, exit_mult=12, cash=.8, eastbuy=930, lt=195, payout=500, price=44.81):
    oe0 = op * (1 - tax) - growth_capex
    value = (dcf(oe0, g1, g2, gt) + FREE * cash + eastbuy + lt) / SH
    oe, free = oe0, FREE
    for _ in range(5):
        oe *= 1 + g1
        free += oe + GROSS * .018 * .7 - payout      # 1.8% interest, taxed
    end = oe * exit_mult + free * cash + eastbuy * 1.05 ** 5 + lt
    pv = lambda r: sum(payout / (1 + r) ** t for t in range(1, 6)) + end / (1 + r) ** 5
    lo, hi = -.5, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(mid) > price * SH else (lo, mid)
    p20 = pv(.20) / SH
    print(f"{name:32} OE {oe0:4.0f}  value ${value:6.2f}  -40% ${value*.6:6.2f}  20%-a-year price ${p20:6.2f}  buy ${min(value*.6,p20):6.2f}  return at ${price} {lo:5.1%}")

case("Base")
case("Weak", op=480, g1=.05, g2=.02, gt=.01, exit_mult=8, cash=.5, eastbuy=600, lt=100)
case("Good", op=640, g1=.11, g2=.05, gt=.03, exit_mult=15, cash=.95, eastbuy=1500, lt=300)
print("-- one change at a time")
case("Growth 5%", g1=.05); case("Growth 10%", g1=.10); case("Exit 10x", exit_mult=10); case("Exit 13x", exit_mult=13)
case("Cash at full value", cash=1.0); case("Cash at half", cash=.5); case("East Buy at market price", eastbuy=2020)
print(f"-- left after a second ban: ${(FREE*.8+930+195)/SH:.2f} before closing costs")
