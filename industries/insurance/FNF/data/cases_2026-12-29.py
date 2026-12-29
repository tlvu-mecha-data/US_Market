#!/usr/bin/env python3
"""FNF fair value, 2026-12-29. USD millions; per share USD. The title business and the F&G stake are valued apart.
Reasons for each input: research.md section 10. Run: python3 cases_2026-12-29.py"""
SH = 268.5            # about the Oct 31, 2026 count (268.2m) plus unvested stock
FG_SH = 94.3 + 5.4    # F&G shares owned (~72% of 130.94m) + shares from the preferred that converts Jan 15, 2027 (4.73-5.56m)
TAX = 0.235
PRICE, FG_PRICE = 43.40, 19.50

def pv(oe, g1, g2, gt, r):
    """oe = this year's owner cash; growth years 1-5, 6-10, after."""
    v, x = 0.0, oe
    for t in range(1, 11):
        x *= 1 + (g1 if t <= 5 else g2)
        v += x / (1 + r) ** t
    return v + x * (1 + gt) / (r - gt) / (1 + r) ** 10

# name, weight, title revenue before investment income, margin on it, investment income, yearly investment losses,
# corporate cost incl. parent interest (F&G dividends left out), equipment above depreciation, small purchases, capital kept to grow,
# growth 1-5, 6-10, after, F&G value a share, tax charge taken off the F&G stake
CASES = [
 ("weak", .30, 8500, .100, 240, 50, 140, 40,  50, 20, .015, .015, .020, 10.0,   0),
 ("base", .45, 9000, .127, 290, 40, 130, 40,  75, 35, .030, .030, .025, 24.0, 310),
 ("good", .25, 9600, .145, 320, 25, 125, 40, 100, 45, .045, .035, .025, 36.0, 620),
]
def run(r=.10, show=True, fg_mult=1.0):
    tot = 0
    for n, w, rev, m, inv, loss, corp, cap, tuck, keep, g1, g2, gt, fgv, dtl in CASES:
        adj = rev * m + inv
        oe = (adj - loss - corp - cap) * (1 - TAX) - tuck - keep
        title = pv(oe, g1, g2, gt, r)
        fg = (FG_SH * fgv - dtl) * fg_mult
        ps = (title + fg) / SH
        tot += w * ps
        if show:
            print(f"{n:5} title pre-tax {adj:5.0f} ({adj/(rev+inv):.1%}) | owner cash {oe:4.0f} = ${oe/SH:.2f} | "
                  f"title ${title/SH:5.2f} ({title/oe:.1f}x) + F&G ${fg/SH:5.2f} = ${ps:5.2f}")
    return tot

if __name__ == "__main__":
    f = run()
    print(f"weighted fair value ${f:.2f}; buy at a 30% margin ${f*.7:.2f}")
    print("rate 9% / 11%: " + " / ".join(f"${run(r, False):.2f}" for r in (.09, .11)))
    print(f"title alone, F&G at nothing: ${run(.10, False, 0):.2f}")
    print(f"F&G stake at ${FG_PRICE:.2f}: ${FG_SH*FG_PRICE/SH:.2f} a share; title implied at ${PRICE:.2f}: ${PRICE-FG_SH*FG_PRICE/SH:.2f}")
    print("\nWhat rule changes would take from yearly title profit before tax")
    d, a, keep = 2574, 3250, .225          # 2025 direct and agency premiums; FNF keeps ~22.5% of what agents write
    fees = 2381
    tx = (d*.195 + a*.093*keep) * .062
    half = .06*(d+fees)*.5*.40 + 25        # refinancing = 6% of direct revenue; 40% of lost revenue hits profit [Guess]; +25 for agents [Guess]
    cut = (d + a*keep) * .10
    per = 1000*(1-TAX)/SH/1000
    for n, x in (("Texas 6.2% cut, in force since March 2026", tx), ("half of refinancing policies waived", half),
                 ("all refinancing policies waived", 2*half), ("every state cuts prices 10%, no cost response", cut)):
        print(f"  {n}: ${x:.0f}M, ${x*per:.2f} a share")
    print("\nFree cash of title and parent = FNF less F&G operating cash, less equipment, less stock pay")
    rows = {2022:(4355-3171,138-32,49), 2023:(6478-5834,132-27,59), 2024:(6815-5999,146-24,82), 2025:(5828-4681,147-15,88)}
    v = {y: o-c-s for y,(o,c,s) in rows.items()}
    print(" ", v, "average", round(sum(v.values())/4))
    ttm = (1421+1871+875+1506)-(982+1487+743+1168) - ((32+36+27+34)-(3+2+2+3)) - 90
    print("  12 months to Sep 2026:", ttm, f"= ${ttm/SH:.2f} a share")
