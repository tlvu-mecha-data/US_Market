# Usage: python3 data/sec_extract.py <companyfacts json for CIK 1383312> — prints Broadridge yearly XBRL lines (USD m).
# Fiscal year ends 30 June; labelled by the calendar year it ends in. Used for the 2026-12-17 deep dive.
import json,sys
import pandas as pd
d=json.load(open(sys.argv[1]));g=d['facts']['us-gaap']
def ann(c,unit='USD'):
    if c not in g or unit not in g[c]['units']: return {}
    out={}
    for f in g[c]['units'][unit]:
        if f.get('form')!='10-K': continue
        if 'start' in f:
            days=(pd.Timestamp(f['end'])-pd.Timestamp(f['start'])).days
            if not 350<=days<=380: continue
        elif f['end'][5:7]!='06': continue
        y=int(f['end'][:4])
        if y not in out or f['filed']>out[y][0]: out[y]=(f['filed'],f['val'])
    return {y:v[1] for y,v in out.items()}
cols={'rev':'Revenues','rev2':'RevenueFromContractWithCustomerExcludingAssessedTax','opinc':'OperatingIncomeLoss','ni':'NetIncomeLoss',
'eps':('EarningsPerShareDiluted','USD/shares'),'dps':('CommonStockDividendsPerShareDeclared','USD/shares'),
'divpaid':'PaymentsOfDividends','divpaid2':'PaymentsOfDividendsCommonStock','buyb':'PaymentsForRepurchaseOfCommonStock',
'optproc':'ProceedsFromStockOptionsExercised','eq':'StockholdersEquity','da':'DepreciationDepletionAndAmortization','da2':'DepreciationAndAmortization',
'amortint':'AmortizationOfIntangibleAssets','capex':'PaymentsToAcquirePropertyPlantAndEquipment','capsw':'PaymentsToDevelopSoftware',
'sbc':'ShareBasedCompensation','acq':'PaymentsToAcquireBusinessesNetOfCashAcquired','sh':('WeightedAverageNumberOfDilutedSharesOutstanding','shares'),
'cash':'CashAndCashEquivalentsAtCarryingValue','ltd':'LongTermDebtNoncurrent','ltd2':'LongTermDebt','std':'LongTermDebtCurrent','cfo':'NetCashProvidedByUsedInOperatingActivities',
'intexp':'InterestExpense','intexp2':'InterestExpenseNonoperating','tax':'IncomeTaxExpenseBenefit','gw':'Goodwill','intang':'IntangibleAssetsNetExcludingGoodwill',
'deferredcc':'CapitalizedContractCostNet','ccpay':'PaymentsForDeferredContractCosts','olease':'OperatingLeaseLiability'}
df=pd.DataFrame({k:(ann(*v) if isinstance(v,tuple) else ann(v)) for k,v in cols.items()}).sort_index()
pd.set_option('display.width',300); pd.set_option('display.max_columns',40); pd.set_option('display.max_rows',100)
m=df.copy()
for c in m.columns:
    if c not in('eps','dps'): m[c]=m[c]/1e6
print(m.loc[2010:].round(1).T.to_string())
