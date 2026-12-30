"""MCBS: ROA with one-time items taken out, and with a normal loan-loss charge (0.20% of loans) in place of the real one.
Input: fdic_call_report_annual.csv (Metro City Bank, FDIC certificate 58181, USD thousands). Items below are USD millions."""
import csv, pathlib
D = {r['year']: r for r in csv.DictReader(open(pathlib.Path(__file__).with_name('fdic_call_report_annual.csv')))}
# before tax; positive = helped profit. Sources: 10-Ks FY2020-25, 10-Q Sep 2026.
PRE = {'2020': 1.7, '2021': 5.4, '2022': 2.8, '2023': 5.2, '2024': 20.9, '2025': 14.8, '2026-09': 5.2 + 3.2 + 1.7 - 2.1}
# after tax: merger costs (2025), tax-credit benefit (2026)
POST = {'2025': -3.95, '2026-09': 4.0}
NORMAL_LOSS = 0.0020
ys = list(D)
for y in ys[2:]:
    f = {k: float(v) for k, v in D[y].items() if k != 'year'}
    ni, avg = f['net_income'] / 1000, f['net_income'] / 1000 / (f['roa_pct'] / 100) * (12 / 9 if y == '2026-09' else 1)
    pre = (f['net_interest_income'] + f['nonint_income'] - f['nonint_expense'] - f['provision']) / 1000
    tax = max(0, 1 - ni / pre)
    t = 0.27 if y >= '2018' else tax
    k = 12 / 9 if y == '2026-09' else 1
    clean = ni - PRE.get(y, 0) * (1 - t) - POST.get(y, 0)
    prov = f['provision'] / 1000 - (-2.8 if y == '2022' else -1.7 if y == '2026-09' else 0)
    prev = float(D[ys[ys.index(y) - 1]]['net_loans']) / 1000
    norm = clean - (NORMAL_LOSS * (prev + f['net_loans'] / 1000) / 2 / k - prov) * (1 - t)
    print(f"{y:8} NI {ni:6.1f} ROA {f['roa_pct']:5.2f} clean {clean*k/avg*100:5.2f} with normal losses {norm*k/avg*100:5.2f}"
          f" fees/assets {f['nonint_income']/1000*k/avg*100:5.2f} tax {tax*100:4.1f}% avgassets {avg:7.0f}")
