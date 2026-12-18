# Usage: python3 data/sec_extract.py <companyfacts json for CIK 1120193> — prints Nasdaq yearly XBRL lines (USD m). Used for the 2026-12-18 deep dive.
import json,sys
import pandas as pd
d=json.load(open(sys.argv[1]));g=d['facts']['us-gaap']
def ann(c,unit='USD',form='10-K',q=False):
    if c not in g or unit not in g[c]['units']: return {}
    out={}
    for f in g[c]['units'][unit]:
        if f.get('form')!=form: continue
        if 'start' in f:
            days=(pd.Timestamp(f['end'])-pd.Timestamp(f['start'])).days
            if not 350<=days<=380: continue
        y=int(f['end'][:4])
        if y not in out or f['filed']>out[y][0]: out[y]=(f['filed'],f['val'])
    return {y:v[1] for y,v in out.items()}
cols={'rev':'Revenues','rev2':'RevenueFromContractWithCustomerIncludingAssessedTax','cor':'CostOfRevenue','opinc':'OperatingIncomeLoss','ni':'NetIncomeLoss','nic':'NetIncomeLossAvailableToCommonStockholdersDiluted','eps':('EarningsPerShareDiluted','USD/shares'),
'dps':('CommonStockDividendsPerShareDeclared','USD/shares'),'divpaid':'PaymentsOfDividendsCommonStock','buyb':'PaymentsForRepurchaseOfCommonStock','taxw':'PaymentsRelatedToTaxWithholdingForShareBasedCompensation',
'eq':'StockholdersEquity','da':'DepreciationDepletionAndAmortization','amort':'AmortizationOfIntangibleAssets','capex':'PaymentsToAcquirePropertyPlantAndEquipment','capsw':'PaymentsToDevelopSoftware','sbc':'ShareBasedCompensation',
'acq':'PaymentsToAcquireBusinessesNetOfCashAcquired','sh':('WeightedAverageNumberOfDilutedSharesOutstanding','shares'),
'cash':'CashAndCashEquivalentsAtCarryingValue','ltd':'LongTermDebt','imp':'AssetImpairmentCharges','gwimp':'GoodwillImpairmentLoss','intexp':'InterestExpenseDebt','invinc':'InvestmentIncomeInterestAndDividend','tax':'IncomeTaxExpenseBenefit','cfo':'NetCashProvidedByUsedInOperatingActivities','rev3':'RevenuesLessTransactionBasedExpenses','tbe':'TransactionBasedExpenses','eqp':'StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest','nci':'MinorityInterest','divd':'PaymentsOfDividends','amort2':'AmortizationOfAcquiredIntangibleAssets','acq2':'PaymentsToAcquireBusinessesNetOfCashAcquiredAndOther','divest':'ProceedsFromDivestitureOfBusinessesNetOfCashDivested','shb':('WeightedAverageNumberOfSharesOutstandingBasic','shares')}
df=pd.DataFrame({k:(ann(*v) if isinstance(v,tuple) else ann(v)) for k,v in cols.items()}).sort_index()
pd.set_option('display.width',300); pd.set_option('display.max_columns',40)
m=df.copy()
for c in m.columns:
    if c not in('eps','dps'): m[c]=m[c]/1e6
print(m.loc[2012:].round(1).T.to_string())
