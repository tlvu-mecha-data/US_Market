"""NMIH fair value, 2026-12-30. $ millions; per share USD. Run: python3 cases_2026-12-30.py
Value = cash the company can hand to owners (buybacks), at 10%. Its bonds, cash and spare capital are NOT added on top: they back the
claims and their income is already in the profit. Claims include a yearly charge for a housing bust (stress_2026-12-30.py)."""
SH, PRICE = 76.0, 37.87        # diluted shares Q3 2026 (93.5 profit / $1.23) [Fact]; Webull close Dec 29, 2026
BOOK = 2703 + 90 - 26          # equity Sep 30 [Fact] + Q4 profit less buybacks [Guess]
TAX, INTEREST = .222, 28.0     # [Fact, 9M 2026]
IIF0, INVESTED0 = 233.0, 3530  # insurance in force $B and money invested (at cost), end 2026 [Guess from Sep: 229.7, 3,500]
# name, weight, ordinary claims %, bust charge %, IIF growth 2027-31 / after, net yield bps 2027 / 2031, bond yield 2027 / 2031, cost growth, share of profit paid out 2027-31
CASES = [
 ('weak', .25, .22, .23, .020, .025, 26.8, 24.5, .037, .038, .03, (.30,.35,.40,.50,.60)),
 ('base', .50, .18, .16, .040, .030, 27.0, 26.3, .038, .043, .03, (.33,.40,.50,.60,.70)),
 ('good', .25, .15, .11, .055, .035, 27.2, 27.2, .038, .046, .03, (.35,.45,.55,.70,.80)),
]
def value(c, r=.10, dl=0.0):
    n,w,lo,lb,g1,g2,y0,y1,b0,b1,cg,pay = c
    iif, eq, inv, cost, v, rows = IIF0, BOOK, INVESTED0, 124.0, 0.0, []
    for t in range(1,12):
        k = min(t,5); g = g1 if t<=5 else g2
        new = iif*(1+g); prem = (iif+new)/2*(y0+(y1-y0)*(k-1)/4)/10; iif = new
        cost *= 1+cg if t<=5 else 1+g2
        ni = (prem*(1-lo-lb-dl)+inv*(b0+(b1-b0)*(k-1)/4)-cost-INTEREST)*(1-TAX)
        roe = ni/eq
        if t==11: break
        p = pay[t-1] if t<=5 else 1-g2*eq/ni       # later: keep only what growth needs
        div = ni*p; eq += ni-div; inv += ni-div; v += div/(1+r)**t
        rows.append((2026+t, prem, prem*(lo+lb+dl), ni, ni/SH, roe, div, eq))
    tv = ni*(1-g2*eq/ni)/(r-g2)
    return (v+tv/(1+r)**10)/SH, rows
def weighted(**k): return sum(c[1]*value(c,**k)[0] for c in CASES)
if __name__ == '__main__':
    print(f'equity about {BOOK} = ${BOOK/SH:.2f} per diluted share')
    for c in CASES:
        v, rows = value(c); print(f'\n{c[0]} (weight {c[1]:.0%}): ${v:.2f} = {v*SH/BOOK:.2f}x equity')
        for q in rows[:6]+rows[-1:]: print('  %d premiums %.0f claims %.0f profit %.0f EPS-equivalent %.2f return %.1f%% paid out %.0f equity %.0f' % (q[0],q[1],q[2],q[3],q[4],q[5]*100,q[6],q[7]))
    f = weighted(); print(f'\nweighted ${f:.2f}; less 30% ${f*.7:.2f}; less 35% ${f*.65:.2f}; less 40% ${f*.6:.2f}')
    print('at 9%% %.2f, at 11%% %.2f; claims 5 points of premium worse %.2f / better %.2f' % (weighted(r=.09),weighted(r=.11),weighted(dl=.05),weighted(dl=-.05)))
    print('no housing bust ever, base case: %.2f' % value(CASES[1],dl=-.16)[0])
    a,b=.04,.20
    for _ in range(50):
        m=(a+b)/2
        if weighted(r=m)>PRICE: a=m
        else: b=m
    print(f'yearly return at ${PRICE} if the weighted cases happen: {m:.1%}')
