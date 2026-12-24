"""GHC, full study 2026-12-24. Values each business by itself. USD millions; all judgements are ours [Inference]; facts in ../research.md.
Yearly figures are BEFORE tax, AFTER depreciation and AFTER the pension service cost, before deal amortisation.
Because service cost is charged here, the pension surplus is valued only for the costs it really pays (line "pension")."""
SH, PRICE, TAX = 4.243, 1124.21, .26

def stream(e, g, gt, r=.10, n=10):
    """After-tax value of a yearly amount e growing g for n years, then gt."""
    pv = 0
    for t in range(1, n + 1):
        e *= 1 + g
        pv += e / (1 + r) ** t
    return (1 - TAX) * (pv + e * (1 + gt) / (r - gt) / (1 + r) ** n)

def fade(loss, years, r=.10):
    """A yearly loss that shrinks in a straight line to zero."""
    return (1 - TAX) * sum(loss * (1 - t / years) / (1 + r) ** t for t in range(1, years))

def purdue(profit, note=680., rate=.065, r=.10, stranded=30.):
    """Contract profit 2027-29, then the fee paid as a 10-year note from 2030 with interest, taxed as received, less one year of left-over cost."""
    v = sum(profit / (1 + r) ** t for t in (1, 2, 3))
    bal = note
    for k in range(1, 11):
        v += (note / 10 + bal * rate) / (1 + r) ** (3 + k)
        bal -= note / 10
    return (1 - TAX) * (v - stranded / (1 + r) ** 4)

def case(tv, tvg, kap, kg, hl, hg, mf, au, oth, yrs, corp, pen, he, stocks, extra):
    ops = {"TV stations": stream(tv, tvg, tvg), "Kaplan without the Purdue contract": stream(kap, kg, .02),
           "Purdue contract to 2029 and the $680M note": purdue(he) if he else 0,
           "Healthcare": stream(hl, hg, .03), "Manufacturing": stream(mf, .02, .02), "Car dealers": stream(au, .02, .02),
           "Other businesses": fade(oth, yrs), "Head office": stream(corp, .025, .025),
           "Costs the pension pays": stream(pen, .025, .025), "Capex above depreciation, 5 years": -20 * 3.79}
    fin = {"Stocks after tax": stocks, "Cash and Dublin sale, less spare needs": 130, "Affiliates and small stakes": 200,
           "Borrowings": -853, "Extra pension plan owed, after tax": -67, "Minority owners": -90, "Other": extra}
    return ops, fin

CASES = {
 "Weak": case(135, -.06, 80, 0, 80, .03, 36, 24, -75, 12, -74, 50, 60, 750, 0),
 "Base": case(152, -.03, 100, .02, 88, .05, 42, 29, -75, 7, -74, 60, 65, 858, 0),
 "Good": case(160, 0, 120, .04, 95, .08, 50, 35, -65, 4, -70, 75, 68, 858, 300)}

if __name__ == "__main__":
    for n, (ops, fin) in CASES.items():
        o, f = sum(ops.values()), sum(fin.values())
        print(f"\n== {n}: businesses {o:,.0f} + other {f:,.0f} = {o+f:,.0f} = ${(o+f)/SH:,.0f} a share; 70% = ${(o+f)/SH*.7:,.0f}")
        for k, v in {**ops, **fin}.items(): print(f"  {k:45s}{v:8,.0f}  ${v/SH:7,.0f}")
