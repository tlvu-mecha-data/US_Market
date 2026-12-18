# Usage: python3 -I morn_extract.py <companyfacts json for CIK 1289419>
# Prints Morningstar yearly XBRL lines (USD m), plus 9M 2025 / 9M 2026 and TTM to 30 Sep 2026.
import json,sys
from datetime import date
d=json.load(open(sys.argv[1]));g=d['facts']['us-gaap']
def days(f): return (date.fromisoformat(f['end'])-date.fromisoformat(f['start'])).days
def pick(tags,unit='USD'):
    if isinstance(tags,str): tags=[tags]
    ann={};ytd={};inst={}
    for t in tags:
        if t not in g or unit not in g[t]['units']: continue
        for f in g[t]['units'][unit]:
            if f.get('form') not in('10-K','10-Q'): continue
            e=f['end']
            if 'start' in f:
                n=days(f)
                if 350<=n<=380: k=('A',int(e[:4]));dd=ann
                elif 260<=n<=280 and e[5:7]=='09': k=('9M',int(e[:4]));dd=ytd
                else: continue
            else:
                k=('I',e);dd=inst
            if k not in dd or f['filed']>dd[k][0]: dd[k]=(f['filed'],f['val'])
    return ann,ytd,inst
cols={'rev':'Revenues','opinc':'OperatingIncomeLoss','ni':['NetIncomeLoss','ProfitLoss','NetIncomeLossAvailableToCommonStockholdersDiluted'],
'eps':(['EarningsPerShareDiluted'],'USD/shares'),'dps':(['CommonStockDividendsPerShareDeclared'],'USD/shares'),
'divpaid':['PaymentsOfDividends','PaymentsOfDividendsCommonStock'],'buyb':'PaymentsForRepurchaseOfCommonStock',
'da':'DepreciationDepletionAndAmortization','amort':'AmortizationOfIntangibleAssets','capex':'PaymentsToAcquirePropertyPlantAndEquipment',
'sbc':'ShareBasedCompensation','acq':['PaymentsToAcquireBusinessesNetOfCashAcquired'],'acqg':'PaymentsToAcquireBusinessesGross','oinv':'PaymentsToAcquireOtherInvestments',
'sh':(['WeightedAverageNumberOfDilutedSharesOutstanding'],'shares'),'tax':'IncomeTaxExpenseBenefit','cfo':'NetCashProvidedByUsedInOperatingActivities',
'intnet':'InterestIncomeExpenseNonoperatingNet','eqm':'IncomeLossFromEquityMethodInvestments','pretax':'IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments'}
insts={'eq':['StockholdersEquity','StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest'],'cash':'CashAndCashEquivalentsAtCarryingValue','ltd':['LongTermDebtNoncurrent','LongTermDebt'],
'invst':'ShortTermInvestments','gw':'Goodwill','intang':'IntangibleAssetsNetExcludingGoodwill','defrev':['ContractWithCustomerLiabilityCurrent','DeferredRevenueCurrent']}
rows={}
for k,v in cols.items():
    tags,unit=(v if isinstance(v,tuple) else (v,'USD'))
    a,y,_=pick(tags,unit)
    sc=1 if unit!='USD' else 1e6
    r={yr:val/sc for (_,yr),(_,val) in a.items()}
    for (_,yr),(_,val) in y.items(): r[f'9M{yr}']=val/sc
    if 2025 in r and '9M2025' in r and '9M2026' in r and k not in('eps','dps','sh'): r['TTM26']=r[2025]-r['9M2025']+r['9M2026']
    rows[k]=r
for k,v in insts.items():
    _,_,i=pick(v)
    r={}
    for (_,e),(_,val) in i.items():
        if e[5:]=='12-31': r[int(e[:4])]=val/1e6
        if e=='2026-09-30': r['Q3-26']=val/1e6
    rows[k]=r
yrs=list(range(2012,2026))+['9M2025','9M2026','TTM26','Q3-26']
print('col '+' '.join(f'{str(y):>8}' for y in yrs))
for k,r in rows.items():
    print(f'{k:7}'+' '.join(f'{r[y]:8.1f}' if y in r else '       -' for y in yrs))
