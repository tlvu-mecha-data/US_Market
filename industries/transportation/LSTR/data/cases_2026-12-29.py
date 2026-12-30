"""Landstar (LSTR): what a normal year earns, and three cases for a share, 2026-12-29. USD millions.

Facts are in research.md. A "normal year" is an average over a whole freight cycle, in 2027 money; everything after 2026 is ours.
Run: python3 cases_2026-12-29.py
"""
RATE, TAX, G_END = 0.10, 0.25, 0.025
PRICE = 150.84
SHARES = 33.234 + 0.22            # 33.709 on Oct 19 less 0.475 bought by Dec 8, plus share awards not yet vested
UPKEEP = 62.0                     # equipment bought a year, cash and leased, 2014-26 average ~60, in today's prices
WEAR = 50.0                       # depreciation charged in the normal year
CAPITAL = 0.106                   # money tied up per $1 of revenue: (equity 830 + leases 83 - cash 351) / revenue 5,301
# free cash at year end [Inference]: cash 297 - Q4 buybacks 73 - dividend 15 + Q4 profit 50 - trailers still to buy 79
#   - cheques not yet cashed 69 - 40 to run the business; short-term investments 54 are pledged for claims, so not free
CASH = 297.3 - 73 - 15 + 50 - 79 - 68.7 - 40
DEBT = 82.7

# normal year: revenue, share kept after truckers and agents, truck-owner revenue, claims as % of that, other costs, office costs, insurer's income
CASES = {
    "weak": dict(w=.30, rev=5200, vc=.139, bco=1950, claims=.103, other=72, sga=242, inc=11, g=.025),
    "base": dict(w=.45, rev=5650, vc=.142, bco=2150, claims=.083, other=72, sga=250, inc=12, g=.040),
    "good": dict(w=.25, rev=6200, vc=.143, bco=2400, claims=.070, other=75, sga=265, inc=13, g=.050),
}
# where we are in the cycle: 2027-28 above normal, then a fall, then normal
PHASE = (1.28, 1.22, 1.0, .85, .92, 1.0, 1.0, 1.0, 1.0, 1.0)


def normal(c, **k):
    c = {**c, **k}
    return c["rev"] * c["vc"] - c["bco"] * c["claims"] - c["other"] - c["sga"] - WEAR + c["inc"]


def value(c, rate=RATE, capital=CAPITAL, phase=PHASE, **k):
    c = {**c, **k}
    op, pv, rows = normal(c), 0.0, []
    for i, f in enumerate(phase):
        grow = (1 + c["g"]) ** i
        profit = op * grow * f * (1 - TAX)
        cash = profit - (UPKEEP - WEAR) * grow - c["rev"] * grow * c["g"] * capital
        pv += cash / (1 + rate) ** (i + 1)
        rows.append((2027 + i, op * grow * f, profit, cash))
    grow *= 1 + G_END
    last = op * grow * (1 - TAX) - (UPKEEP - WEAR) * grow - c["rev"] * grow * G_END * capital
    pv += last / (rate - G_END) / (1 + rate) ** len(phase)
    return (pv + CASH - DEBT) / SHARES, rows


def weighted(**k):
    return sum(c["w"] * value(c, **k)[0] for c in CASES.values())


def solve(f, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


def main():
    print(f"Shares {SHARES:.2f}; free cash {CASH:.0f}, leases {DEBT:.0f}")
    for n, c in CASES.items():
        v, rows = value(c)
        op = normal(c)
        print(f"\n{n} ({c['w']:.0%}): normal operating profit {op:.0f} ({op / c['rev']:.1%}), after tax {op * (1 - TAX):.0f}, a share {op * (1 - TAX) / SHARES:.2f}; "
              f"claims {c['bco'] * c['claims']:.0f}; value ${v:.2f}")
        print("  at 8/9/11/12%: " + ", ".join(f"${value(c, r)[0]:.2f}" for r in (.08, .09, .11, .12))
              + f"; buyer's return at ${PRICE}: {solve(lambda r: value(c, r)[0] - PRICE, .03, .5):.1%}")
        print("  " + "; ".join(f"{y}: op {o:.0f}, a share {p / SHARES:.2f}, to owners {k:.0f}" for y, o, p, k in rows[:5]))
    f = weighted()
    print(f"\nWeighted ${f:.2f}; 30% off ${f * .7:.2f}; 35% ${f * .65:.2f}; 40% ${f * .6:.2f}")
    print("Weighted at 8/9/11/12%: " + ", ".join(f"${weighted(rate=r):.2f}" for r in (.08, .09, .11, .12)))
    print(f"Weighted return at today's price: {solve(lambda r: weighted(rate=r) - PRICE, .03, .5):.1%}")
    b = CASES["base"]
    v = value(b)[0]
    print(f"One point of claims (% of truck-owner revenue): ${v - value(b, claims=.093)[0]:.2f} a share, {21.5 * .75 / SHARES:.2f} of profit a share")
    print(f"Claims at 2019's 4.4%: ${value(b, claims=.044)[0]:.2f}; growth free: ${value(b, capital=0)[0]:.2f}; new money at 16%: ${value(b, capital=normal(b) * .75 / .16 / b['rev'])[0]:.2f}")
    print(f"No growth at all: ${value(b, g=0)[0]:.2f}; no upturn or fall: ${value(b, phase=(1,) * 10)[0]:.2f}; today's boom rate (303) as normal: ${value(b, sga=250 - (303 - normal(b)))[0]:.2f}")
    need = solve(lambda x: PRICE - value(b, sga=b['sga'] - x)[0], 0, 600)
    print(f"Normal operating profit that makes today's price fair at 10%: {normal(b) + need:.0f} ({(normal(b) + need) * .75 / SHARES:.2f} a share)")
    for m in (18, 20, 22, 25):
        print(f"{m} x base normal profit: ${m * normal(b) * .75 / SHARES:.0f}")


if __name__ == "__main__":
    main()
