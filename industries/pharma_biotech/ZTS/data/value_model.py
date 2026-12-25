"""Zoetis (ZTS) value model, 2026-12-25. USD millions, per share where stated. Run: python3 value_model.py
Whole business: profit before interest, after stock pay and tax; then less debt, plus spare cash.
Not taken off: money for future purchases (~150 a year), the open US tax claim (~450 plus interest) and a possible EU fine; see the one-at-a-time list."""
import math
PRICE = 84.35              # Dec 24, 2026 close
SH = 406.8                 # 406.3 outstanding Oct 30, 2026 + ~0.5 for staff awards. Convertible turns into shares only above $148.20
DEBT = 9150                # face value, Sep 30, 2026 (9,049 in the books)
SPARE_CASH = 1333 + 200 - 190   # cash and time deposits, less ~2% of sales to run the business
NET = DEBT - SPARE_CASH
ADJ_2026 = 2620            # middle of the Nov 5, 2026 guide for adjusted profit; stock pay is already a cost in it
H2_RATE = 2847 * (720 + (2620 - 2147)) / (2847 - 2178 + 754)   # 2025 adjusted profit times second half 2026 over second half 2025
ADJ_NORMAL = 2500          # between the two [Guess]
INTEREST = 215 * .8        # guided net interest and other, after 20% tax; added back because debt is taken off the value
ONE_OFFS = -75             # job cuts, write-downs and deal costs that came every year 2020-2025 (~60 after tax), and more in 2026 [Inference]
EQUIPMENT = -100           # equipment spending has run well above depreciation every year [Inference]
OE = round(ADJ_NORMAL + INTEREST + ONE_OFFS + EQUIPMENT, -1)

def dcf(x, g1, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        x *= 1 + (g1 if t <= 5 else g2); pv += x / (1 + r) ** t
    return pv + x * (1 + gt) / (r - gt) / (1 + r) ** 10

def ev_at(oe, g, mult, r, n=5):
    return sum(oe * (1 + g) ** t / (1 + r) ** t for t in range(1, n + 1)) + oe * (1 + g) ** n * mult / (1 + r) ** n

def case(name, oe=OE, g1=.025, g2=.015, gt=.025, mult=13, mos=.40, price=PRICE, net=NET):
    value = (dcf(oe, g1, g2, gt) - net) / SH
    p20 = (ev_at(oe, g1, mult, .20) - net) / SH
    lo, hi = -.6, 1.
    for _ in range(90):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g1, mult, m) > price * SH + net else (lo, m)
    print(f"{name:56} OE {oe:5.0f} value ${value:6.2f} less {mos:.0%} ${value*(1-mos):6.2f} 20% price ${p20:6.2f} BUY ${min(value*(1-mos), p20):6.2f} return {lo:6.1%} EV/OE {(price*SH+net)/oe:4.1f}x")
    return value

if __name__ == "__main__":
    print("second-half rate", round(H2_RATE), "OE", OE, "net debt", NET)
    # fair multiple five years out, at 10%, with years 6-10 growth and then the long-run rate
    print("fair multiple in year 5", round(dcf(1, .015, .015, .025) , 1))
    case("Base")
    case("Weak: rivals and copies keep winning", oe=2100, g1=-.02, g2=-.03, gt=0, mult=9)
    case("Good: new drugs work, copies come slowly", oe=2700, g1=.06, g2=.035, gt=.03, mult=18)
    print("-- one change at a time")
    case("Profit at the 2026 guide, no cut for 2027", oe=OE+120)
    case("Profit at the second-half rate", oe=OE-120)
    case("Growth 0%, 0%, then 2.5%", g1=0, g2=0); case("Growth 4%, 3%, 3%", g1=.04, g2=.03, gt=.03)
    case("Old file: profit 2,675, growth 6/4.5/3, sale 18x, 30%", oe=2675, g1=.06, g2=.045, gt=.03, mult=18, mos=.30)
    case("Sale at 11x", mult=11); case("Sale at 15x", mult=15); case("Sale at today's multiple", mult=(PRICE*SH+NET)/OE)
    case("Margin of safety 30%", mos=.30)
    case("Full US tax claim (450 + ~150 interest)", net=NET+600); case("Largest EU fine (~930)", net=NET+930)
    case("Purchases of 150 a year taken off", oe=OE-150)
    # shares valued on their own at 10%, with debt left in place at its own cost
    e = OE - INTEREST; print("debt at its own cost: value", round((dcf(e, .027, .016, .025))/SH, 2), "less 40%", round(.6*dcf(e, .027, .016, .025)/SH, 2))
    ni = dict(zip(range(2015, 2026), [339,821,864,1428,1500,1638,2037,2114,2344,2486,2673]))
    adj = dict(zip(range(2015, 2027), [889,975,1185,1525,1755,1844,2240,2297,2457,2693,2847,2620]))
    div = dict(zip(range(2015, 2027), [174,193,216,261,330,404,509,631,716,812,897,870]))
    eq = dict(zip(range(2014, 2026), [1311,1068,1487,1770,2185,2708,3769,4543,4405,4997,4770,3331]))
    dil = dict(zip(range(2015, 2027), [502.0,498.2,493.2,486.9,481.8,479,477,470.4,462.3,454.8,443.8,416.0]))
    bb = {2015:(4.34,199),2016:(6.34,300),2017:(8.28,500),2018:(8.23,698),2019:(5.8,626),2020:(1.8,250),2021:(4.0,743),2022:(9.5,1594),
          2023:(6.3,1102),2024:(10.5,1865),2025:(23.9,3226),2026:(17.7,1659)}
    n = sum(a for a,_ in bb.values()); d = sum(c for _,c in bb.values())
    print("buybacks: shares", round(n,1), "cost", d, "avg", round(d/n,2), "| 2021-26", round(sum(bb[y][1] for y in range(2021,2027))/sum(bb[y][0] for y in range(2021,2027)),2), sum(bb[y][1] for y in range(2021,2027)))
    print("ROE on start equity", {y: f"{ni[y]/eq[y-1]:.0%}" for y in ni}, "5y avg", f"{sum(ni[y]/eq[y-1] for y in range(2021,2026))/5:.0%}")
    cum = 0; out = {}
    for y in range(2015, 2026):
        out[y] = f"{ni[y]/(eq[y-1]+cum):.0%}"; cum += bb[y][1]
    print("ROE, buybacks since 2015 put back", out, "2026", f"{2310/(3331+cum):.0%}")
    for a, b in ((2015, 2025), (2015, 2026), (2020, 2025), (2020, 2026)):
        kept = sum(adj[y]-div[y] for y in range(a+1, b+1)); ea, eb = adj[a]/dil[a], adj[b]/dil[b]
        keps = sum((adj[y]-div[y])/dil[y] for y in range(a+1, b+1)); gn, ge = adj[b]/adj[a], eb/ea; k = b-a
        print(f"{a}-{b}: adjusted profit {gn**(1/k)-1:.1%}/yr, per share {ge**(1/k)-1:.1%}/yr, buyback part {1-math.log(gn)/math.log(ge):.0%}; kept {kept}; cents per $ kept: total {100*(adj[b]-adj[a])/kept:.0f}, per share {100*(eb-ea)/keps:.0f}")
    cfo = [713,1346,1790,1795,2126,2213,1912,2353,2953,2904]; cap=[216,224,338,460,453,477,586,732,655,621]; sbc=[37,44,53,67,59,58,62,60,74,83]
    print("2016-25 cash after equipment and stock pay", sum(cfo)-sum(cap)-sum(sbc), "vs reported profit", sum(list(ni.values())[1:]))
