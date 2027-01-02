"""Energy Recovery (ERII) fair value, four weighted cases. USD millions unless noted. Run: python3 cases_2027-01-02.py
Whole business valued on cash after tax and before interest at a 10% rate; then cash that is really free is added.
Operating profit is after stock pay. Equipment spending = wear. Interest on the cash is left out, because the cash is counted on its own."""
TAX = 0.21                    # 17% in 2025; the company expects a modest rise from 2026
CAP = 0.55                    # capital per extra dollar of sales: 2025 average receivables + stock + plant less payables, about 0.55 without goodwill
SHARES = 51.5                 # 50.8M outstanding plus about 0.7M for unvested stock [Guess]; most options are above today's price
PRICE = 6.84                  # close, Dec 31, 2026
# 2027 [Guess]: 55 large projects ("at least 50" in sight) + 24 smaller plants + 16 spare parts + 4 wastewater; 61% gross margin, 57 of overhead
S27, E27 = 99.0, 3.5

CASH = 85.6                   # Sep 30, 2026, no debt
OFF = {"receivables and stock to refill for 2027": 9.0,   # net working capital ~37 on Sep 30 against ~46 on average at 99 of sales
       "money the business needs day to day": 10.0,
       "Saudi plant above normal wear [Guess]": 8.0}
TAXLOSS = 6.0                 # 2026 loss lowers later tax bills; 6.5 booked in nine months
NET = CASH - sum(OFF.values()) + TAXLOSS

# name, sales in 2030, lasting operating margin, growth after, weight [Guess]
CASES = [("Gulf orders stay thin, rivals push prices down", 95, 0.06, 0.015, 0.25),
         ("Average year, bad years included", 125, 0.17, 0.030, 0.40),
         ("As good as 2024, without the CO2 losses", 150, 0.24, 0.035, 0.25),
         ("Most of the company's own 2029 aim", 190, 0.27, 0.040, 0.10)]

def path(s30, m, g, years=10):
    s, p = [S27], [E27]
    for k in (1, 2, 3):
        s.append(S27 + (s30 - S27) * k / 3); p.append(s[-1] * (E27 / S27 + (m - E27 / S27) * k / 3))
    while len(s) < years:
        s.append(s[-1] * (1 + g)); p.append(s[-1] * m)
    return s, p, [x * (1 - TAX) - CAP * (s[i] - (s[i - 1] if i else S27)) for i, x in enumerate(p)]

def end(s, p, g, r): return (p[-1] * (1 + g) * (1 - TAX) - CAP * s[-1] * g) / (r - g)

def value(s30, m, g, r=0.10):
    s, p, c = path(s30, m, g)
    return sum(x / (1 + r) ** (i + 1) for i, x in enumerate(c)) + end(s, p, g, r) / (1 + r) ** len(c)

def share(ev): return (ev + NET) / SHARES

def irr(s30, m, g):           # hold five years; cash adds up at no interest; then sold at the 10%-rate value
    s, p, c = path(s30, m, g, 15)
    rest = sum(x / 1.1 ** (i + 1) for i, x in enumerate(c[5:])) + end(s, p, g, 0.10) / 1.1 ** 10
    return ((rest + NET + sum(c[:5])) / SHARES / PRICE) ** 0.2 - 1

def fair(r=0.10): return sum(c[4] * share(value(*c[1:4], r)) for c in CASES)

if __name__ == "__main__":
    print(f"free cash {NET:.1f} = ${NET/SHARES:.2f} a share")
    for r in (0.08, 0.09, 0.10, 0.11, 0.12):
        for n, s, m, g, w in CASES:
            print(f"{r:.0%} {n:48s} ${share(value(s, m, g, r)):6.2f}  weight {w:.0%}" + (f"  yearly return {irr(s,m,g):+.1%}" if r == .10 else ""))
        print(f"{r:.0%} fair value ${fair(r):.2f}   60%: ${fair(r)*.6:.2f}   65%: ${fair(r)*.65:.2f}   70%: ${fair(r)*.7:.2f}")
    S = sum(c[1]*c[4] for c in CASES); O = sum(c[1]*c[2]*c[4] for c in CASES)
    print(f"weighted normal: sales {S:.0f}, op profit {O:.1f} ({O/S:.1%}), after tax {O*(1-TAX):.1f} = ${O*(1-TAX)/SHARES:.2f} a share before interest")
    print("whole business at today's price", round(PRICE*SHARES-NET), " weighted return", f"{sum(c[4]*irr(*c[1:4]) for c in CASES):+.1%}")
    for cap in (0.3, 0.9):
        CAP = cap; print("capital per sales dollar", cap, "fair", round(fair(), 2))
    CAP = 0.55
    for m in (.10,.15,.17,.20,.22,.24,.26,.28): print(f"sales 130, margin {m:.0%}: ${share(value(130, m, .03)):.2f}")
