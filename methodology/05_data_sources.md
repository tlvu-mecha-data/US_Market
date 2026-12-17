# 05 — Data sources

## Order of trust

1. **Company filings** (primary): 10-K, 10-Q, 8-K, proxy (DEF 14A), shareholder letters, investor presentations.
2. **SEC EDGAR structured data** (XBRL, free, the same numbers as the filings):
   - `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json`: every reported fact for one company.
   - `https://data.sec.gov/submissions/CIK##########.json`: list of filings.
   - `https://www.sec.gov/files/company_tickers.json`: ticker → CIK.
   - Rules: send a User-Agent that names the app and a contact, stay under 10 requests a second.
3. **Industry and macro data:** FRED (St. Louis Fed), BLS, EIA (energy), FDIC (bank call reports), industry associations.
4. **Reference only (verify):** analyst reports, press, forums, social media.

## Where things live

| What | Where |
|---|---|
| Financial history | SEC EDGAR companyfacts (the screening code in `screen/` fetches it) and the 10-K itself |
| Pay, ownership, related parties | Proxy statement DEF 14A |
| Insider trades | Form 4 on EDGAR |
| Events, acquisitions, management changes | 8-K on EDGAR |
| Share prices | Webull connector in Claude sessions (`get_stock_snapshot`, then `tools/prices.py set-many`); scripts: Yahoo Finance daily close via `tools/prices.py fetch` (public chart endpoint, unofficial, no key); backup EODHD (`--source eodhd`, needs `EODHD_API_KEY`); or `tools/prices.py set` by hand |

## XBRL tags most used (us-gaap)

| Field in valuation.yaml | Usual tags (check the company actually uses them) |
|---|---|
| revenue | `Revenues`, `RevenueFromContractWithCustomerExcludingAssessedTax`, `SalesRevenueNet` (old) |
| net_income | `NetIncomeLoss` (attributable to the parent) |
| equity_end | `StockholdersEquity` (parent only, not including minority interest) |
| dividends | `PaymentsOfDividends`, `PaymentsOfDividendsCommonStock` |
| buybacks_net | `PaymentsForRepurchaseOfCommonStock` − `ProceedsFromIssuanceOfCommonStock` |
| d_and_a | `DepreciationDepletionAndAmortization`, `DepreciationAndAmortization` |
| capex | `PaymentsToAcquirePropertyPlantAndEquipment` |
| sbc | `ShareBasedCompensation` |
| diluted shares | `WeightedAverageNumberOfDilutedSharesOutstanding` (dei: `EntityCommonStockSharesOutstanding` for the cover page count) |
| debt | `LongTermDebtNoncurrent`, `LongTermDebtCurrent`, `ShortTermBorrowings`, `OperatingLeaseLiability`, `FinanceLeaseLiability` |
| cash | `CashAndCashEquivalentsAtCarryingValue`, `ShortTermInvestments`, `MarketableSecuritiesCurrent` |

Use only **annual** facts (`form: 10-K`, `fp: FY`, a full-year period). When a later 10-K restates a year, use the latest filing.

## Rules

- Every number in `valuation.yaml` has its source in `source`. When structured data and the 10-K disagree, **the 10-K wins**;
  note it in `notes.md`.
- Cross-checks: net income matches the income statement; share count matches the latest cover page after splits and buybacks;
  D&A and capex from the cash flow statement.
- Don't scrape sites that block bots, don't fake a browser, don't use internal APIs or tokens. Public files and official APIs only.
- The cloud environment must allow `data.sec.gov` and `www.sec.gov` (and `query1.finance.yahoo.com` for prices).
