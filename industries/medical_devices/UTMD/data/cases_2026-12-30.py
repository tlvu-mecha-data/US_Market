"""Utah Medical (UTMD): three cases for the value of a share, 2026-12-30. USD millions. Year 1 is 2027.

Start = the third quarter of 2026 times four, cleaned: operating profit before lawyers, purchase costs and the write-off of
bought intangibles, without Orion, about 12.5 on sales of 32.0. Stock pay (0.4 a year) is already a cost.
Facts are in research.md; everything after Sep 30, 2026 is ours.
Run: python3 cases_2026-12-30.py
"""
RATE, TAX = 0.10, 0.21
SHARES = 2.8495 + 0.01                 # Nov 12, 2026 count + options (106,285 at about $70, treasury method)
CLIP_0, REST_0 = 6.6, 25.4             # Filshie: Q3 2026 1.66 x 4; everything else without Orion: 32.0 less the clip
KEEP = 0.70                            # profit kept or lost per $ of sales gained or lost: 82 cents lost per $ in 2022-26, about 65 without cost inflation
FIXED_0 = (CLIP_0 + REST_0) * KEEP - 12.5
INFLATION = 0.025
# In 2022-26 the fixed costs were hardly cut in real terms; over ten years some would be ("trim" below) [Guess]
NEW_CHIEF = 0.8                        # a hired chief executive costs more than the $0.34M paid in 2025, from 2028 [Guess]
ORION_SALES, ORION_MARGIN = 6.2, 0.15  # sales as the company says; margin [Guess] from the price paid (0.8 x sales)

# cash: 85.2 on Sep 30 - 24.7 tender - 0.65 owed to Orion's sellers - 1.0 October dividend - 0.9 January dividend + 3.3 fourth quarter
CASH = 85.2 - 24.7 - 0.65 - 1.0 - 0.9 + 3.3
SPARE = CASH - 5.0                     # [Guess] money the business should keep; it insures itself against lawsuits
CASH_YIELD = 0.03                      # after tax

CASES = {
    # weak: the clip goes the way Q3 2026 points, fewer births and less room to raise prices, a lost trial and settlements
    "weak": dict(w=0.30, g=-0.03, clip=-0.25, volume=-0.025, price=0.015, new=0.0, trim=0.02, legal=(3, 3, 3, 1, 1), award=(0, 8, 7)),
    # base: the clip shrinks 12% a year (8% a year 2019-24), the rest just keeps its place: price +2%, units -1%
    "base": dict(w=0.50, g=0.0, clip=-0.12, volume=-0.01, price=0.02, new=0.2, trim=0.005, legal=(2, 2, 1, .5, .5), award=(0, 2, 2)),
    # good: the clip slows to -7%, own drug-plant sensors reach about $4M of sales in five years, units hold, suits end well
    "good": dict(w=0.20, g=0.02, clip=-0.07, volume=0.005, price=0.025, new=0.8, trim=0.0, legal=(1.5, .5), award=()),
}


def spare_cash(rate=RATE):
    """Paid out over five years in equal parts, earning a little until then."""
    left, pv = SPARE, 0.0
    for y in range(1, 6):
        pv += (SPARE / 5 + left * CASH_YIELD) / (1 + rate) ** y
        left -= SPARE / 5
    return pv


def value(c, rate=RATE, profit_up=0.0, clip=None):
    clip_s, vol, price, infl, new, orion, pv, rows = CLIP_0, 1.0, 1.0, 1.0, 0.0, ORION_SALES, 0.0, []
    for y in range(1, 11):
        clip_s *= 1 + (c["clip"] if clip is None else clip)
        vol *= 1 + c["volume"]
        price *= 1 + c["price"]
        infl *= 1 + INFLATION
        new += c["new"] if y <= 5 else 0.0
        orion *= 1.02
        rest = REST_0 * vol * price
        variable = (1 - KEEP) * infl * (clip_s + REST_0 * vol + new)   # the clip price is taken as flat: price and units together
        op = clip_s + rest + new * price - variable - FIXED_0 * infl * (1 - c["trim"]) ** y + orion * ORION_MARGIN + profit_up - (NEW_CHIEF if y > 1 else 0)
        legal = (c["legal"][y - 1] if y <= len(c["legal"]) else 0) + (c["award"][y - 1] if y <= len(c["award"]) else 0)
        cash = (op - legal) * (1 - TAX)
        pv += cash / (1 + rate) ** y
        rows.append((y, clip_s + rest + new * price + orion, clip_s, op, op * (1 - TAX), cash))
    g = c["g"]
    pv += rows[-1][4] * (1 + g) / (rate - g) / (1 + rate) ** 10
    return (pv + spare_cash(rate)) / SHARES, pv, rows


def weighted(**k):
    return sum(c["w"] * value(c, **k)[0] for c in CASES.values())


def buyer_return(c, price):
    lo, hi = c["g"] + .005, .6
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(c, mid)[0] > price else (lo, mid)
    return lo


def main():
    print(f"Fixed costs {FIXED_0:.1f}; cash {CASH:.1f}, spare {SPARE:.1f} = ${SPARE / SHARES:.2f} a share, counted ${spare_cash() / SHARES:.2f}")
    for n, c in CASES.items():
        v, pv, rows = value(c)
        print(f"\n{n} ({c['w']:.0%}): ${v:.2f}; business {pv:.0f}; at 8/9/11/12% " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.08, .09, .11, .12))
              + f"; return at $71.40 {buyer_return(c, 71.40):.1%}")
        for y, s, f, op, at, cash in rows:
            print(f"  {2026 + y}: sales {s:5.1f}  clip {f:4.1f}  operating profit {op:5.1f}  after tax {at:4.1f}  cash {cash:5.1f}")
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f * .7:.2f}; 35% ${f * .65:.2f}; 40% ${f * .6:.2f}")
    print("Weighted at 8/9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.08, .09, .11, .12)))
    print(f"Each $1M of yearly profit before tax: ${weighted(profit_up=1) - f:.2f}")
    b = CASES["base"]
    print(f"Base if the clip vanishes in year 1: ${value(b, clip=-1.0)[0]:.2f}; if it stops falling: ${value(b, clip=0.0)[0]:.2f}")
    print(f"A lost $25M award in 2028, not in any case: ${25 * (1 - TAX) / 1.1 ** 2 / SHARES:.2f} a share")
    print(f"Fixed costs not trimmed at all ${sum(c['w'] * value(dict(c, trim=0))[0] for c in CASES.values()):.2f}")
    for growth in (x / 1000 for x in range(-50, 200)):   # what today's price needs: ten years of growth, then 2%
        a, pv = 10.0, 0.0
        for y in range(1, 11):
            a *= 1 + growth
            pv += a / 1.1 ** y
        if (pv + a * 1.02 / .08 / 1.1 ** 10 + spare_cash()) / SHARES >= 71.40:
            print(f"$71.40 needs after-tax operating profit of about 10.0 to grow {growth:.1%} a year for ten years, then 2%")
            break
    print(f"All cash at full value: +${(SPARE - spare_cash()) / SHARES:.2f}")


if __name__ == "__main__":
    main()
