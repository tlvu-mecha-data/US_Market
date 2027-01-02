"""NVE (NVEC): three cases, largest customer and the rest of the business counted apart. $ million.
Year 1 = fiscal year to March 2028. Interest is left out; cash and bonds are added at the end.
Run: python3 cases_2027-01-02.py"""
SH = 4.851                          # diluted shares, Sep 2026 quarter (10-Q)
CASH = 3.97 + 19.68 + 20.74 - 2.0   # cash and bonds Sep 30 2026, less 2.0 kept to run the business [guess]
WC = 0.35                           # receivables + stock per $ of new sales (FY2026: 10.5 / 26.3 = 0.40)
PRICE = 79.29
# a = largest customer's sales, b = everything else; growth lists for 10 years; m = operating margin; t = tax
CASES = {
 "weak": dict(a=9.5, b=18.0, ga=[0,-.35,-.35,-.20]+[0]*6, gb=[.01]*10, m=.60, m2=.52, t=.17, tg=.01),
 "base": dict(a=10.5, b=20.5, ga=[.03]*10, gb=[.03]*10, m=.60, m2=.60, t=.16, tg=.025),
 "good": dict(a=12.0, b=23.0, ga=[.05]*5+[.04]*5, gb=[.10]*5+[.06]*5, m=.62, m2=.64, t=.16, tg=.03)}
CHANCE = {"weak": .30, "base": .50, "good": .20}   # [guess]

def value(k, show=False, r=.10, **over):
    p = dict(CASES[k], **over); a, b = p["a"], p["b"]; pv = 0; prev = a + b
    for i in range(10):
        if i: a *= 1 + p["ga"][i]; b *= 1 + p["gb"][i]
        rev = a + b
        m = p["m"] + (p["m2"] - p["m"]) * min(i, 4) / 4
        keep = rev * m * (1 - p["t"])                 # replacement spending taken as equal to depreciation
        owner = keep - WC * (rev - prev); prev = rev
        pv += owner / (1 + r) ** (i + .75)            # from Jan 2027, middle of each fiscal year
        if show and i in (0, 4, 9): print(f"  FY{2028+i}: largest {a:4.1f} rest {b:4.1f} sales {rev:4.1f} margin {m:.0%} owner {owner:4.1f}")
    end = (keep * (1 + p["tg"]) - WC * rev * p["tg"]) / (r - p["tg"])
    pvend = end / (1 + r) ** 10.25                    # end of FY2037
    if show: print(f"  business ${pv+pvend:.0f}m, end value {end/keep:.1f}x, {pvend/(pv+pvend):.0%} of it")
    return (pv + pvend + CASH) / SH

def mix(**o): return sum(CHANCE[k] * value(k, **o) for k in CASES)

def yearly_return(k, price):
    """discount rate at which the case is worth the price (held for good)"""
    lo, hi = CASES[k]["tg"] + .005, .40
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(k, r=mid) > price else (lo, mid)
    return lo

if __name__ == "__main__":
    for k in CASES: print(k); print(f"  ${value(k, True):.2f} a share; at ${PRICE} earns {yearly_return(k, PRICE):.1%} a year; at $45 {yearly_return(k, 45):.1%}")
    fv = mix(); print(f"cash and bonds ${CASH/SH:.2f} a share; weighted ${fv:.2f}; less 35% ${fv*.65:.2f}; less 30% ${fv*.7:.2f}")
    b = value("base")
    for n, o in {"discount 9%": dict(r=.09), "discount 11%": dict(r=.11)}.items(): print(f"{n}: base ${value('base', **o):.1f} weighted ${mix(**o):.1f}")
    for n, o in {"no growth ever": dict(ga=[0]*10, gb=[0]*10, tg=0), "growth 5% a year": dict(ga=[.05]*10, gb=[.05]*10), "largest customer gone in two years": dict(ga=[0,-.5,-1]+[0]*7),
                 "margin 55%": dict(m=.55, m2=.55), "tax 21%": dict(t=.21), "sales start at 34": dict(a=11.5, b=22.5), "sales start at 26": dict(a=9.5, b=16.5),
                 "sales start at 40": dict(a=13.5, b=26.5)}.items():
        print(f"base, {n}: ${value('base', **o):.1f} (vs {b:.1f})")
    for s in (26.3, 30, 33.7, 36):
        ni = (s * .605 + 1.85) * .85
        print(f"sales {s}: net income {ni:.1f}, per share {ni/SH:.2f}, dividend gap {ni - 4*4.844:.1f}")
