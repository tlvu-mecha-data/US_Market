"""H&R Block (HRB) value model, 2026-12-25. USD millions, per share where stated. Run: python3 value_model.py
Whole-business method (repo rule): owner earnings before interest on the notes, less debt. A second line shows the return on the shares alone."""
SH = 123.7                 # shares, m: 121,553,093 on Oct 30, 2026 (10-Q cover) + 2.1m staff share units
DEBT = 1492.1 + 29.8       # notes, plus money still owed on past franchise purchases (Sep 30 / Jun 30, 2026)
CASH = 0                   # $390.5m on Sep 30 is not counted: the business borrows ~$0.9bn more each winter
NOTES_INTEREST = 57        # yearly interest on the three notes; the rest of the $80.6m is mostly winter borrowing

def oe(ebit=934.5, tax=.23, winter=20, amort=47.4, buys=57.6, capex=82.6, dep=75.1):
    """FY2026: pretax 853.9 + interest 80.6 = 934.5, taxed at 23%; less winter interest after tax; add write-downs of
    bought client lists (no cash), less cash spent buying franchises; less capex above depreciation. Stock pay (30.5) is already a cost."""
    return ebit * (1 - tax) - winter * (1 - tax) + amort - buys - (capex - dep)

def dcf(x, g1, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        x *= 1 + (g1 if t <= 5 else g2)
        pv += x / (1 + r) ** t
    return pv + x * (1 + gt) / (r - gt) / (1 + r) ** 10

def solve(f, target):
    lo, hi = -.6, 1.
    for _ in range(90):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > target else (lo, m)
    return lo

def case(name, g1=.03, g2=.02, gt=.02, mult=10, cash=CASH, hit=0, price=48.21, mos=.35, **k):
    x0 = oe(**k)
    net = DEBT - cash + hit
    value = (dcf(x0, g1, g2, gt) - net) / SH
    fl = [x0 * (1 + g1) ** t for t in range(1, 6)]
    ev = lambda r: sum(f / (1 + r) ** t for t, f in enumerate(fl, 1)) + fl[-1] * mult / (1 + r) ** 5
    eq = lambda r: (cash - hit + sum((f - NOTES_INTEREST * .77) / (1 + r) ** t for t, f in enumerate(fl, 1)) + (fl[-1] * mult - DEBT) / (1 + r) ** 5) / SH
    p20 = (ev(.20) - net) / SH
    buy = min(value * (1 - mos), p20)
    r_ev, r_eq = solve(ev, price * SH + net), solve(eq, price)
    print(f"{name:46} OE {x0:4.0f}  value ${value:6.2f}  less {mos:.0%} ${value*(1-mos):6.2f}  20% price ${p20:6.2f}  buy ${buy:6.2f}  return {r_ev:5.1%} business, {r_eq:5.1%} shares | 20% on shares alone ${eq(.20):6.2f}")
    return x0, value, buy

if __name__ == "__main__":
    x0, *_ = case("Base")
    case("Weak: price rises stop paying for lost clients", ebit=840, g1=.0, g2=.0, gt=.0, mult=7)
    case("Good: the company's 2029 plan is met", g1=.065, g2=.03, gt=.025, mult=11, capex=120)
    print("-- one change at a time")
    case("Growth 1%", g1=.01, g2=.01, gt=.01); case("Growth 2%", g1=.02); case("Growth 5%", g1=.05, g2=.03)
    case("Exit 8x", mult=8); case("Exit 12x", mult=12)
    case("September cash counted in full", cash=390.5)
    case("2027 guide already earned (EBIT 1,000)", ebit=1000)
    case("Average cash of 2024-26 (OE 638)", ebit=934.5 - (oe() - 638) / .77)
    case("Capex $140m from the start", capex=140)
    case("Operating profit 10% lower", ebit=934.5 * .9)
    case("$250m one-time legal cost", hit=250)
    ev = SH * 48.21 + DEBT - CASH
    print(f"EV {ev:.0f}  EV/OE {ev/x0:.1f}x  price / FY2026 EPS without the one-time tax gain {48.21/5.04:.1f}x")
