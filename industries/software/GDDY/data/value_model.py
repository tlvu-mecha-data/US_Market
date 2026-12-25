"""GoDaddy (GDDY) value model, 2026-12-25. USD millions, per share where stated. Run: python3 value_model.py
Whole business: owner cash before interest, full tax, stock pay already a cost; then less debt, less the patent verdict,
plus the saved tax losses counted once, plus spare cash. Money customers pay ahead is counted only as far as sales grow."""
PRICE = 105.16             # Dec 24, 2026 close
SH = 123.0                 # shares, m: "fully diluted" on Oct 26, 2026 (Q3 call); 121,274,701 basic on Oct 23 (10-Q cover)
DEBT = 3810.7              # principal, Sep 30, 2026
SPARE_CASH = 1119.8 - 89 - 400   # Sep 30 cash, less ~89 of October buybacks, less 400 to run the business
PATENT = 240 * .76         # Express Mobile: $170.0m verdict upheld May 2026 + interest (plaintiff asked ~87); guess 240 before tax
TAX_ASSET = 600            # saved losses and credits (845.7 on the books) at what they are worth today
FLOAT = 3531.8 - 790.7     # paid ahead by customers, less fees paid ahead to registries
INTEREST = 185             # yearly interest once the cheap swaps end in August 2027 (~150 in 2026)
TAX = .24

EBITA = 1332.5 + 37.7      # last four quarters to Sep 2026: operating income + write-down of bought businesses

def dcf(x, float0, g1, g2, gt, r=.10):
    pv, f = 0, float0
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        x *= 1 + g
        add = f * g; f *= 1 + g
        pv += (x + add) / (1 + r) ** t
    return pv + (x * (1 + gt) + f * gt) / (r - gt) / (1 + r) ** 10

def solve(f, target):
    lo, hi = -.6, 1.
    for _ in range(90):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > target else (lo, m)
    return lo

def case(name, g1=.035, g2=.025, gt=.02, mult=12, ebita=EBITA, tax=TAX, mos=.35, asset=TAX_ASSET, patent=PATENT, price=PRICE, sh=SH, show=True):
    x0 = ebita * (1 - tax)
    oe = x0 + FLOAT * g1
    net = DEBT - SPARE_CASH + patent - asset
    value = (dcf(x0, FLOAT, g1, g2, gt) - net) / sh
    fl = [x0 * (1 + g1) ** t + FLOAT * (1 + g1) ** (t - 1) * g1 for t in range(1, 6)]
    ev = lambda r: sum(f / (1 + r) ** t for t, f in enumerate(fl, 1)) + fl[-1] * mult / (1 + r) ** 5
    # shares alone: debt stays, interest paid each year
    eq = lambda r: (SPARE_CASH - patent + asset + sum((f - INTEREST * (1 - tax)) / (1 + r) ** t for t, f in enumerate(fl, 1)) + (fl[-1] * mult - DEBT) / (1 + r) ** 5) / sh
    p20 = (ev(.20) - net) / sh
    buy = min(value * (1 - mos), p20)
    if show:
        print(f"{name:52} OE {oe:4.0f} value ${value:6.2f} less {mos:.0%} ${value*(1-mos):6.2f} 20% price ${p20:6.2f} buy ${buy:6.2f} return {solve(ev, price*sh+net):5.1%} business {solve(eq, price):5.1%} shares | 20% on shares ${eq(.20):6.2f}")
    return oe, value, buy, net

