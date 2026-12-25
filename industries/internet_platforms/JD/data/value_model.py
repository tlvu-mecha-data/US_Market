"""JD.com (JD) value model, 2026-12-25. RMB billions in, USD per ADS out. Run: python3 value_model.py
Year by year, because the answer hangs on how fast the losses of the new businesses shrink,
and because tools/valuation.py counts all spare cash as received on day one."""
FX = 6.704                      # yuan per dollar, Dec 24, 2026
EUR = 7.85                      # yuan per euro, rounded [Inference]
PRICE = 27.32                   # Dec 24, 2026 close

# --- shares, millions of ADS (1 ADS = 2 ordinary shares)
OUT = 2691 / 2                  # Sep 30, 2026
SH = OUT + 26                   # plus share awards still to be handed out (~72M ordinary at end 2025, part vested since) [Inference]
                                # the $2.0B convertible is counted as debt, so its 43.8M ADS are not added

# --- money at Sep 30, 2026 (RMB B)
CASH = 82.637 + 10.166 + 121.860        # cash, restricted cash, short-term investments
LONG = 37.1                             # marketable securities and other investments, much of it long deposits
DEBT = 7.226 + 13.422 + 16.535 + 36.484
SUPPLIERS = 197.6 - 116.2 - 30.0 - 7.5  # payables less goods on the shelf, receivables and advances to suppliers
CUSTOMERS = 44.4                        # paid ahead by customers
ACCRUED = 51.4                          # wages, taxes, other bills: kept back only in the weak case
CECO = (1.335 + .330) * EUR             # paid Nov 12, 2026 for 59.8%, plus up to EUR 330M for the 14.8% it is now bidding for
INVEST = 60.0                           # part-owned companies, book value
SPARE = CASH + LONG - DEBT - SUPPLIERS - CUSTOMERS - CECO

# --- listed units, $B at December 2026 prices: (market value, JD's share)
UNITS = {"JD Health": (15.14, 2149.25/3190.48), "JD Logistics": (9.49*6628.7/7.8/1000, .6329), "JD Industrials": (13.29*2716.6/7.8/1000, .7161)}
OUTSIDE = sum(v*(1-s) for v, s in UNITS.values()) * FX + 18   # outside owners at market, plus ~18 for JD Property and the rest at book [Inference]
STAKE = sum(v*s for v, s in UNITS.values())                   # $B
UNIT_CASH = 71.5 + 38.2 + 14.8                                # their own cash and deposits, June 30, 2026

BASE = dict(retail=52, rg=.03, logi=7, lg=.05, other=8, new=(30, 24, 20, 17, 15), tax=.23, g2=.03, gt=.02, mult=8,
            cash=.78, inv=.5, ceco=.6, outside=1.0, extra=0, held=0, pay=20)

def path(k):
    out = []
    for t in range(5):
        op = k["retail"]*(1+k["rg"])**t + k["logi"]*(1+k["lg"])**t - k["other"]*1.02**t - k["new"][t] + k["extra"]
        out.append(op)
    return out

def case(name, price=PRICE, show=True, **chg):
    k = {**BASE, **chg}
    ops = path(k); oe = [o*(1-k["tax"]) for o in ops]
    pv = sum(o/1.1**(t+1) for t, o in enumerate(oe)); o = oe[-1]
    for t in range(6, 11):
        o *= 1+k["g2"]; pv += o/1.1**t
    pv += o*(1+k["gt"])/(.10-k["gt"])/1.1**10
    spare = SPARE - k["held"]
    side = INVEST*k["inv"] + CECO*k["ceco"] - OUTSIDE*k["outside"]
    cnt = spare*(k["cash"] if spare > 0 else 1)
    value = (pv + cnt + side)/FX*1000/SH
    c = spare
    for e in oe:
        c += e + max(c, 0)*.025*.8 - k["pay"]
    end = oe[-1]*k["mult"] + c*(k["cash"] if c > 0 else 1) + side*1.0
    f = lambda r: (sum(k["pay"]/(1+r)**t for t in range(1, 6)) + end/(1+r)**5)/FX*1000/SH
    lo, hi = -.6, 1.5
    for _ in range(80):
        m = (lo+hi)/2
        lo, hi = (m, hi) if f(m) > price else (lo, m)
    r = dict(value=value, p20=f(.20), ret=lo, buy=min(value*.6, f(.20)), ops=ops, oe=oe, end=end/FX*1000/SH)
    if show:
        print(f"{name:46} op 2027 {ops[0]:5.1f} 2031 {ops[-1]:5.1f} | value ${value:6.2f} -40% ${value*.6:6.2f} 20%/yr ${r['p20']:6.2f} BUY ${r['buy']:6.2f} | return at ${price} {lo:6.1%}")
    return r

WEAK = dict(retail=45, rg=0, logi=6, lg=.0, new=(38, 35, 32, 30, 28), tax=.25, g2=0, gt=.01, mult=6, cash=.6, inv=.3, ceco=.3, held=ACCRUED/2, pay=14)
GOOD = dict(retail=54, rg=.05, lg=.08, new=(24, 14, 8, 5, 4), tax=.21, g2=.04, gt=.025, mult=11, cash=.9, inv=.8, ceco=1.0, extra=3, pay=26)

