"""Winnebago (WGO) fair value, four weighted cases. USD millions unless noted. Run: python3 cases_2026-12-29.py
Whole business valued on cash after tax and before interest, then debt is taken off.
Profit used: operating profit (after stock pay) + write-off of bought brands and dealer lists (~22 a year, no cash and nothing to replace).
Equipment spending is set equal to depreciation (~39 a year; actual FY2024-26 average 36, ten-year average 50)."""
TAX, WC = 0.24, 0.08          # tax rate; working capital needed per extra dollar of sales
SHARES = 28.5                 # diluted; stock pay is already a cost
DEBT = 450.0                  # face value: 100 at 6.25% (Jul 2028) + 350 at 3.25% (Jan 2030)
CASH = (181.4 + 101.8) / 2    # Aug and Nov 2026 average: cash swings with the season. ARCO's price is not disclosed
NET_DEBT = DEBT - CASH
PRICE = 23.97                 # Dec 29, 2026, during the day
S27, E27 = 2625.0, 72.0       # FY2027: middle of guidance; op profit ~50 + 22

# name, sales in FY2030, lasting margin before the write-offs, growth after, weight
CASES = [("Keeps losing ground", 2500, 0.0275, 0.015, 0.25),
         ("Stays like the last three years", 2800, 0.0375, 0.020, 0.35),
         ("Normal recovery", 3150, 0.0550, 0.0225, 0.30),
         ("Back to 2017-19 margins", 3500, 0.0800, 0.025, 0.10)]

def path(s30, m, g, years=10):
    s, p = [S27], [E27]
    for k in (1, 2, 3):
        s.append(S27 + (s30 - S27) * k / 3); p.append(s[-1] * (E27 / S27 + (m - E27 / S27) * k / 3))
    while len(s) < years:
        s.append(s[-1] * (1 + g)); p.append(s[-1] * m)
    cash = [x * (1 - TAX) - max(0, WC * (s[i] - (s[i - 1] if i else S27))) for i, x in enumerate(p)]
    return s, p, cash

def value(s30, m, g, r=0.10):
    s, p, c = path(s30, m, g)
    ev = sum(x / (1 + r) ** (i + 1) for i, x in enumerate(c))
    last = p[-1] * (1 + g) * (1 - TAX) - WC * s[-1] * g
    ev += last / (r - g) / (1 + r) ** len(c)
    return ev

def share(ev): return max(0.0, (ev - NET_DEBT) / SHARES)

def irr(s30, m, g):          # hold five years, all cash after interest goes to owners or debt, sold at 10%-rate value
    s, p, c = path(s30, m, g, 15)
    rest = sum(x / 1.1 ** (i + 1) for i, x in enumerate(c[5:]))
    last = p[-1] * (1 + g) * (1 - TAX) - WC * s[-1] * g
    rest += last / (0.10 - g) / 1.1 ** 10
    cash5 = sum(c[:5]) - 5 * 18 * (1 - TAX)
    end = (rest - NET_DEBT + cash5) / SHARES
    return (max(end, 0.01) / PRICE) ** 0.2 - 1

if __name__ == "__main__":
    for r in (0.09, 0.10, 0.11):
        tot = 0
        for n, s, m, g, w in CASES:
            ev = value(s, m, g, r); v = share(ev); tot += w * v
            print(f"{r:.0%} {n:34s} EV {ev:7.0f}  ${v:5.1f}  weight {w:.0%}  op margin {m-22/s:.1%}" + (f"  yearly return {irr(s,m,g):+.0%}" if r == .10 else ""))
        print(f"{r:.0%} fair value ${tot:.2f}   60%: ${tot*.6:.2f}   70%: ${tot*.7:.2f}")
    print("net debt", NET_DEBT, "EV at price", PRICE * SHARES + NET_DEBT)
    for m in (0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.06): print(f"sales 3000, margin {m:.1%}: ${share(value(3000, m, .02)):.1f}")
