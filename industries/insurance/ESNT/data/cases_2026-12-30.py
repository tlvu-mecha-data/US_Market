"""ESNT fair value, 2026-12-30. $ millions; per share USD. Run: python3 cases_2026-12-30.py
Same method as NMIH/data/cases_2026-12-30.py: value = cash the company can hand to owners (dividends and buybacks), at 10%. Bonds, cash and spare
capital are NOT added on top; they back the claims and their income is already in the profit. What is different here: Essent holds more equity than it
needs, so it pays out more than it earns for five years. Claims include a yearly charge for a housing bust (stress_2026-12-30.py)."""
SH, PRICE = 88.0, 64.86        # diluted shares end 2026: 88.0M out on Oct 31 [Fact], less Nov-Dec buybacks, plus staff awards [Guess]; Webull close Dec 29, 2026
BOOK = 5555 + 165 - 31 - 103 + 10   # equity Sep 30 [Fact] + Q4 profit - dividend - buybacks + share pay [Guess]
INTEREST = 33.0                # [Fact]
IIF0, INVESTED0 = 251.0, 6900  # insurance in force $B; bonds, cash and funds at cost
# name, weight, ordinary claims %, bust charge %, IIF growth 2027-31 / after, net yield bps 2027 / 2031, investment yield 2027 / 2031, GSE-risk and P&C profit, cost growth, tax 2027-29 / from 2030, payout 2027-31
CASES = [
 ('weak', .25, .30, .21,  .000, .020, 33.5, 31.0, .038, .039, 15, .03, .180, .235, (1.0,1.0,1.0,1.0,1.0)),
 ('base', .50, .25, .15,  .015, .025, 34.0, 33.0, .039, .044, 30, .03, .180, .235, (1.15,1.15,1.10,1.10,1.10)),
 ('good', .25, .21, .11,  .035, .030, 34.3, 34.3, .039, .046, 45, .03, .175, .200, (1.10,1.10,1.05,1.05,1.05)),
]
def value(c, r=.10, dl=0.0, tax2=None, pay=None):
    n,w,lo,lb,g1,g2,y0,y1,b0,b1,re,cg,t1,t2,po = c
    if tax2 is not None: t2 = tax2
    if pay is not None: po = (pay,)*5
    iif, eq, inv, cost, v, rows = IIF0, BOOK, INVESTED0, 173.0-10, 0.0, []     # costs: mortgage 135, title and head office 38, less other income 10
    for t in range(1,12):
        k = min(t,5); g = g1 if t<=5 else g2
        new = iif*(1+g); prem = (iif+new)/2*(y0+(y1-y0)*(k-1)/4)/10; iif = new
        cost *= 1+cg if t<=5 else 1+g2
        re *= 1 if t<=5 else 1+g2
        ni = (prem*(1-lo-lb-dl)+inv*(b0+(b1-b0)*(k-1)/4)+re-cost-INTEREST)*(1-(t1 if t<=3 else t2))
        roe = ni/eq
        if t==11: break
        p = po[t-1] if t<=5 else 1-g2*eq/ni        # later: keep only what growth needs
        div = ni*p; eq += ni-div; inv += ni-div; v += div/(1+r)**t
        rows.append((2026+t, prem, prem*(lo+lb+dl), ni, ni/SH, roe, div, eq, iif))
    tv = ni*(1-g2*eq/ni)/(r-g2)
    return (v+tv/(1+r)**10)/SH, rows
def weighted(**k): return sum(c[1]*value(c,**k)[0] for c in CASES)
if __name__ == '__main__':
    print(f'equity about {BOOK} = ${BOOK/SH:.2f} per diluted share')
    for c in CASES:
        v, rows = value(c); print(f'\n{c[0]} (weight {c[1]:.0%}): ${v:.2f} = {v*SH/BOOK:.2f}x equity')
        for q in rows[:6]+rows[-1:]: print('  %d premiums %.0f claims %.0f profit %.0f per today\'s share %.2f return %.1f%% paid out %.0f equity %.0f, per $100 insured %.2f' % (q[0],q[1],q[2],q[3],q[4],q[5]*100,q[6],q[7],q[7]/q[8]/10))
    f = weighted(); print(f'\nweighted ${f:.2f}; less 25% ${f*.75:.2f}; less 30% ${f*.7:.2f}; less 35% ${f*.65:.2f}')
    print('at 9%% %.2f, at 11%% %.2f; claims 5 points of premium worse %.2f / better %.2f' % (weighted(r=.09),weighted(r=.11),weighted(dl=.05),weighted(dl=-.05)))
    print('no Bermuda tax ever: %.2f; payout 80%% a year instead: %.2f; 130%%: %.2f' % (weighted(tax2=.18),weighted(pay=.8),weighted(pay=1.3)))
    print('no housing bust ever, base case: %.2f' % value(CASES[1],dl=-.15)[0])
    a,b=.04,.20
    for _ in range(50):
        m=(a+b)/2
        if weighted(r=m)>PRICE: a=m
        else: b=m
    print(f'yearly return at ${PRICE} if the weighted cases happen: {m:.1%}')
