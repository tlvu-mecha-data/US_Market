# PKBK — Parke Bancorp, Inc.

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Reference prices below that rest on it are history; the verdict has not been reviewed again. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | banks (small, one local market; Washington Township, New Jersey) |
| Exchange | Nasdaq |
| Updated | 2026-12-24 (full 10-year deep dive, Duet; replaces the short write-up and the Dec 23 looks) |
| Status | **Too hard** while its two regulator orders are open (was Watch) |
| Reference value (USD/share) | $41.01 base (bear $25.90, bull $51.81) |
| Reference buy price (USD/share) | **$24.19** (was $25.90). Counts only after both orders end. Price $28.16 at 10:25 AM ET on 2026-12-24, 16% above |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year common equity | 10.7% / 9.7% / 12.6% in 2023 / 2024 / 2025; 10-year average 15.6%; about 15% over the last 12 months |
| $ earned per $1 retained (per share) | **$0.10–0.11** (2016–25), **$0.07–0.08** (2020–25). Fails the $0.20 test |
| Expected return at $28.16 | ~16% a year in the base case; ~5% bear, ~22% bull |
| Trading | ~$1.5M a day on average over the last 20 days, no problem for a $20–30K position |

> Labels: **[Fact]** company filings or regulator documents · **[Inference]** our reasoning · **[Reference]** third party, not
> verified · **[Guess]** an assumption we chose. USD; per-share numbers are for common shareholders.
> Claude Docs (two, both updated 2026-12-24 to this verdict at Murphy's ask): https://claude.ai/artifact/Ancq7U5KZaQYYus5f7DRmJ and
> https://claude.ai/artifact/Dwz6RQ9Wf6T2cs3cPfXWsd

## 0. Thesis summary

- **How it makes money:** takes deposits and brokered money, lends it against property in South Jersey and Philadelphia, and runs
  on very low costs (28–35 cents per dollar of revenue).
- **What is good:** profitable every year from 2008 to now, few late loans today, capital far above the minimum,
  0.93x book and 7x earnings.
- **What stops us:** the bank is still under two orders to fix weak anti-money-laundering controls, signed in October 2020.
  Our bank rules (`methodology/06_banks.md`, gate 1) rule out a bank with such an order open. The Dec 22–23 notes knew about the
  orders and raised the margin of safety, but missed that the rule says stop.
- **Pattern:** this is the second set of orders in 14 years (2012 was about bad lending), and in 2023 $9.5M of cash was stolen from a
  vault used for its cannabis customers.
- **Decision:** Too hard. Look again when both orders are ended. The reference price then is $24.19.

## 1. How the business makes money

### 1.1 Loans, 30 Sep 2026: $2,096M [Fact: 10-Q Q3 2026]

| Loan type | $M | Share | Note |
|---|---|---|---|
| Investor property (not owner-occupied) | 505.3 | 24.1% | |
| Investor homes (1–4 family) | 459.0 | 21.9% | landlords, not families living there |
| Homes (1–4 family) | 419.6 | 20.0% | |
| Apartment buildings | 244.3 | 11.7% | +41% in nine months |
| Construction | 231.3 | 11.0% | almost all variable rate, most due within a year |
| Owner-occupied property | 193.2 | 9.2% | |
| Business loans | 39.9 | 1.9% | |
| Consumer | 3.5 | 0.2% | |

- About 98% of loans rest on property, mostly around South Jersey, Philadelphia and parts of New York, with a new push into
  South Carolina. [Fact: 10-K FY2025; share is our sum]
- Office, hotel, retail and restaurant loans were 16.3% of loans at end-2025, up from 11.5% a year earlier. [Fact: 10-K]
- Largest borrower: $23.4M construction, current. [Fact: 10-K]
- Investor property, apartments and construction ≈ 245–250% of capital (regulators look harder above 300%). Adding investor homes
  ≈ 360%. Construction ≈ 57–60% (guide 100%). [Inference from 10-Q figures]
- Unfunded loan promises $246.9M, from $158.3M at year-end. [Fact]

### 1.2 Funding: $1,777M of deposits [Fact: 10-Q Q3 2026]

- Only 11% pay no interest. Brokered deposits $252.2M (14%), up from $9.1M in 2021. (The Dec 23 note gave $178.6M, which is only
  one part of that.)
- $165.0M borrowed from the Federal Home Loan Bank, all short term. Loans are 118% of deposits.
- Estimated uninsured deposits $742.1M (42%). Ready borrowing capacity covers 125% of that.
- Almost no bonds ($13.8M), so no hidden bond losses.
- **It is a lender with bought money, not a cheap-deposit bank.** [Inference]

### 1.3 Cannabis banking: big in 2021, small now [Fact: 10-Ks, 10-Q]

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Sep 2026 |
|---|---|---|---|---|---|---|---|---|
| Deposits, $M | 129.2 | 259.4 | 375.2 | 177.3 | 96.7 | 151.9 | 61.9 | 64.0 |
| Share of deposits | 9.6% | 16.3% | 21.2% | | | 9.3% | 3.5% | 3.6% |
| Loans, $M | | | | 3.8 | 27.1 | 43.4 | 47.0 | 52.0 |

- Deposit fees fell from $5.1M (2021) to $0.9M (2025). Four customers hold 42% of the deposits now.
- **The $9.5M theft.** Cash for cannabis customers was kept in an outside armored-car company's vault and was stolen. The loss was
  booked in Q3 2023 ($7.3M after tax). The CEO said the bank would pursue insurance; we found no recovery in later reports. [Fact for
  the loss; recovery: not found]
- The law is moving. State-licensed medical marijuana went to a lighter federal class in 2026; adult-use is still illegal federally.
  New Treasury guidance of December 2026 promises no action only for medical accounts, and only at banks with no recent final
  anti-money-laundering action. Parke's open orders may leave it outside that promise. [Reference: law-firm summary; Inference]

## 2. Industry and competitive position

Small US banks sell a commodity. An edge comes from cheap deposits, low costs or better lending. Parke has one of the three: low
costs, with 103 full-time staff and seven branches. Neutral industry. **Moat: none we can prove.** [Inference]

| Bank | Price Dec 23 | Our buy price | ROE | P/B | Expected return |
|---|---|---|---|---|---|
| **PKBK** | $27.83 | **Too hard** ($24.19 reference) | 14.0% (5y avg) | 0.92x | ~16% |
| Unity (UNTY, New Jersey) | $52.88 | $46.77 | 18.1% | 1.37x | 17.0% |
| Preferred (PFBC) | $88.45 | $77.09 | 20.4% | 1.32x | 16.5% |
| Princeton (BPRN, New Jersey) | $39.00 | $15.06 | 9.1% | 0.98x | |
| Esquire (ESQ) | | | 20.2% | 1.77x | |
| Bank7 (BSVN) | | | 21.9% | 1.77x | 9.8% |
| Northrim (NRIM) | | | 16.3% | 1.30x | |
| Civista (CIVB) | | | 10.9% | 0.91x | 13.1% |
| Peoples Fin. (PFIS) | | | 9.6% | 1.11x | |

Unity is the fair comparison: same state, same kind of lending, higher and steadier returns, no such orders in our notes, and about
the same expected return. There is no need to take Parke's problem to get Parke's price. [Inference]

## 3. Regulators

### 3.1 The two orders of October 2020 [Fact: 8-K exhibits Oct 2020; 10-K FY2025]

- One from the FDIC, one from the New Jersey banking department. Cause: a weak program against money laundering.
- Asked for: a board committee, a qualified officer, a new risk assessment, better controls and training, outside testing, a look back
  at accounts from 1 Jan 2019, and progress reports every quarter.
- No fine, no extra capital, no limit on growth or dividends. No end date. They "do not preclude further government action".
- **Still open.** The annual report of March 2026 says so. The New Jersey department still listed its order in December 2026. The
  10-Q for September 2026 still names the consent orders in its risk wording. We searched for an ending and found none.
- Cost: professional fees were $3.4M in 2025 and are falling in 2026. The larger cost is time and freedom: a merger needs a clean
  anti-money-laundering record.
- Six years is long. We don't know why; the regulators have not said. [Inference]

### 3.2 The orders of April 2012: bad lending [Fact: annual reports; FDIC and New Jersey documents]

- Both regulators ordered it to fix lending, problem loans, concentrations and management, and to ask before paying any dividend.
  They were later ended (date not found).
- Late and unpaid loans were 7.55% of loans in 2012. Foreclosed property peaked at $28.9M in 2013.

### 3.3 Smaller matters

- FDIC civil penalty of $32,931 in September 2019, reason not stated. [Fact: FDIC]
- A former branch manager was barred in January 2022 for taking about $73,101 from customers between 2018 and 2020. [Fact: FDIC]

## 4. Management and capital allocation

- **CEO Vito Pantilione**, 74, has run the bank since 1999. Paid $1.815M in 2025. His bonus was $567,500; we found no formula for it in
  the part of the proxy we read. A change of control pays him $3.4M. [Fact: proxy 2026]
- **His son Nicholas is the chief lending officer** ($585K, up from $391K). In a bank whose main risk is lending, the person who should
  say no to loans reports to his father. [Fact; Inference]
- Loans to insiders are tiny: $405K at end-2025. [Fact: 10-K note 4]
- Directors are mostly 72 to 80. Directors and officers own 12.5%. There is no rule against pledging or hedging shares. [Fact: proxy]
- In September 2026 the board dropped its rules that a director must own 25,000 shares and live within 50 miles, as it added a new
  director. [Fact: 8-K]
- Insiders: the vice chairman sold 13,500 shares near $31.6 in May–June 2026. The CEO made small purchases from 2022 to 2025. [Fact: Webull]
- **Good use of cash:** bought back 200,000 shares at $21.28 (2024) and 300,000 at $21.58 (2025), below book value. None in 2026 so far.
  Dividend $0.20 a quarter, about 20% of profit. Share count flat for ten years. [Fact]
- Auditor S.R. Snodgrass since 2022, clean opinions, controls called effective. [Fact]

### Lawsuits

| Case | Where it stands |
|---|---|
| Mori Restaurant (Voorhees Diner lease) | A bank unit was held liable for rent; trial on the amount held Sept 2026, amount not set. No reserve booked, size not disclosed [Fact: 10-Q] |
| Absecon Gardens condo association | Claim of about $1.7M, no reserve [Fact: 10-Q] |
| Experis US v. Parke Bancorp, filed 9 Feb 2026 in federal court | Breach of contract by a consulting firm. Amount and subject unknown; not named in the Q3 10-Q. We could not open the filings [Reference: Justia] |

## 5. Financials and quality

### 5.1 Ten years

| Year | Profit to common, $M | EPS | Dividend | Book | ROE, start-of-year | Margin (NIM) | Costs / revenue |
|---|---|---|---|---|---|---|---|
| 2016 | 17.3 | 1.45 | 0.30 | 11.89 | 18.8% | 3.96% | 45.6% |
| 2017 | 10.8 | 1.03 | 0.37 | 12.36 | 10.0% | 4.01% | 36.4% |
| 2018 | 24.4 | 2.07 | 0.35 | 13.08 | 20.5% | 3.92% | 31.6% |
| 2019 | 29.8 | 2.48 | 0.69 | 14.99 | 19.6% | | |
| 2020 | 28.4 | 2.37 | 0.64 | 16.95 | 16.0% | 3.31% | 30.4% |
| 2021 | 40.7 | 3.36 | 0.64 | 19.53 | 20.3% | 3.3% | 28.9% |
| 2022 | 41.8 | 3.44 | 0.68 | 22.28 | 18.0% | 3.77% | ~29% |
| 2023 | 28.4 | 2.35 | 0.72 | 23.78 | 10.7% | | |
| 2024 | 27.5 | 2.27 | 0.72 | 25.37 | 9.7% | 3.00% | 41.2% |
| 2025 | 37.8 | 3.16 | 0.72 | 27.88 | 12.6% | 3.64% | 35.0% |
| 9M 2026 | 36.2 | 3.04 | | 30.22 | | 4.15% | 28.2% (Q3) |

- 2016 includes about $5.9M after tax from selling its small-business lending arm. 2017 includes the tax-law charge.
- 2016 and 2017 book is corrected: the earlier file counted $20.0M and $16.0M of preferred stock as common book. Both are also adjusted
  for the 10% stock dividend. ROE here is total dollars of profit to common over common equity; the model uses per-share figures, so
  2017 shows 8.7% there.
- Assets grew from $1.02B (2016) to $2.33B (Sep 2026). Loans went from $852M to $2,096M and grew 3% in nine months of 2026. [Fact]

### 5.2 Why profit fell from 2022 to 2024, and why it came back

1. **Free money left.** Deposits paying no interest were $553.8M at end-2021 and averaged $188M in 2024. Cannabis customers were a
   large part of that.
2. **The rest got expensive.** Cost of interest-bearing deposits: 0.94% (2022), 3.33% (2023), 4.32% (2024). Interest paid went from
   $14.2M to $66.4M.
3. **The $9.5M theft** hit 2023.
4. **Recovery:** deposit cost fell to 3.57% by Q3 2026 while loans repriced up from 6.51% (2024) to 7.15%. In 2025, $14.9M of the added
   interest income came from rates and only $2.8M from growth. [Fact: 10-K FY2025, 10-Q]

**So the recovery is a rate gift, not a better bank.** The Fed raised rates in Q3 2026, and more of Parke's funding than of its loans
reprices within three months ($140M gap), so margin could turn down again. [Fact for the figures; Inference]

### 5.3 Retained earnings test: fails

| Window | EPS gain | Kept per share | Earned per $1 kept |
|---|---|---|---|
| 2016 → 2025 | $1.71 | ~$16–17 | **$0.10–0.11** |
| 2020 → 2025 | $0.79 | ~$10–11 | **$0.07–0.08** |
| 2022 → trailing 12 months | $0.54 | ~$8 | **$0.07** |

### 5.4 Credit

- Today it is clean: loans not paying $5.8M (0.28%), 60–89 days late $2.4M, reserves 1.69% of loans. Loans the bank itself grades as
  weak are about $16M. Losses were near zero from 2020 to 2025. [Fact: 10-Q, 10-K]
- Foreclosed property rose from $2.9M to $7.2M in 2026. Most of it is one $3.9M home that was extra collateral for an earlier
  foreclosure. The Dec 23 note called it an office building; the 10-Q does not support that. [Fact]

**The last bad time** [Fact: annual reports FY2012–FY2015]

| Year | Loans not paying | Set aside for losses, $M | Written off, $M | Profit to common, $M |
|---|---|---|---|---|
| 2008 | 1.50% | 2.1 | | 4.2 |
| 2009 | 4.22% | 5.3 | | 5.2 |
| 2010 | 4.38% | 9.0 | | 6.4 |
| 2011 | 7.11% | 10.5 | 5.9 | 6.3 |
| 2012 | 7.55% | 7.3 | 7.7 | 6.3 |
| 2013 | 5.49% | | | 8.5 |
| 2014 | 3.77% | | | 9.3 |
| 2015 | 1.79% | | 4.9 | 9.5 |

It lent badly into the last property bust, took five years to clean up, and still made money every year without flooding the market with
new shares (it did sell preferred stock). That is the best thing in its record. Its lending is concentrated in the same way today. [Inference]

### 5.5 Capital

Equity is 15.3% of assets. Tier 1 leverage 16.2%. A $30M loan was repaid in 2025. This is the strongest point in its favor. [Fact]

### 5.6 The bank gates

| Gate | Result |
|---|---|
| 1. Open enforcement about money laundering | **Fail.** Two orders, open since October 2020 |
| 1. Fast growth in property lending | Watch: apartments +41% in nine months, investor property about +30% in 2025 |
| 1. Uninsured deposits with bond losses | Pass: almost no bonds |
| 1. Reserve releases | Pass |
| 2. ROE at least 12–15% through a cycle | Borderline: 15.6% over ten years, 11.0% over 2023–25 |
| 2. ROA at least 1.0–1.2% | Pass: 1.4–2.1% |
| 2. Deposit cost | Fail: no cheap deposits |
| 2. Costs | Pass, among the lowest |
| 2. Retained earnings test | Fail |
| 3. Stress: 10% of loans in trouble, 30% lost = $62.9M | Narrow pass: one year of profit before losses is ~$65.1M |

## 6. Valuation (reference only)

Method: price to book against ROE, `valuation.yaml`.

| Case | ROE | Exit price/book | Value | Price for 20% a year | Return at $28.16 |
|---|---|---|---|---|---|
| Bear: rates turn, property losses, orders widen | 9% | 0.75x | $25.90 | $14.80 | ~5% |
| **Base** | 12.5% | 1.1x | **$41.01** | **$24.19** | ~16% |
| Base, but the discount never closes | 12.5% | 0.93x | $41.01 | $20.90 | ~13% |
| Bull: orders end, margin holds | 15% | 1.3x | $51.81 | $31.07 | ~22% |

- Why 12.5% and not 15%: 2018–2022 leaned on free cannabis deposits that are gone, 2026 leans on rates, and 2023–25 averaged 11.0%. [Guess]
- Exit 1.1x, was 1.2x: the stock has sat below book with ROE of 12% or more. [Inference]
- $24.19 is the lower of value less 40% ($24.61) and the 20%-a-year price ($24.19).

## 7. Decision

**Too hard while the orders are open.** It is cheap, well-capitalized and earning well, and it may do fine. But the case depends on two
regulators being satisfied, on something we cannot see from outside, at a bank that has been here before.

**What would make us look again**

1. Both orders ended, in writing, by the FDIC and New Jersey. This is the one that counts.
2. Loans not paying still under 1% and brokered deposits not above ~20% of deposits.
3. Then: buy at or below **$24.19**, refreshed for the newest book value. With the orders gone the margin of safety could drop to 30%,
   but the 20%-a-year price would still hold the buy price near $24.

**What would make us reject it:** a fine or a new order, limits on lending or dividends, or an insider-loan problem.

**Next dates:** Q4 results around late January 2027; annual report in March 2027 (it states whether the orders are still in force).

## Sources read

- 10-K FY2025; company annual report figures back to FY2008 (from the FY2012, FY2015–FY2018 and later reports, in part); 10-Q for June and
  September 2026; Q3 2026 results release; 2026 proxy (in part); 2020 orders; 2012 FDIC order; FDIC penalty and removal orders; New Jersey
  enforcement page (copy of 19 Dec 2026).
- Webull: ten years of statements (agree with company figures once preferred stock is removed), insider trades, prices and volume.

**Not opened or not known:** the Experis court papers; why the 2020 orders are still open; when the 2012 orders ended; whether any of the
$9.5M came back; the Mori amount; full text of every annual report between 2016 and 2024 (key tables and notes only); the CEO's bonus formula.