def bridge():                   # from the Dec 22 look ($20.66) to the new price
    def old(oe, fx, cash, debt, held, minor, other, sh, mult=8, g=.03):    # the tool's test for 20% a year, spare cash as received on day one
        pv, x = 0, oe/fx
        for t in range(1, 6):
            x *= 1+g; pv += .8*x/1.2**t
        return (pv + x*mult/1.2**5 + (cash - held - debt - minor + other)/fx)*1000/sh
    a = dict(oe=24, cash=204.5, debt=73.7, held=60, minor=64.4, other=48.55, sh=1408)
    v = [("Old look rebuilt", old(fx=7.10, **a))]
    v.append(("Dollar at 6.704 (was 7.10)", old(fx=FX, **a)))
    a.update(sh=SH, minor=OUTSIDE); v.append(("1,371.5M ADS (convertible is already in debt); outside owners at market value", old(fx=FX, **a)))
    a.update(cash=CASH, held=SUPPLIERS+CUSTOMERS+CECO*.4+(1-.78)*SPARE, other=LONG+INVEST*.5); v.append(("Money: supplier and customer cash off, Ceconomy, long deposits in, stakes at half", old(fx=FX, **a)))
    v.append(("Profit year by year, losses shrinking to 15 instead of a flat 24 after tax; cash paid out over time", case("", show=False)["buy"]))
    last = None
    for n, x in v:
        print(f"  {n:96} ${x:6.2f}" + (f"  {x-last:+6.2f}" if last else "")); last = x

if __name__ == "__main__":
    print(f"ADS out {OUT:.1f}M, full {SH:.1f}M; market value ${OUT*PRICE/1000:.1f}B = RMB {OUT*PRICE*FX/1000:.0f}B")
    print(f"cash {CASH:.1f} + long {LONG} = {CASH+LONG:.1f}; debt {DEBT:.1f}; suppliers {SUPPLIERS:.1f}; customers {CUSTOMERS}; Ceconomy {CECO:.1f}; spare {SPARE:.1f} = ${SPARE/FX*1000/SH:.2f}/ADS")
    print(f"listed units: " + ", ".join(f"{n} ${v:.1f}B x {s:.1%} = ${v*s:.1f}B" for n, (v, s) in UNITS.items()) + f"; JD's stakes ${STAKE:.1f}B = ${STAKE*1000/SH:.2f}/ADS; outside owners RMB {OUTSIDE:.1f}B; their cash RMB {UNIT_CASH}B")
    b = case("Base"); print("   base operating profit 2027-31", [round(x, 1) for x in b["ops"]], "after tax", [round(x, 1) for x in b["oe"]], "2031 value/ADS", round(b["end"], 2))
    case("Weak", **WEAK); case("Good", **GOOD)
    print("-- one change at a time")
    case("New businesses keep losing 38 a year", new=(38,)*5); case("New businesses lose 25 a year for good", new=(30, 25, 25, 25, 25)); case("Losses down to 10 by 2031", new=(28, 20, 15, 12, 10)); case("Losses down to 5 by 2031", new=(25, 15, 10, 7, 5)); case("Losses gone at once (2024 again: 4)", new=(4,)*5)
    case("Retail profit 45", retail=45); case("Retail profit 57", retail=57); case("Retail grows 0%", rg=0, g2=.01); case("Retail grows 6%", rg=.06)
    case("Exit 6x", mult=6); case("Exit 10x", mult=10)
    case("Spare cash at 50%", cash=.5); case("Spare cash in full", cash=1.0); case("Supplier and customer money not kept back", held=-(SUPPLIERS+CUSTOMERS)); case("Grants of 5 a year counted", extra=5)
    case("Tax 18%", tax=.18); case("Tax 28%", tax=.28)
    print("-- PFIC test, cash and investments / (market value + what it owes)")
    for p in (34, 27.32, 22, 18, 15):
        owe = 197.6+44.4+51.4+DEBT+36.9+64.4
        print(f"   ${p}: {(CASH+LONG+INVEST)/(p*OUT*FX/1000+owe):.0%}")
    bridge()
    b = case("Base", show=False)
    side = SPARE*.78 + INVEST*.5 + CECO*.6 - OUTSIDE
    ev = SH*PRICE*FX/1000 - side
    print(f"what the price pays for the operations: RMB {ev:.0f}B = {ev/b['oe'][0]:.1f}x 2027, {ev/b['oe'][-1]:.1f}x 2031 after-tax profit; {ev/(7.659*.77):.0f}x the last 12 months; counted money and stakes net of outside owners RMB {side:.1f}B")
    print(f"without the listed units: market value less stakes ${OUT*PRICE/1000-STAKE:.1f}B; cash pool less their cash, all debt, supplier and customer money and Ceconomy: RMB {SPARE-UNIT_CASH:.0f}B")
    print("ROE on start equity:", {y: f"{n/e:.0%}" for y, n, e in ((2016,-3.807,30.541),(2017,-.153,33.893),(2018,-2.492,52.041),(2019,12.184,59.771),(2020,49.405,81.856),(2021,-3.56,187.543),(2022,10.38,208.911),(2023,24.167,213.366),(2024,41.359,231.858),(2025,19.6,239.347))}, "last 12 months", f"{(18.734-2.7)/220:.0%}")
