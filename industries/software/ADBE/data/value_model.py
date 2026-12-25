"""Adobe (ADBE) value model, 2026-12-25. USD millions, per share where stated. Run: python3 value_model.py
Whole business: operating profit after stock pay, plus write-downs on past purchases, less normal tax; then less debt, plus spare cash.
Not counted, both small: customers paying ahead as sales grow (~+110 a year) and equipment running below depreciation (~+250 a year).
Not taken off: money for future purchases (~600 a year lately), so growth here means growth without purchases."""
import math
PRICE = 209.30             # Dec 24, 2026 close
SH = 386.0                 # shares, m: 391 on Aug 28, less 8.2 bought in Q4, plus new and unvested staff shares [Inference]
DEBT = 1349 + 4743         # Nov 27, 2026
SPARE_CASH = 4726 + 1221 - 1000   # cash and short-term investments less 1,000 to run the business
NET = DEBT - SPARE_CASH
TAX = .22                  # FY2026 22.4%, FY2027 guide 20.5%
EBITA = 9428 + 70 + 92 + 202   # FY2026 GAAP operating income + goodwill write-off + legal charge + write-downs of bought products

def dcf(x, g1, g2, gt, r=.10):
    pv = 0
    for t in range(1, 11):
        x *= 1 + (g1 if t <= 5 else g2); pv += x / (1 + r) ** t
    return pv + x * (1 + gt) / (r - gt) / (1 + r) ** 10

def ev_at(oe, g, mult, r, n=5):
    return sum(oe * (1 + g) ** t / (1 + r) ** t for t in range(1, n + 1)) + oe * (1 + g) ** n * mult / (1 + r) ** n

def case(name, ebita=EBITA, g1=.025, g2=.02, gt=.02, mult=11, tax=TAX, mos=.40, price=PRICE):
    oe = ebita * (1 - tax)
    value = (dcf(oe, g1, g2, gt) - NET) / SH
    p20 = (ev_at(oe, g1, mult, .20) - NET) / SH
    lo, hi = -.6, 1.
    for _ in range(90):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ev_at(oe, g1, mult, m) > price * SH + NET else (lo, m)
    print(f"{name:58} OE {oe:5.0f} value ${value:6.2f} less {mos:.0%} ${value*(1-mos):6.2f} 20% price ${p20:6.2f} BUY ${min(value*(1-mos), p20):6.2f} return {lo:6.1%} EV/OE {(price*SH+NET)/oe:4.1f}x")
    return oe, value

if __name__ == "__main__":
    oe, v = case("Base")
    case("Weak: AI takes creative work, sales shrink, margin -8pt", ebita=EBITA*.78, g1=-.03, g2=-.03, gt=-.03, mult=7)
    case("Good: AI adds use, growth back to 7%", ebita=EBITA*1.02, g1=.07, g2=.04, gt=.03, mult=16)
    print("-- one change at a time")
    case("Growth 0%", g1=0, g2=0, gt=0); case("Growth 4%/3%/3% (old file)", g1=.04, g2=.03, gt=.03)
    case("Sale at 9x", mult=9); case("Sale at 13x", mult=13); case("Sale at 14x (old file)", mult=14)
    case("Profit 10% lower", ebita=EBITA*.9); case("Old file's profit (6,800)", ebita=6800/.78)
    case("Future purchases of 600 a year taken off", ebita=EBITA-600/.78)
    case("Margin of safety 30%", mos=.30); case("Tax 20.5%", tax=.205)
    ni = dict(zip(range(2015, 2027), [629.6,1168.8,1694,2591,2951,5260,4822,4756,5428,5560,7130,7293]))
    eq = dict(zip(range(2014, 2027), [6775.9,7001.6,7424.8,8459,9362,10530,13264,14797,14051,16518,14105,11623,12161]))
    eps = dict(zip(range(2015, 2027), [1.24,2.32,3.38,5.20,6.00,10.83,10.02,10.10,11.82,12.36,16.70,18.27]))
    bb = {2016:(10.4,97.16),2017:(8.2,134.20),2018:(8.7,230.43),2019:(9.9,270.23),2020:(8.0,376.38),2021:(7.2,536.17),
          2022:(15.7,(10.4*375.03+5.3*451.55)/15.7),2023:(11.5,4400/11.5),2024:(17.5,9500/17.5),2025:(30.8,11281/30.8),2026:(34.2,8840/34.2)}
    n = sum(a for a, _ in bb.values()); d = sum(a*p for a, p in bb.values())
    print("buybacks", {y: (a, round(p, 2), round(a*p)) for y, (a, p) in bb.items()}, "| shares", round(n, 1), "cost", round(d), "avg", round(d/n, 2))
    n5 = [bb[y] for y in range(2021, 2027)]; print("2021-26 shares", round(sum(a for a,_ in n5),1), "cost", round(sum(a*p for a,p in n5)), "avg", round(sum(a*p for a,p in n5)/sum(a for a,_ in n5),2))
    print("ROE on start equity", {y: f"{ni[y]/eq[y-1]:.0%}" for y in ni})
    cum = 0
    out = {}
    for y in range(2016, 2027):
        out[y] = f"{ni[y]/(eq[y-1]+cum):.1%}"; cum += bb[y][0]*bb[y][1]
    print("ROE with buybacks since 2016 put back", out)
    for a, b in ((2015, 2026), (2021, 2026), (2025, 2026)):
        kept = sum(ni[y] for y in range(a+1, b+1)); keps = sum(eps[y] for y in range(a+1, b+1))
        gn, ge = ni[b]/ni[a], eps[b]/eps[a]; k = b-a
        print(f"{a}-{b}: profit x{gn:.2f} ({gn**(1/k)-1:.1%}/yr), per share x{ge:.2f} ({ge**(1/k)-1:.1%}/yr), buyback part of per-share growth {1-math.log(gn)/math.log(ge):.0%}; cents per $ kept: total {100*(ni[b]-ni[a])/kept:.1f}, per share {100*(eps[b]-eps[a])/keps:.1f}")
