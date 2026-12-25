"""Grand Canyon Education (LOPE) value model, 2026-12-25. USD millions, per share where stated. Run: python3 value_model.py
All free cash is assumed to be paid out each year (it all goes to buybacks), so the return does not depend on the buyback price."""
SH = 25.5            # shares, m (25,510,517 on Nov 2, 2026, 10-Q cover)
CASH = 162.1 - 35.6  # Sep 30 cash and investments, less October buybacks that got the count down to 25.5m
WORK = 50            # kept back to run the business: about three weeks of costs [Guess]

def oe(op=321, tax=.24, amort=8.4, capex_gap=-3, legal=5):
    # 2026 guide operating income, taxed; add non-cash Orbis amortization; less capex above ordinary depreciation; less a yearly allowance for cases
    return op * (1 - tax) + amort + capex_gap - legal

def dcf(x, g1, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        x *= 1 + (g1 if t <= 5 else g2)
        pv += x / (1 + r) ** t
    return pv + x * (1 + gt) / (r - gt) / (1 + r) ** 10

def case(name, g1=.04, g2=.03, gt=.02, mult=11, cash=CASH - WORK, hit=0, price=112.23, mos=.35, show=True, **k):
    x0 = oe(**k)
    value = (dcf(x0, g1, g2, gt) + cash - hit) / SH
    flows = [x0 * (1 + g1) ** t for t in range(1, 6)]
    pv = lambda r: (cash - hit + sum(f / (1 + r) ** t for t, f in enumerate(flows, 1)) + flows[-1] * mult / (1 + r) ** 5) / SH
    lo, hi = -.5, 1.
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m) > price else (lo, m)
    buy = min(value * (1 - mos), pv(.20))
    if show:
        print(f"{name:44} OE {x0:4.0f}  value ${value:6.2f}  less {mos:.0%} ${value*(1-mos):6.2f}  20% price ${pv(.20):6.2f}  buy ${buy:6.2f}  return at ${price} {lo:5.1%}")
    return x0, value, buy, lo

if __name__ == "__main__":
    case("Base")
    case("Weak: margin 23%, no growth, 8x, $100M case", op=267, g1=.0, g2=.01, gt=.01, mult=8, hit=100)
    case("Good: 7% growth, 13x", g1=.07, g2=.04, gt=.025, mult=13, legal=2)
    print("-- one change at a time")
    case("Growth 2%", g1=.02, g2=.02); case("Growth 6%", g1=.06, g2=.04)
    case("Exit 9x", mult=9); case("Exit 13x", mult=13)
    case("Operating margin 3 points lower", op=321 - 35)
    case("One-time $100M case cost", hit=100)
    case("All cash counted", cash=CASH)
    case("Fee cut from 60% to 55% of tuition", op=321 - 1161 * .89 * 5 / 60)
    x0 = oe(); ev = SH * 112.23 - (CASH - WORK)
    print(f"EV {ev:.0f}  EV/OE {ev/x0:.1f}x")
