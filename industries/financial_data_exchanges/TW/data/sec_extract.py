# Usage: python3 -I data/sec_extract.py <companyfacts json for CIK 1758730>
# Prints Tradeweb yearly lines (USD m) used in valuation.yaml for the 2026-12-17 deep dive, whole-business basis
# (net income incl. the LLC units held by LSEG, equity incl. non-controlling interests). TTM = FY2025 - 9M 2025 + 9M 2026.
import json, sys
from datetime import date
d = json.load(open(sys.argv[1])); g = d['facts']['us-gaap']
def ann(c, unit='USD'):
    out = {}
    for f in g.get(c, {}).get('units', {}).get(unit, []):
        if f.get('form') != '10-K': continue
        if 'start' in f and not 350 <= (date.fromisoformat(f['end']) - date.fromisoformat(f['start'])).days <= 380: continue
        y = int(f['end'][:4])
        if y not in out or f['filed'] > out[y][0]: out[y] = (f['filed'], f['val'] / 1e6 if unit == 'USD' else f['val'])
    return {y: v[1] for y, v in out.items()}
def q(c, start, end):
    for f in g.get(c, {}).get('units', {}).get('USD', []):
        if f.get('start') == start and f['end'] == end: return f['val'] / 1e6
    return None
T = {'rev': 'RevenueFromContractWithCustomerExcludingAssessedTax', 'op': 'OperatingIncomeLoss', 'ni': 'ProfitLoss',
     'tax': 'IncomeTaxExpenseBenefit', 'eq': 'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest',
     'da': 'DepreciationAndAmortization', 'amort': 'AmortizationOfIntangibleAssets', 'soft': 'PaymentsForSoftware',
     'ppe': 'PaymentsToAcquirePropertyPlantAndEquipment', 'sbc': 'ShareBasedCompensation', 'div': 'PaymentsOfOrdinaryDividends',
     'nci': 'MinorityInterestDecreaseFromDistributionsToNoncontrollingInterestHolders', 'buy': 'PaymentsForRepurchaseOfCommonStock',
     'wh': 'PaymentsRelatedToTaxWithholdingForShareBasedCompensation', 'acq': 'PaymentsToAcquireBusinessesNetOfCashAcquired'}
data = {k: ann(v) for k, v in T.items()}
for k, v in T.items():
    a, b = q(v, '2025-01-01', '2025-09-30'), q(v, '2026-01-01', '2026-09-30')
    if k == 'eq':
        data[k][2026] = [f['val'] / 1e6 for f in g[v]['units']['USD'] if f['end'] == '2026-09-30'][0]
    elif k == 'nci':
        data[k][2026] = data[k].get(2025, 0) - 14.158 + 14.109   # 10-Q Q3 2026 cash flow: distributions to NCI 9M26 14.109, 9M25 14.158
    elif a is not None and b is not None and 2025 in data[k]:
        data[k][2026] = data[k][2025] - a + b
for y in range(2019, 2027):
    r = {k: data[k].get(y) for k in T}
    print(y, {k: (round(v, 1) if v is not None else None) for k, v in r.items()})
