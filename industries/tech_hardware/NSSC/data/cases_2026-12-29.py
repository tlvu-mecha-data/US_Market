"""Napco (NSSC): three cases for the value of a share, 2026-12-29. USD millions. Company years end in June.

Year 1 is the twelve months after Sep 30, 2026. Start = last four quarters without the lawsuit charge and the tariff refunds.
Monthly fees, equipment and running costs are projected apart, because fees earn ~90 cents on the dollar and equipment ~27.
Facts are in research.md; everything after Sep 30, 2026 is ours. Run: python3 cases_2026-12-29.py
"""
RATE, TAX = 0.10, 0.15          # tax: 13.6% FY2026, 15.2% last quarter; Dominican plant profit is lightly taxed
FEES_0, EQUIP_0, COSTS_0 = 100.2, 102.9, 60.2   # last four quarters; costs = research 14.6 + selling and office 45.6
SHARES = 35.768 + 0.13          # Oct 30, 2026 count + options (420,000 at ~$29, treasury method) and a little for awards

# cash and bonds 134.6, less dividends declared (paid Oct 2 and due Jan 4) 12.2, less 15 the business needs [Guess];
# counted at 90% because it sits idle at ~3% until used [Guess]; less 7 for the two open lawsuits [Guess]
CASH = 0.90 * (134.6 - 12.2 - 15.0) - 7.0
WC_FEES, WC_EQUIP = 0.10, 0.45  # bills owed and stock per extra $ of sales [Inference from June 2026 balance sheet]

CASES = {
    # weak: Alarm.com, Telguard and Honeywell win half the remaining conversions and fees per radio fall ~10%; after the copper
    # switch ends (~2030) more radios leave than arrive; equipment never earns more than today
    "weak": dict(w=0.25, g=0.01,
                 fees=(.09, .05, .03, .02, .01, .00, .00, .00, .00, .00), fee_margin=(.90, .89, .88, .88, .87, .87, .87, .87, .87, .87),
                 equip=(.00, .01, .02, .02, .02, .02, .02, .02, .02, .02), equip_margin=(.26, .255, .25, .25, .25, .25, .25, .25, .25, .25),
                 costs=(.07, .05, .04, .03, .02, .02, .02, .02, .02, .02)),
    # base: keeps adding ~$11m of yearly fees a year (~100,000 radios) until ~2031, then slows to price and new buildings
    "base": dict(w=0.50, g=0.025,
                 fees=(.11, .10, .09, .08, .07, .05, .04, .035, .03, .03), fee_margin=(.90,) * 10,
                 equip=(.02, .03, .03, .03, .03, .03, .03, .03, .03, .03), equip_margin=(.265, .27, .275, .28, .28, .28, .28, .28, .28, .28),
                 costs=(.08, .07, .06, .05, .05, .04, .04, .035, .03, .03)),
    # good: faster conversions, a small rise in the monthly fee, cloud locks add fees, equipment margin back to the low 30s
    "good": dict(w=0.25, g=0.03,
                 fees=(.13, .14, .13, .12, .10, .08, .06, .05, .04, .04), fee_margin=(.90,) * 10,
                 equip=(.04, .05, .05, .05, .04, .04, .03, .03, .03, .03), equip_margin=(.27, .285, .30, .31, .32, .32, .32, .32, .32, .32),
                 costs=(.09, .08, .07, .06, .06, .05, .05, .04, .04, .035)),
}


def value(c, rate=RATE, fee_up=0.0, eq_up=0.0, tax=TAX):
    f, e, k, pv, rows = FEES_0, EQUIP_0, COSTS_0, 0.0, []
    for i in range(10):
        f1, e1, k1 = f * (1 + c["fees"][i] + fee_up), e * (1 + c["equip"][i]), k * (1 + c["costs"][i])
        op = f1 * c["fee_margin"][i] + e1 * (c["equip_margin"][i] + eq_up) - k1
        profit = op * (1 - tax)
        cash = profit - WC_FEES * (f1 - f) - WC_EQUIP * (e1 - e)
        pv += cash / (1 + rate) ** (i + 1)
        f, e, k = f1, e1, k1
        rows.append((i + 1, f, e, op, op / (f + e), cash))
    g = c["g"]
    last = rows[-1][3] * (1 - tax) * (1 + g) - g * (WC_FEES * f + WC_EQUIP * e)
    pv += last / (rate - g) / (1 + rate) ** 10
    return (pv + CASH) / SHARES, rows


def fair(**kw):
    return sum(c["w"] * value(c, **kw)[0] for c in CASES.values())


def ret(c, price):
    lo, hi = c["g"] + .005, .5
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if value(c, rate=m)[0] > price else (lo, m)
    return lo


if __name__ == "__main__":
    start = FEES_0 * .902 + EQUIP_0 * .268 - COSTS_0
    print(f"start profit {start:.1f}, after tax {start*(1-TAX):.1f}, a share {start*(1-TAX)/SHARES:.2f}, cash a share {CASH/SHARES:.2f}")
    for n, c in CASES.items():
        v, rows = value(c)
        print(f"{n}: {v:.2f}, return at 31.18 {ret(c, 31.18):.1%}")
        for r in rows:
            print("   year %d fees %.0f equip %.0f op %.1f margin %.1f%% cash %.1f" % (r[0], r[1], r[2], r[3], r[4] * 100, r[5]))
    fv = fair()
    print(f"FAIR {fv:.2f}, buy at 30% below {fv*.7:.2f}")
    for r in (.08, .09, .11, .12):
        print(f"rate {r:.0%}: fair {fair(rate=r):.2f}, base {value(CASES['base'], rate=r)[0]:.2f}")
    print(f"fees growth -1pt: {fair(fee_up=-.01):.2f}; equipment margin -1pt: {fair(eq_up=-.01):.2f}; tax 21%: {fair(tax=.21):.2f}")
    b = CASES["base"]
    v5 = value(b)[1]
    prof5 = v5[4][3] * (1 - TAX)
    pvc = sum(r[5] / 1.1 ** r[0] for r in v5[:5])
    for m in (18, 20, 22):
        print(f"base five years then {m}x profit: {(pvc + m*prof5/1.1**5 + CASH)/SHARES:.2f}")
