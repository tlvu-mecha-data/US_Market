"""Bath & Body Works fair value cases, 2026-12-29. USD millions, per-share USD. Run: python3 cases_2026-12-29.py

Start: year to Jan 2027 at the middle of guidance: sales 7,090; operating profit 957 (42.8% gross margin less 29.3% overhead)
  less the 80 tariff refund = 877, 12.4% of sales, after share pay. The plan's own costs (30 this year) are taken off below.
Each later year, cash before interest = operating profit x (1 - 26%); write-offs and equipment spending are both about 3% of
  sales and cancel out
  - 12 cents of net new equipment and stock for each extra dollar of sales (released at half that rate when sales shrink)
  - 30 a year of plan costs in the first two years, after tax.
Claims on the business at the end of January 2027: notes at face 3,382, less cash above a 150 working balance 550,
  less Easton land at book 80, plus partners' share 2 = 2,754. Cash: 318 (Oct 31) + about 450 left over in the holiday
  quarter (guidance implies 504) - 70 dividends and buybacks = about 700.
Not in the claims: store leases 1,112 (rent is already a cost) and 184 of Victoria's Secret leases it guarantees.
"""
SALES, M0, SHARES, CLAIMS, TAX = 7090, 877 / 7090, 200, 2754, 0.26


def firm(g1, g2, margin, r=0.10, gt=0.02, reach=4):
    pv, s = 0.0, SALES
    def wc(s0, s1): return 0.12 * (s1 - s0) if s1 > s0 else 0.06 * (s1 - s0)
    for t in range(1, 11):
        s0, s = s, s * (1 + (g1 if t <= 5 else g2))
        m = M0 + (margin - M0) * min(1, t / reach)
        cash = s * m * (1 - TAX) - wc(s0, s) - (30 * (1 - TAX) if t <= 2 else 0)
        pv += cash / (1 + r) ** t
    n = s * (1 + gt)
    end = n * margin * (1 - TAX) - wc(s, n)
    return pv + end / (r - gt) / (1 + r) ** 10


def value(**k):
    return max(0.0, (firm(**k) - CLAIMS) / SHARES)


def holder_return(price, years=5, r=0.10, **k):
    """Yearly return to a share bought now, if all cash pays down net debt at 6.7% and the business is priced at 10% in year 5."""
    g1, g2, margin, gt = k["g1"], k["g2"], k["margin"], k["gt"]
    owed, s = CLAIMS, SALES
    for t in range(1, years + 1):
        s0, s = s, s * (1 + g1)
        m = M0 + (margin - M0) * min(1, t / 4)
        cash = s * m * (1 - TAX) - (0.12 if s > s0 else 0.06) * (s - s0) - (30 * (1 - TAX) if t <= 2 else 0)
        owed = owed * (1 + 0.067 * (1 - TAX)) - cash
    pv = 0.0
    for t in range(1, 6):
        s0, s = s, s * (1 + g2)
        pv += (s * margin * (1 - TAX) - (0.12 if s > s0 else 0.06) * (s - s0)) / (1 + r) ** t
    n = s * (1 + gt)
    pv += (n * margin * (1 - TAX) - (0.12 if n > s else 0.06) * (n - s)) / (r - gt) / (1 + r) ** 5
    end = max(0.01, (pv - owed) / SHARES)
    return (end / price) ** (1 / years) - 1, end


CASES = {  # name: (weight, inputs)
    "melts: rivals keep taking shoppers": (0.25, dict(g1=-.03, g2=-.02, margin=.08, gt=-.01)),
    "slow slide": (0.30, dict(g1=-.01, g2=.0, margin=.10, gt=.01)),
    "holds: sales grow a little, margin stays": (0.30, dict(g1=.01, g2=.015, margin=.12, gt=.02)),
    "recovers: the plan works": (0.15, dict(g1=.03, g2=.025, margin=.15, gt=.025)),
}
if __name__ == "__main__":
    print(f"start margin {M0:.1%}")
    for r in (.09, .10, .11):
        fair = 0.0
        for name, (w, k) in CASES.items():
            v = value(r=r, **k); fair += w * v
            print(f"r={r:.0%} {name:42s} {w:4.0%}  ${v:6.2f}  business ${firm(r=r, **k):,.0f}")
        print(f"   weighted ${fair:.2f}; less 30% ${fair*.7:.2f}, 35% ${fair*.65:.2f}, 40% ${fair*.6:.2f}")
    print("yearly return at $13.50 and value a share in five years:")
    for name, (w, k) in CASES.items():
        i, e = holder_return(13.50, **k)
        print(f"  {name:42s} {i:6.1%}  ${e:.2f}")
    print("value by lasting margin (sales flat for ten years, then +1%):")
    for m in (.06, .07, .08, .09, .10, .11, .12, .13, .15):
        print(f"  {m:.0%} ${value(g1=0, g2=0, margin=m, gt=.01):.2f}")
    print("value by yearly sales change for ten years (margin 12%):")
    for g in (-.04, -.03, -.02, -.01, 0, .01, .02, .03):
        print(f"  {g:.0%} ${value(g1=g, g2=g, margin=.12, gt=.01):.2f}")
