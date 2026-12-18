# Usage: python3 per_share_test.py — Verisk retained-earnings test per share (2026-12-17 deep dive).
# Inputs typed from SEC companyfacts and Verisk Q4 earnings releases (8-K Ex. 99.1).
# Two series:
#  (a) company "diluted adjusted EPS", continuing insurance business (adds back intangible amortisation and one-offs);
#      same definition at both ends, so the test is fair on its own terms.
#  (b) GAAP diluted EPS (all businesses incl. later-sold ones), one-offs not removed.
adj_eps = {2022: 5.71 / 1.14, 2023: 5.71, 2024: 6.64, 2025: 7.16, "TTM": 7.16 - 5.34 + 5.76}   # 2022 backed out of "+14.0%"
gaap_eps = {2015: 3.01, 2016: 3.45, 2017: 3.29, 2018: 3.56, 2019: 2.70, 2020: 4.31, 2021: 4.08, 2022: 6.00,
            2023: 4.17, 2024: 6.71, 2025: 6.48, "TTM": 6.48 - 5.06 + 5.18}
# dividends paid per share = dividends paid / diluted shares (Verisk started a dividend in Q4 2019)
dps = {2016: 0, 2017: 0, 2018: 0, 2019: 40.8 / 166.6, 2020: 43.9 / 165.3, 2021: 188.2 / 163.3, 2022: 195.2 / 158.9,
       2023: 196.8 / 147.3, 2024: 221.3 / 142.8, 2025: 251.1 / 140.1, "TTM": 257.5 / 133.0}
order = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, "TTM"]


def test(eps, a, b):
    yrs = order[order.index(a) + 1: order.index(b) + 1]
    kept = sum(eps[y] - dps[y] for y in yrs)
    return eps[a], eps[b], kept, (eps[b] - eps[a]) / kept


for label, eps, windows in [("Adjusted EPS (continuing)", adj_eps, [(2022, "TTM"), (2022, 2025)]),
                            ("GAAP EPS (all businesses)", gaap_eps, [(2015, 2025), (2015, "TTM"), (2020, "TTM")])]:
    for a, b in windows:
        e0, e1, kept, r = test(eps, a, b)
        print(f"{label} {a}->{b}: EPS {e0:.2f} -> {e1:.2f}, kept {kept:.2f}, $ per $1 kept = {r:.2f}")
