"""Lindsay (LNN) fair value, four weighted cases. USD millions unless noted. Run: python3 cases_2026-12-29.py
Whole business valued on cash after tax and before interest at a 10% rate; then cash that is really free is added and debts taken off.
Operating profit is after stock pay. Equipment spending = wear (depreciation), except the plant work still to pay in FY2027.
Interest earned on cash ($9.9M net in FY2026) is left out of profit, because the cash is counted on its own."""
TAX = 0.25                    # company guidance for FY2027: 24.5-25%
CAP = 0.60                    # capital needed per extra dollar of sales; the business holds 0.68 today, 0.51 without bought goodwill
SHARES = 10.2                 # diluted; 10.19M outstanding on Nov 9, 2026
PRICE = 92.11                 # close, Dec 29, 2026
S27, E27 = 600.0, 60.0        # FY2027 [Guess]: about half of the $70M project gap filled, $8M of savings, steel dearer than prices allow for

CASH = 189.8                  # Aug 31, 2026; 124.2 of it abroad
FREE = CASH - 35 - 0.10 * 124.2          # less money the business needs day to day, less 10% on foreign cash (tax and currency) [Guess]
OWED = {"notes, 3.82%, Feb 2030": 115.0, "cleanup in Nebraska, after tax": 10.6 * 0.75, "plant work above normal wear, FY2027": 17.0}
# Not taken off: operating leases (~$18M), because their rent is already a cost in operating profit; and the $9M purchase of
# Setorial in Brazil, which is taken as worth what it cost. The guardrail suits are not in the value, since no size is known.
NET = FREE - sum(OWED.values())

# name, sales in FY2030, lasting operating margin, growth after, weight
CASES = [("Long farm slump, as in 2015-19", 570, 0.080, 0.0150, 0.20),
         ("Average of 2010-26", 650, 0.110, 0.0225, 0.35),
         ("As good as 2020-26", 700, 0.125, 0.0250, 0.35),
         ("Projects and paid software keep coming", 780, 0.145, 0.0300, 0.10)]

def path(s30, m, g, years=10):
    s, p = [S27], [E27]
    for k in (1, 2, 3):
        s.append(S27 + (s30 - S27) * k / 3); p.append(s[-1] * (E27 / S27 + (m - E27 / S27) * k / 3))
    while len(s) < years:
        s.append(s[-1] * (1 + g)); p.append(s[-1] * m)
    cash = [x * (1 - TAX) - CAP * (s[i] - (s[i - 1] if i else S27)) for i, x in enumerate(p)]
    return s, p, cash

def end(s, p, g, r): return (p[-1] * (1 + g) * (1 - TAX) - CAP * s[-1] * g) / (r - g)

def value(s30, m, g, r=0.10):
    s, p, c = path(s30, m, g)
    return sum(x / (1 + r) ** (i + 1) for i, x in enumerate(c)) + end(s, p, g, r) / (1 + r) ** len(c)

def share(ev): return (ev + NET) / SHARES

def irr(s30, m, g):           # hold five years; all cash is paid out or adds up at no interest; then sold at the 10%-rate value
    s, p, c = path(s30, m, g, 15)
    rest = sum(x / 1.1 ** (i + 1) for i, x in enumerate(c[5:])) + end(s, p, g, 0.10) / 1.1 ** 10
    return ((rest + NET + sum(c[:5])) / SHARES / PRICE) ** 0.2 - 1

if __name__ == "__main__":
    print(f"free cash {FREE:.0f}, owed {sum(OWED.values()):.0f}, net {NET:.0f} = ${NET/SHARES:.2f} a share")
    for r in (0.08, 0.09, 0.10, 0.11):
        tot = 0
        for n, s, m, g, w in CASES:
            v = share(value(s, m, g, r)); tot += w * v
            print(f"{r:.0%} {n:40s} ${v:6.1f}  weight {w:.0%}" + (f"  yearly return {irr(s,m,g):+.1%}" if r == .10 else ""))
        print(f"{r:.0%} fair value ${tot:.2f}   70%: ${tot*.7:.2f}")
    S = sum(c[1]*c[4] for c in CASES); O = sum(c[1]*c[2]*c[4] for c in CASES)
    print(f"weighted normal: sales {S:.0f}, op profit {O:.1f} ({O/S:.1%}), after tax {O*.75:.1f} = ${O*.75/SHARES:.2f} a share before interest")
    print("whole-business price today", round(PRICE*SHARES-NET))
    for cap in (0.3, 0.6, 1.0):
        CAP = cap; print("capital per sales dollar", cap, "fair", round(sum(c[4]*share(value(*c[1:4])) for c in CASES), 2))
    CAP = 0.60
    for m in (.10,.11,.12,.13,.14,.15,.16,.17,.18): print(f"sales 670, margin {m:.0%}: ${share(value(670, m, .025)):.0f}")
