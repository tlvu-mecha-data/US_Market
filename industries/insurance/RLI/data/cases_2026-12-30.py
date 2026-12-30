#!/usr/bin/env python3
"""RLI fair value, 2026-12-30. USD millions; per share USD, after the January 2025 two-for-one split and the $3.18 paid Dec 7, 2026.
Value = the cash the insurer can pay out while keeping enough equity behind its premiums, at a 10% discount rate.
Bonds, stocks and cash are NOT added on top: that money backs the claims, and its income is already in the profit.
Reasons for each input: research.md section 8. Run: python3 cases_2026-12-30.py"""
SH, PRICE = 92.3, 61.85           # diluted shares, m; Webull close Dec 29, 2026
EQ_SEP, PAID_DEC, Q4 = 1696.2, 3.18*91.73, 80   # equity Sep 30 [Fact]; paid Dec 7 [Fact]; fourth-quarter profit [Guess]
BOOK = EQ_SEP - PAID_DEC + Q4     # about Dec 31, 2026
TAX, INTEREST, CORP = .195, 16.5, 16.0
NPE = dict(cas=1020, prop=500, sur=146)          # net premiums earned, 12 months to Sep 2026, rounded
STOCKS = 948                      # stock funds and shares held, Sep 2026

# ---- history of the combined ratio by line, 2016-25 [Fact] ----------------
H = dict(cas=[92.0,99.2,97.9,96.3,92.2,84.9,89.6,92.2,97.9,98.3], prop=[91.6,108.6,99.4,88.9,101.7,95.1,76.4,78.5,68.5,57.2], sur=[77.8,71.2,75.0,75.3,74.8,80.0,74.4,79.6,82.2,80.3])

# name, weight, combined by line 2027-31 then settled, premium growth by line 2027-31 then all lines after,
# investment income 2027 and 2031, yearly rise in the stocks held, premiums per $ of equity
CASES = [
 ("weak", .25, dict(cas=[101,102,101,100,99,98.5], prop=[78,88,92,90,88,88], sur=[88,88,87,86,85,85]),
               dict(cas=[.03,.02,.02,.03,.03], prop=[-.18,-.12,-.05,.0,.03], sur=[.0,.01,.02,.02,.02]), .025, 168, 185, .035, 1.05),
 ("base", .50, dict(cas=[99,98.5,97.5,96.5,96,95.5], prop=[69,76,81,82,82,82], sur=[85,84,83,81,80,80]),
               dict(cas=[.05,.06,.06,.06,.05], prop=[-.12,-.06,.0,.03,.05], sur=[.02,.03,.04,.04,.04]), .035, 172, 210, .045, 1.10),
 ("good", .25, dict(cas=[98,96.5,95,94,93.5,93.5], prop=[63,68,72,74,75,75], sur=[82,80,79,78,78,78]),
               dict(cas=[.08,.09,.09,.08,.08], prop=[-.08,-.02,.04,.06,.06], sur=[.03,.05,.05,.05,.05]), .045, 176, 245, .055, 1.20),
]
def value(c, r=.10, shift=0.0, stocks=True):
    n, w, cr, gr, g, i0, i1, app, lev = c
    p, eq, v, rows, st, corp = dict(NPE), BOOK, 0.0, [], STOCKS, CORP
    for t in range(1, 12):                       # year 11 is used only for the end value
        k = min(t-1, 5)
        for s in p: p[s] *= 1 + (gr[s][k] if k < 5 else g)
        tot = sum(p.values())
        inv = i0 + (i1-i0)*(t-1)/4 if t <= 5 else inv*(1+g)
        uw = sum(p[s]*(1-(cr[s][k]+shift)/100) for s in p)
        gain = st*app if stocks else 0
        ni = (uw + inv + gain - INTEREST - corp)*(1-TAX)
        need = tot/lev
        if t == 11: break
        pay = eq + ni - need
        rows.append(dict(y=2026+t, npe=tot, cr=100*(1-uw/tot), uw=uw, ni=ni, op=ni-gain*(1-TAX), roe=ni/eq, pay=pay, prop=p["prop"]*(1-cr["prop"][k]/100)))
        eq = need; v += pay/(1+r)**t; st *= 1+g; corp *= 1.03
    tv = (ni - g*eq)/(r-g)
    return (v + tv/(1+r)**10)/SH, rows
def weighted(**k): return sum(c[1]*value(c, **k)[0] for c in CASES)

if __name__ == "__main__":
    print(f"equity about ${BOOK:.0f}M, ${BOOK/SH:.2f} a share; price is {PRICE*SH/BOOK:.2f}x that")
    for s in H: print(f"  {s}: average combined 2016-25 {sum(H[s])/10:.1f}, 2023-25 {sum(H[s][-3:])/3:.1f}")
    for c in CASES:
        v, rows = value(c)
        print(f"\n{c[0]} (weight {c[1]:.0%}): ${v:.2f} a share, {v*SH/BOOK:.2f}x equity")
        for q in rows[:6]+rows[-1:]: print(f"  {q['y']} premiums {q['npe']:5.0f} combined {q['cr']:5.1f} insurance profit {q['uw']:5.0f} (property {q['prop']:4.0f}) | EPS without stock gains {q['op']/SH:5.2f}, with a normal gain {q['ni']/SH:5.2f}, {q['roe']:5.1%} on start equity | can pay {q['pay']/SH:5.2f}")
    f = weighted()
    print(f"\nweighted ${f:.2f}; less 25% ${f*.75:.2f}; less 30% ${f*.70:.2f}; price ${PRICE}")
    print("discount 9%% / 11%%: %.2f / %.2f" % (weighted(r=.09), weighted(r=.11)))
    print("every combined ratio 1 point worse / better: %.2f / %.2f" % (weighted(shift=1), weighted(shift=-1)))
    print("no rise in the stocks at all: %.2f" % weighted(stocks=False))
    lo, hi = .04, .12
    for _ in range(50):
        m = (lo+hi)/2
        if weighted(r=m) > PRICE: lo = m
        else: hi = m
    print(f"yearly return at ${PRICE} if the weighted cases happen: {m:.1%}")
    a, b = 0.0, 25.0
    for _ in range(50):
        m = (a+b)/2
        if weighted(shift=-m) < PRICE: a = m
        else: b = m
    base = value(CASES[1])[1][5]["cr"]
    print(f"for ${PRICE} to be worth 10% a year, every combined ratio must be {m:.1f} points better: about {base-m:.0f} settled in the base case instead of {base:.1f}")
    roe, g = value(CASES[1])[1][5]["roe"], .035
    print(f"cross-check, base: ({roe:.1%} - {g:.1%}) / (10% - {g:.1%}) = {(roe-g)/(.10-g):.2f}x equity = ${(roe-g)/(.10-g)*BOOK/SH:.2f}")
    print("\nA normal year today: casualty at 97, property at 82, surety at 81, no stock gains")
    uw = NPE['cas']*.03 + NPE['prop']*.18 + NPE['sur']*.19; ni = (uw+172-INTEREST-CORP)*(1-TAX)
    print(f"  insurance {uw:.0f}, after tax {ni:.0f}, ${ni/SH:.2f} a share, {ni/BOOK:.1%} on equity; plus a 4.5% rise in stocks ${STOCKS*.045*(1-TAX)/SH:.2f}")
    uw = sum(NPE[s]*(1-sum(H[s])/1000) for s in NPE); ni=(uw+172-INTEREST-CORP)*(1-TAX)
    print(f"  at each line's own 2016-25 average: insurance {uw:.0f}, ${ni/SH:.2f} a share")
