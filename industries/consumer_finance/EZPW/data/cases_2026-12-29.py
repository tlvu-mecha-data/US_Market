"""EZCORP fair value cases, 2026-12-29. USD millions, per-share USD. Run: python3 cases_2026-12-29.py

Step 1. Yearly operating profit at a given gold price, starting from fiscal 2026 (239.6, gold averaged about $4,400 an ounce):
  scrap profit   = scrap sales (241.4 + 13 for SMG's missing quarter) x volume-and-price factor x margin
  pawn fees      = 598.2 + 14 x change; retail margin change x 868 of store sales
  saved          = bonuses and other costs that fall with profit [Guess]; SMG's missing quarter adds 4
Step 2. After 25.7% tax, growth must be paid for: each year's growth costs growth / return on new money.
Step 3. Claims: 7.375% notes 300 - cash above 75 kept in stores (220) - Cash Converters stake at market 54 + outside partners 1 = 27.
Check on step 1: fiscal 2025 made 149 with gold averaging about $3,065, 26.3 of it scrap profit, before SMG and about 70 bought stores.
Shares 84.5M: 61.35 out + 21.31 for the called convertible notes (230,000 x 92.6602 / 1000) + about 1.8 of staff awards.
The convertible notes are counted as shares only, not as debt too. Leases are treated as rent.
"""
TAX, SHARES, CLAIMS, R = 0.257, 84.5, 27.0, 0.10


def op_profit(scrap_factor, scrap_margin, fees, retail_pts, saved):
    scrap = 254.4 * scrap_factor * scrap_margin
    return 239.6 + 4 + (scrap - 71.7) + 612 * fees + 868 * retail_pts + saved


def value(op, g1, g2, ret, gt=0.025, r=R):
    n, pv = op * (1 - TAX), 0.0
    for t in range(1, 11):
        g = g1 if t <= 5 else g2
        n *= 1 + g
        pv += n * (1 - g / ret) / (1 + r) ** t
    end = n * (1 + gt) * (1 - gt / 0.12) / (r - gt)
    return (pv + end / (1 + r) ** 10 - CLAIMS) / SHARES


def yearly_return(price, *a):
    lo, hi = 0.04, 0.40
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if value(*a, r=m) > price else (lo, m)
    return lo


def eps(op):
    """Per share: 23.2 senior-note cost, about 8 interest income, 5.6 from Cash Converters."""
    return (op - 23.2 + 8 + 5.6) * (1 - TAX) / SHARES


CASES = {  # name: (weight [Guess], operating profit, growth 1-5, 6-10, return on new money)
    "gold falls to about $2,950 (a third below fiscal 2026)": (0.25, op_profit(.45, .15, -.07, -.02, 12), .03, .03, .11),
    "gold stays near today's $3,540": (0.40, op_profit(.65, .15, -.04, -.01, 10), .05, .04, .12),
    "today's gold, stores keep improving": (0.20, op_profit(.65, .15, 0, 0, 0), .08, .05, .14),
    "gold back to about $4,400 and stays": (0.15, op_profit(1.0, .20, 0, 0, 0), .06, .04, .13),
}
if __name__ == "__main__":
    fair = 0
    for k, (w, *a) in CASES.items():
        v = value(*a)
        fair += w * v
        print(f"{k:56s}{w:4.0%} op {a[0]:5.0f} eps {eps(a[0]):.2f} value {v:6.2f} return at 21.91 {yearly_return(21.91, *a):.1%}")
    print(f"fair {fair:.2f}; 30% off {fair*.7:.2f}; 35% off {fair*.65:.2f}; 40% off {fair*.6:.2f}")
    low = op_profit(.35, .15, -.14, -.025, 20)
    print(f"gold a third below today, about $2,370 (the 2024 average): op {low:.0f} eps {eps(low):.2f} value {value(low, .03, .03, .11):.2f}")
    b = CASES["gold stays near today's $3,540"][1:]
    print("discount 8/9/10/11/12%:", [round(value(*b, r=x), 1) for x in (.08, .09, .10, .11, .12)])
    print("10M more op profit:", round(value(b[0] + 10, *b[1:]) - value(*b), 2))