if __name__ == "__main__":
    oe, v, b, net = case("Base")
    case("Weak: AI takes site building, names leave, margin -5pt", ebita=EBITA*.85, g1=0., g2=0., gt=0., mult=8, asset=450)
    case("Good: 2028 re-acceleration comes, margins rise", ebita=EBITA*1.05, g1=.065, g2=.04, gt=.025, mult=15)
    print("-- one change at a time")
    case("Growth 2%", g1=.02, g2=.02); case("Growth 5%/3%", g1=.05, g2=.03)
    case("Sale at 10x", mult=10); case("Sale at 14x (old file)", mult=14)
    case("Profit 10% lower", ebita=EBITA*.9); case("Q3 2026 pace (4 x 365.2)", ebita=4*(362.5+2.7))
    case("Tax asset at nothing", asset=0); case("Tax asset at book 845.7", asset=845.7)
    case("Patent wiped out on appeal", patent=0); case("Old file's MOS 30%", mos=.30); case("MOS 40%", mos=.40)
    ev = SH * PRICE + net
    print(f"net claims {net:.0f}  EV {ev:.0f}  EV/OE {ev/oe:.1f}x")
    print("-- company 'free cash flow' $1,744m (last four quarters) to owner cash")
    cfo = 1599.4 + 1401.7 - 1228.8
    print("CFO", cfo, "less stock pay 289.6 less capex ~28 less missing tax ~263 =", round(cfo - 289.6 - 28 - 263, 1), "| model after interest:", round(oe - 150 * .76, 1))
    print("-- 20 cent test per share: spent on buybacks, deals and the 2020 tax-deal buyout, divided by the year's average shares")
    sp={2020:((424.7+849.8+15.0+541.7),172),2021:((367.7+202.1+40+526.0),168.5),2022:((69.6+1300.1),160.7),2023:((35.4+1264.4),148.2),2024:(668.1,141.8),2025:(1601.9,138.0),2026:((20+1311.1),128.0)}
    k=sum(a/b for a,b in sp.values()); print("spent per share", round(k,1), "gain per share", round(lt0:=(EBITA*.76-150*.76)/SH-.97,2), "cents", round(lt0/k*100,1))
    print("-- buybacks")
    bb = {2019:(7.125,458.6),2020:(9.986,541.7),2021:(6.925,526.0),2022:(16.844,1300.1),2023:(17.36,1264.4),2024:(5.179,668.1),2025:(10.22,1601.9),"9M26":(14.585,1311.1)}
    n=sum(a for a,_ in bb.values()); d=sum(c for _,c in bb.values())
    print({k:round(c/a,2) for k,(a,c) in bb.items()}, "shares", round(n,2), "cost", round(d,1), "avg", round(d/n,2))
    print("share count", 174.803, "->", 121.275, "fall", round(174.803-121.275,1), "new shares to staff etc", round(n+.9-(174.803-121.275),1), "share of bought", round((n+.9-(174.803-121.275))/(n+.9),3))
    print("-- return on equity: reported start-of-year equity, and with buybacks (and the 2020 tax-deal charge) put back")
    eqs={2018:824.5,2019:782.1,2020:-11.8,2021:83.2,2022:-329.3,2023:62.2,2024:692.1}
    ni={2019:138.4,2020:180.6,2021:242.8,2022:352.9,2023:403.8*.76,2024:765.4*.76,2025:1020.0*.76}
    cum=275.0
    for y in range(2019,2026):
        add = cum + (674.7 if y>2020 else 0) - (1014.0+0 if y>2023 else 0)
        s=eqs[y-1]; print(y, "NI normal", round(ni[y],1), "start equity", s, "plain ROE", f"{ni[y]/s:.0%}" if s>0 else "no meaning", "| with buybacks back", round(s+add,1), f"{ni[y]/(s+add):.1%}")
        cum+=bb[y][1]
    print("-- 20 cent test, 2019 to last four quarters")
    e19=(202.6+209.7-88)*.76; l19=e19-92.1*.76; lt=EBITA*.76-150*.76
    kept=424.7+367.7+69.6+15.0+202.1+35.4+20+849.8+sum(c for y,(a,c) in bb.items() if y!=2019)
    print("owner cash after interest 2019", round(l19), "now", round(lt), "kept/spent", round(kept), "cents per dollar", round((lt-l19)/kept*100,1), "| per share", round(l19/181.7,2), "->", round(lt/SH,2))
