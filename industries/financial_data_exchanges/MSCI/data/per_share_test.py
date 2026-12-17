# Usage: python3 per_share_test.py — MSCI retained-earnings test per share and on all capital (2026-12-17 deep dive).
# Inputs typed from SEC companyfacts (diluted EPS, DPS declared, operating income, diluted shares, debt, cash).
eps = {2015: 2.03, 2016: 2.70, 2017: 3.31, 2018: 5.66, 2019: 6.59, 2020: 7.12, 2021: 8.70, 2022: 10.72,
       2023: 14.39 - 1.79, 2024: 14.05, 2025: 15.69 + 0.50}   # 2023 less Burgiss revaluation gain $143m; 2025 plus one-off tax $38m
dps = {2015: 0.80, 2016: 1.00, 2017: 1.32, 2018: 1.92, 2019: 2.52, 2020: 2.92, 2021: 3.64, 2022: 4.58, 2023: 5.52,
       2024: 6.40, 2025: 7.20}
opinc = {2015: 403.9, 2020: 884.8, 2025: 1713.6}
shares = {2015: 109.9, 2020: 84.5, 2025: 76.6}
net_debt = {2015: 1579.4 - 777.6, 2020: 3366.8 - 1300.7, 2025: 6202.3 - 515.3}
TAX = 0.19
for a, b in [(2015, 2025), (2020, 2025), (2017, 2025)]:
    kept = sum(eps[y] - dps[y] for y in range(a + 1, b + 1))
    d_eps = eps[b] - eps[a]
    print(f"Per share {a}->{b}: EPS {eps[a]:.2f} -> {eps[b]:.2f}, kept {kept:.2f}, $ per $1 kept = {d_eps / kept:.2f}")
for a, b in [(2015, 2025), (2020, 2025)]:
    kept = sum(eps[y] - dps[y] for y in range(a + 1, b + 1))
    nopat = lambda y: opinc[y] * (1 - TAX) / shares[y]
    debt_added = net_debt[b] / shares[b] - net_debt[a] / shares[a]
    print(f"All capital {a}->{b}: after-tax op. income/share {nopat(a):.2f} -> {nopat(b):.2f}; owners kept {kept:.2f} + "
          f"net debt added per share {debt_added:.2f} -> $ per $1 = {(nopat(b) - nopat(a)) / (kept + debt_added):.2f}")
