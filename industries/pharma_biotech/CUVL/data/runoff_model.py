"""CUVL value model, 2026-12-24. Run: python3 data/runoff_model.py
USD millions unless noted. Fiscal years end 30 June. Facts are from the FY2026 20-F; everything in CASES is ours (research.md section 9).
The drug is valued year by year because two rival pills may arrive in 2027; the cash is counted only in part because owners have received ~6% of ten years of profit."""
FX = 0.652          # USD per AUD, 24 Dec 2026 [Reference]
SH = 50.8           # million diluted shares, before the planned 1-for-10 swap
PRICE = 3.78        # USD, Webull close 24 Dec 2026
US, ROW = 27.7, 36.6        # FY2026 sales
COGS = .17                  # FY2026 10.98 / 64.32
TAX = .30
R = .10
CASH = 252.1 * FX - 2.5 * FX   # cash and term deposits 30 Jun 2026 at today's rate, less the dividend paid since
RUN = 5.0                   # left in the business
CASES = dict(
  # us / row: sales against FY2026, FY2027..FY2031; opex: R&D + G&A + marketing; g: yearly change after FY2031
  # plant: Singapore plant and other projects that earn nothing; cr: part of the cash owners are credited with; x: price / after-tax profit in year 5
  weak=dict(us=[.95, .70, .50, .40, .35], row=[1.0, .92, .78, .64, .55], opex=[26, 26, 24, 22, 20], g=-.10, plant=60, cr=.30, x=4),
  base=dict(us=[1.0, .82, .70, .63, .60], row=[1.02, 1.0, .93, .86, .80], opex=[25.5, 25, 23, 21, 20], g=-.04, plant=23, cr=.60, x=6),
  good=dict(us=[1.03, 1.02, 1.02, 1.03, 1.04], row=[1.04, 1.07, 1.09, 1.11, 1.13], opex=[25, 23, 22, 22, 22], g=.01, plant=23, cr=.85, x=9))
def flows(c):
    out = []
    for u, r, o in zip(c['us'], c['row'], c['opex']):
        s = US * u + ROW * r
        out.append((s, max(0, (s * (1 - COGS) - o)) * (1 - TAX)))
    return out
def value(c):
    """Drug: profit after tax, mid-year, then a steady change for ever. Cash: what is left after the plant, times the credit."""
    f = flows(c); drug = sum(p / (1 + R) ** (i + .5) for i, (_, p) in enumerate(f))
    drug += f[-1][1] * (1 + c['g']) / (R - c['g']) / (1 + R) ** 4.5
    cash = (CASH - RUN - c['plant']) * c['cr']
    return (drug + cash) / SH, drug / SH, cash / SH
def five(c, y=.035, div=1.7):
    """Price in five years: profit times a multiple, plus the kept cash times the credit, plus dividends (including the planned A$0.50 special in every case)."""
    sp = .5 * FX * SH; cash = CASH - RUN - c['plant'] - sp; f = flows(c)
    for _, p in f: cash = cash * (1 + y * (1 - TAX)) + p - div
    return (f[-1][1] * c['x'] + cash * c['cr'] + sp * 1.1 + 5 * div) / SH, cash
def show(n, c):
    v, d, k = value(c); e, cash = five(c)
    print(f"{n:36s} value ${v:5.2f} (drug {d:4.2f} + cash {k:4.2f}) = A${v/FX:5.2f}  less 40% ${v*.6:4.2f}  20%/yr ${e/1.2**5:4.2f} = A${e/1.2**5/FX:4.2f}  year-5 ${e:5.2f}  return {(e/PRICE)**.2-1:6.1%}")
if __name__ == '__main__':
    print(f"cash today ${CASH:.0f}M = ${CASH/SH:.2f} a share, {CASH/(PRICE*SH):.0%} of market value ${PRICE*SH:.0f}M; FY2026 drug profit after tax {27.92*.7:.1f}M")
    for n, c in CASES.items():
        show(n, c); print('   sales, after-tax:', [(round(s, 1), round(p, 1)) for s, p in flows(c)], 'cash yr 5', round(five(c)[1]))
    b = CASES['base']
    for n, ch in {'cash counted in full': dict(cr=1), 'cash counted at 30%': dict(cr=.3), 'US sales hold': dict(us=[1]*5), 'US sales -65%': dict(us=[1,.75,.55,.42,.35]),
                  'Europe holds': dict(row=[1.02]*5), 'opex stays at 25.5': dict(opex=[25.5]*5), 'decline 10% a year after': dict(g=-.10), 'no decline after': dict(g=0),
                  'USD 60M of projects': dict(plant=60), 'price/profit 9 in year 5': dict(x=9), 'price/profit 4 in year 5': dict(x=4)}.items():
        show('base, ' + n, {**b, **ch})
