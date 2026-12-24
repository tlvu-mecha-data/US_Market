"""PDD value model, 2026-12-24. Run: python3 data/cash_model.py
RMB billions unless noted. Facts are from the Q3 2026 release and the FY2025 20-F; everything in CASES is ours (research.md section 9).
The profit is kept, not paid out, so cash counts only when owners get it: nothing before year `start`, then paid evenly to year 10."""
FX = 6.70            # RMB per USD (company used 6.7045 at 30 Sep 2026)
SH = 1474            # million diluted ADS, Q3 2026
PRICE = 90.13        # 24 Dec 2026
GROSS = 455.4 + 82.2 + 115.7          # cash + short-term investments, restricted cash, long-term deposits and debt securities
LIAB = 212.3                          # every liability: merchants 130.9, accrued 70.1, others
WHT = 15.1                            # 10% China tax on 150.6 of undistributed profit, not booked
NET = GROSS - LIAB - WHT
CASES = dict(
  # op: normal operating profit; tax; g: growth yrs 1-5; g2: yrs 6-10; reinv: share of profit put into own brands, warehouses, Temu
  # bad: part of today's cash lost in new projects and fines; start: first payout year; dil: share growth; x: exit price / profit; cr: part of cash the market credits in year 5
  weak=dict(op=70, tax=.25, g=-.02, g2=0.0, gt=0.0, reinv=.30, bad=60, start=8, dil=.010, x=6, cr=.40),
  base=dict(op=100, tax=.22, g=.03, g2=.03, gt=.02, reinv=.20, bad=30, start=6, dil=.007, x=8, cr=.50),
  good=dict(op=120, tax=.20, g=.07, g2=.04, gt=.025, reinv=.15, bad=10, start=2, dil=.000, x=10, cr=.80))
def value(c, r=.10, y=.033):
    """Ten years of profit; payouts from `start`; then the business at a steady-growth value plus the cash left."""
    cash = NET - c['bad']; oe = c['op'] * (1 - c['tax']); pv = 0
    for t in range(1, 11):
        oe *= 1 + (c['g'] if t <= 5 else c['g2'])
        cash = cash * (1 + y) + oe * (1 - c['reinv'])
        if t >= c['start']:
            pay = cash / (11 - t); cash -= pay; pv += pay / (1 + r) ** t
    pv += oe * (1 - c['reinv'] / 2) * (1 + c['gt']) / (r - c['gt']) / (1 + r) ** 10
    return pv / FX * 1000 / (SH * (1 + c['dil']) ** 5)
def five(c, y=.033):
    """What an ADS would fetch in year 5 if nothing is paid before then (payouts before year 5 are left in the cash, at full value)."""
    cash = NET - c['bad']; oe = c['op'] * (1 - c['tax']); paid = 0
    for t in range(1, 6):
        oe *= 1 + c['g']; cash = cash * (1 + y) + oe * (1 - c['reinv'])
        if t >= c['start']:
            p = cash * .15; cash -= p; paid += p
    return (oe * c['x'] + cash * c['cr'] + paid) / FX * 1000 / (SH * (1 + c['dil']) ** 5), oe, cash
def show(n, c):
    v = value(c); e, oe, cash = five(c)
    print(f"{n:34s} value ${v:6.1f}  less 40% ${v*.6:5.1f}  20%/yr ${e/1.2**5:5.1f}  year-5 ${e:6.1f}  return {(e/PRICE)**.2-1:6.1%}  oe5 {oe:.0f} cash5 {cash:.0f}")
if __name__ == '__main__':
    print(f"net cash after every liability and China tax: RMB {NET:.0f}B = ${NET/FX:.1f}B = ${NET/FX*1000/SH:.2f} per ADS")
    oe = 104.7 * .78
    for cr in (1, .5, .3): print(f"today's price / last-12-month profit after tax, cash credited at {cr:.0%}: {(PRICE*SH/1000*FX - cr*NET)/oe:.1f}x")
    for n, c in CASES.items(): show(n, c)
    b = CASES['base']
    for n, ch in {'paid out from 2028': dict(start=2, cr=.8), 'never paid, market credits 30%': dict(cr=.3), 'cash credited in full in year 5': dict(cr=1),
                  'normal profit 85': dict(op=85), 'normal profit 115': dict(op=115), 'no growth': dict(g=0), 'growth 6%': dict(g=.06), 'exit 6x': dict(x=6), 'exit 10x': dict(x=10),
                  'China tax 25%': dict(tax=.25), 'no money lost in new projects': dict(bad=0, reinv=.05)}.items():
        show('base, ' + n, {**b, **ch})
