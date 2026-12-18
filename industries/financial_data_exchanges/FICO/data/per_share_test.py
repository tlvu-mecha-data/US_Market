# Usage: python3 per_share_test.py — FICO retained-earnings test per share, on all capital, and ROIC stand-in (2026-12-18 deep dive).
# Inputs typed from SEC companyfacts (FY ends 30 Sep). FICO paid no dividends after FY2017, so every $ of EPS was "kept"
# (and spent on buybacks). Recurring EPS removes one-offs after 24% tax and excess tax benefits on share pay.
eps_gaap = {2015: 2.65, 2016: 3.39, 2017: 4.14, 2018: 4.06, 2019: 6.34, 2020: 7.90, 2021: 13.40, 2022: 14.18,
            2023: 16.93, 2024: 20.45, 2025: 26.54, 2026: 36.32}
shares = {2015: 32.609, 2016: 32.308, 2017: 32.245, 2018: 31.180, 2019: 30.294, 2020: 29.932, 2021: 29.260,
          2022: 26.347, 2023: 25.367, 2024: 25.079, 2025: 24.561, 2026: 22.988}
# one-offs after tax ($m, + = add back): 2020 restructuring/lease impairment 45; 2021 gain on sale of Collections business −100.1
# and restructuring +8; 2025 restructuring 10.9 and excess tax benefit −27.6 (rate-recon line); 2026 settlement 65 + restructuring
# 27.3 − investment gain 47.9, excess tax benefit −14.0.
oneoff = {2020: 45 * 0.76, 2021: (-100.1 + 8) * 0.76, 2024: -14.9, 2025: 10.9 * 0.76 - 27.6, 2026: 44.4 * 0.76 - 14.0}
eps = {y: eps_gaap[y] + oneoff.get(y, 0) / shares[y] for y in eps_gaap}
dps = {2015: 0.08, 2016: 0.08, 2017: 0.04}
opinc = {2015: 137.5, 2020: 296.0 + 45, 2021: 505.5 - 100.1 + 8, 2025: 924.9 + 10.9, 2026: 1265.7 + 65 + 27.3}
debt = {2015: 608.0, 2020: 834.4, 2021: 1259.0, 2025: 3055.7, 2026: 5259.1}
cash = {2015: 86.1, 2020: 157.4, 2021: 195.4, 2025: 134.1, 2026: 217.6}
equity = {2015: 437.0, 2016: 481.3, 2017: 466.2, 2018: 287.4, 2019: 289.8, 2020: 331.1, 2021: -110.9, 2022: -801.9,
          2023: -688.0, 2024: -962.7, 2025: -1745.8, 2026: -3873.2}
ni = {2016: 109.4, 2017: 133.4, 2018: 126.5, 2019: 192.1, 2020: 236.4}
TAX = 0.24

print("Recurring EPS:", {y: round(v, 2) for y, v in eps.items()})
for a, b in [(2015, 2025), (2020, 2025), (2021, 2026), (2020, 2026), (2015, 2026)]:
    kept = sum(eps[y] - dps.get(y, 0) for y in range(a + 1, b + 1))
    print(f"Per share {a}->{b}: EPS {eps[a]:.2f} -> {eps[b]:.2f}, kept {kept:.2f}, $ per $1 kept = {(eps[b] - eps[a]) / kept:.2f}")
for a, b in [(2015, 2025), (2020, 2026), (2021, 2026)]:
    kept = sum(eps[y] - dps.get(y, 0) for y in range(a + 1, b + 1))
    nopat = lambda y: opinc[y] * (1 - TAX) / shares[y]
    nd = lambda y: (debt[y] - cash[y]) / shares[y]
    print(f"All capital {a}->{b}: after-tax op. income/share {nopat(a):.2f} -> {nopat(b):.2f}; kept {kept:.2f} + net debt "
          f"added/share {nd(b) - nd(a):.2f} -> $ per $1 = {(nopat(b) - nopat(a)) / (kept + nd(b) - nd(a)):.2f}")
print("ROE on start-of-year equity (only while equity was positive):",
      {y: f"{ni[y] / equity[y - 1]:.0%}" for y in ni})
ic_start = {2021: 834.4 + 331.1 - 157.4, 2025: 2209.0 - 962.7 - 150.7, 2026: 3055.7 - 1745.8 - 134.1}
for y, ic in ic_start.items():
    print(f"ROIC {y} (after-tax op. income / start-of-year debt + equity − cash, goodwill included): "
          f"{opinc[y] * (1 - TAX):.0f} / {ic:.0f} = {opinc[y] * (1 - TAX) / ic:.0%}")
# Buybacks in FY2026: $3,028m for 2.514m shares, average $1,204 (Q4 FY2026 call). Value at today's price:
px = 633.13
print(f"FY2026 buybacks worth today: 2.514m x ${px} = ${2.514 * px:,.0f}m vs $3,028m paid -> loss ${3028 - 2.514 * px:,.0f}m")
