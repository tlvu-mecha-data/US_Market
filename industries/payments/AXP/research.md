# AXP — American Express Company

> **Current buy price: $186.00** (2026-12-29: fair value $286.15 less a 35% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | payments (closed-loop card network + card issuer + lender) |
| Exchange | NYSE |
| Updated | 2026-12-17 |
| Status | **Watch** — wonderful business at a full price. Murphy chose Watch (2026-12-17) although it fails bank gate 1: open anti-money-laundering orders from the Fed and OCC (October 2026). |
| Intrinsic value (USD/share) | **$286** base case (range ~$200–$340 by assumption, section 6) |
| Old buy price, before 2026-12-29 (USD/share) | **$164** (price on 2026-12-17: $298.17) |
| Risk / margin of safety | Medium-high / 35% (30% default + 5 points: lender, open orders, rate-cap bill) |
| ROE on start-of-year equity (5y avg) | **37%** (2022–TTM Q3 2026, common equity); 10-year average 32% incl. 14% in 2017 and 2020 |
| $ earned per $1 retained (5y) | Company basis **$0.46** ✅ · per share **$0.16** ❌ (buybacks at 15–24× earnings drag it; section 4.2) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not
> verified · **[Guess]** an assumption we chose. Fiscal year = calendar year. "TTM" = 12 months to 30 Sep 2026 (FY2025 − 9M
> 2025 + 9M 2026), because the FY2026 10-K comes out only in February 2027. Money in USD millions. ROE and the retained
> test use **common** shareholders' numbers (AXP has $1.6B of preferred shares).

## 0. Thesis summary

- **How it makes money:** American Express is a card network, a card issuer and a merchant acquirer in one ("closed
  loop"). It earns the merchant fee on every purchase (discount revenue, 52% of 2025 revenue), annual card fees (14%),
  interest on card balances (net interest income 24%) and other fees (10%). Its 153 million cards (87 million issued by
  itself) carried $1.67 trillion of spending in 2025. [Fact: 10-K FY2025, Tables 1 and 5]
- **Why it is great:** the richest customer base in payments, a brand people pay $100–$900 a year to carry, and a
  spending-centred model: card members spend ~$25,000 a year each, three to four times a typical Visa card, and pay their
  bills. Net write-offs ~2% versus ~5–6% at mass-market issuers [Reference]. ROE on start-of-year common equity 36–38% every
  year since 2021 on 9× leverage, much higher than any bank. It stayed profitable in 2008, 2009 and 2020. [Fact: SEC data]
- **Management:** Stephen Squeri (CEO since 2018) has grown revenue 10% a year and turned premium card fees into a growth
  engine (fees +18% in 2025). Capital return is disciplined (pays out ~80% of profit). But **two enforcement actions in two
  years** — a $230M DOJ/Fed settlement over misleading small-business sales practices (January 2025, practices ended 2021)
  and Fed/OCC cease-and-desist orders plus a $350M fine for anti-money-laundering failures (October 2026, still open). CEO pay
  $46.2M in 2025 (814× the median worker) is very high.
- **Biggest risks:** (1) **credit**: it lends $233B; a deep recession would cut profit sharply for a year or two (stress
  test below says it survives easily); (2) **regulation**: the open AML orders, the 10% credit-card interest cap bill
  (S.381/H.R.1944, pending; Squeri warned against it on 9 Dec 2026), merchant antitrust suits against its anti-steering rules;
  (3) **competition** for premium cardholders (Chase Sapphire, Capital One Venture X) pushes up rewards and benefits costs.
- **Valuation and buy price:** book value $50.99/share, price $298.17 = 5.85× book, 17.5× adjusted TTM EPS. Base-case
  intrinsic value **$286** (two-stage earnings model: EPS $16.50 growing 9% then 6% then 3%, ROE 30%, 10% discount rate).
  After a 35% margin of safety $186; highest price for 20% a year $164. **Buy price $164.** At today's price we expect about
  **5% a year**. The stock is down ~22% from its high, but still far above our price.
- **Decision: Watch at $164.** Our banks rule (`methodology/06_banks.md`, gate 1) says an open anti-money-laundering order
  means Too hard. Murphy chose Watch instead (2026-12-17): the business is excellent, the fines are small next to profit,
  and the price is far above $164 anyway. Before buying, check the status of the orders first.

## 1. How the business makes money

### 1.1 Products, customers, channels

AmEx runs four segments [Fact: 10-K FY2025 Item 1]:

| Segment | What it does | 2025 billed business |
|---|---|---|
| U.S. Consumer Services (USCS) | Consumer charge and credit cards (Platinum, Gold, Blue Cash, Delta/Hilton/Marriott cobrand), banking (savings, checking) | ~$680B [Inference from segment tables] |
| Commercial Services (CS) | Small business cards (biggest US small-business card issuer [Reference]), corporate cards, expense software, business banking | $707.5B (incl. international commercial) |
| International Card Services (ICS) | Consumer and small business cards outside the US | ~$290B [Inference] |
| Global Merchant and Network Services (GMNS) | Merchant acquiring, network partnerships (banks issuing AmEx cards abroad), loyalty coalition | — |

Scale [Fact: 10-K FY2025 Table 5; Q3 2026 supplement]: billed business **$1,669.8B** in 2025 (+8%), network volumes
$1,897B; 152.8M cards in force (86.6M proprietary); average proprietary card member spending **$25,453** a year; average fee
per card $117 (2025) rising to $136 in Q3 2026 after the US Platinum refresh. Merchant acceptance: 190M+ locations, acceptance
outside the US more than doubled in four years (Q3 2026 release).

**Delta Air Lines** is the single biggest partner: the Delta cobrand cards are ~13% of worldwide billed business and ~21% of
card member loans; the contract runs to the end of 2029 [Fact: 10-K FY2025 Item 1]. Losing it would hurt (Costco left in 2016
and took ~8% of billed business [Reference]).

### 1.2 Revenue by type

| Revenue line (USD m) | 2023 | 2024 | 2025 | 9M 2026 (YoY) | Driver | Source |
|---|---|---|---|---|---|---|
| Discount revenue (merchant fee) | 33,416 | 35,192 | 37,401 | 29,845 (+8%) | Billed business × discount rate (2.24% in 2025, slowly falling) | 10-K FY2025; Q3 2026 supplement |
| Net card fees | 7,255 | 8,449 | 9,993 | 8,583 (+17%) | Premium cards, fee increases (Platinum $895 from 2025) | " |
| Service fees and other | 6,710 | 6,765 | 7,471 | 5,896 (+7%) | FX fees, travel, network partners | " |
| Net interest income | 13,134 | 15,543 | 17,364 | 14,282 (+11%) | Card balances × net interest yield (8.1% 2025) | " |
| **Revenue net of interest expense** | **60,515** | **65,949** | **72,229** | **58,606 (+10%)** | | " |
| Provisions for credit losses | 4,923 | 5,185 | 5,256 | 3,320 (−14%) | Write-offs plus reserve changes | " |

10-year growth of revenue net of interest expense: $32.8B (2015) → $72.2B (2025) = **8.2% a year**; EPS $5.05 → $15.38 =
**11.8% a year** [Fact: SEC companyfacts; Inference for the rates]. TTM revenue $77.6B.

### 1.3 Revenue drivers and cost structure

- **Spend-centric model.** Most revenue comes from spending, not borrowing: discount revenue + card fees = 66% of revenue.
  AmEx's merchant fee (2.24%) is higher than a Visa/Mastercard bank card's interchange because AmEx brings bigger spenders
  [Inference]. Net interest income is 24% — much less than at Capital One or Synchrony, where interest is most of revenue.
- **The biggest cost is giving value back:** card member rewards ($20B+ a year), business development (payments to cobrand
  partners like Delta) and card member services (lounges, credits) — in 9M 2026: rewards $15.0B, business development $5.1B,
  services $5.9B (+44%, Platinum refresh) against revenue $58.6B [Fact: Q3 2026 supplement]. These "variable customer
  engagement costs" are ~44% of revenue [Inference]. They are the price of the moat and they keep rising.
- **Marketing** $6.5B a year (~9% of revenue) to win ~12–13M new proprietary cards a year (12.5M in 2025, 76% fee-paying in Q3
  2026) [Fact: 10-K, Q3 release].
- **Funding:** $152.5B of customer deposits (mostly insured US retail savings; uninsured only $13.0B, 8.5%), $56.4B long-term
  debt and card securitisations [Fact: 10-K FY2025 Table 17 and deposits note].

### 1.4 Capital needs

Unlike Visa and Mastercard, AmEx needs real equity: it must hold capital against its card balances. CET1 ratio 10.9% at
30 Sep 2026 (target range 10–11%; minimum 4.5% + 2.5% stress buffer = 7.0%) on $270B risk-weighted assets [Fact: Q3 2026
supplement; 10-K FY2025 Supervision and Regulation]. Each extra $1 of card balances needs ~$0.11 of equity. Capex ~$2.4B
(2025, mostly technology) is small next to profit [Fact: cash flow]. So growth absorbs ~20% of profit and the rest is paid
out. [Inference]

## 2. Industry and competitive position

### 2.1 Industry structure (summary of `../_industry.md`)

Payments is a tailwind industry (cash → card → digital). Visa and Mastercard take a toll on volume with no credit risk; issuers
carry the credit risk; AmEx does both in one company. Competitors: Visa and Mastercard networks; big bank issuers for premium
cardholders (JPMorgan Chase Sapphire, Citi, Capital One Venture X; Capital One now also owns the Discover network, the only
other US closed loop); wallets (Apple Pay sits on top of cards, not against them); instant-payment rails abroad. [Fact: 10-K
FY2025 Competition; Inference]

### 2.2 Peers (5-year averages, from `../_industry.md` and SEC data)

| | AXP | V | MA | Card lenders (COF, SYF, DFS) |
|---|---|---|---|---|
| ROE on start equity, 5y | 37% (common) | 51% | 173%* | ~10–20% [Reference] |
| Net write-off rate, 2025 | 2.0–2.3% | n/a (no loans) | n/a | ~5–6% [Reference] |
| Takes credit risk | Yes | No | No | Yes |
| P/E (TTM) | 17.5× (adjusted) | ~34× | ~34× | ~10–13× [Reference] |
| P/B | 5.85× | — | — | ~1–2× [Reference] |

\* Mastercard's equity is tiny because of buybacks; the ratio is not comparable.

AmEx sits between the networks and the banks: much better than any card lender, less pure than Visa/Mastercard. The market
prices it that way too (17× earnings vs 34× for V/MA and ~11× for lenders). [Inference]

### 2.3 Moat and the numbers that prove it

1. **Brand and premium customer base.** Card fees grew from $7.3B (2023) to $10.0B (2025) while new card acquisitions held
   at 12–13M a year — people pay more each year for the same brand [Fact: 10-K]. JD Power #1 US credit card satisfaction for
   7 years running (Q3 2026 release).
2. **Closed-loop data.** AmEx sees both sides of every transaction, which helps underwriting (low write-offs) and merchant
   offers [Inference; 10-K Item 1].
3. **Spending network effect.** Merchants pay a higher fee because AmEx customers spend more; customers stay for rewards
   funded by that fee. Acceptance gaps (the old weakness) are closing: 190M+ locations, international acceptance doubled in 4
   years [Fact: Q3 2026 release].
4. **Credit quality as a moat:** net write-offs 1.8–2.3% and 30+ day delinquencies 1.2–1.3% for 15 straight quarters while
   card balances grew 8% a year [Fact: Q3 2026 supplement; Motley Fool 2026-12-08 for the 15 quarters, Reference]. November
   2026: US consumer write-offs 1.7%, small business 2.3%, delinquencies 1.2–1.4% [Fact: 8-K 2026-12-15].

Where the moat is weaker than Visa's: AmEx must **pay** to keep customers (rewards and partner costs rise with revenue), and
it is exposed to merchant pushback on its fee (surcharging, steering lawsuits).

### 2.4 Bad years

| Year | Net income (common) | ROE on start equity | What happened | Source |
|---|---|---|---|---|
| 2008 | 2,699 (total) | ~24% | Financial crisis; became a bank holding company, took $3.4B TARP, repaid June 2009 [Reference] | SEC companyfacts |
| 2009 | 2,130 (total) | ~18% | Card write-offs ~10% in the US [Reference]; still profitable | SEC companyfacts |
| 2017 | 2,646 | 14% | $2.6B one-off charge from the US tax reform (deferred tax assets) | Webull / 10-K FY2017 |
| 2020 | 3,036 | 14% | COVID: spending −18%, $5.8B of credit provisions (reserve build) [Inference from 2019→2020 revenue] | SEC companyfacts |

AmEx has not had a loss year in the data we have (2007–TTM). That is the strongest evidence for its quality as a lender.

## 3. Management and capital allocation

### 3.1 People and ownership

- **Stephen J. Squeri**, Chairman and CEO since February 2018 (CEO) / April 2018 (Chairman); at AmEx since 1985.
  Holds ~163,000 shares (~$49M) [Fact: Form 4 via Webull, Nov 2026].
- **Christophe Le Caillec**, CFO since August 2023 [Fact: 10-K FY2025 executive officers].
- Board changes: Michael Angelakis resigned 2 Dec 2026 (other business); Kathryn Mikells (ex-Diageo CFO) joined 2 Dec 2026
  [Fact: 8-Ks 2026-11-25, 2026-12-03].
- **Berkshire Hathaway** has owned AmEx since 1991 and holds ~22% [Reference]. A check on quality, not a reason to buy.

### 3.2 Honesty: guidance vs results, and conduct

- Guidance has been met or raised: 2026 EPS guidance raised in October to $18.30–$18.60 GAAP ($17.60–$17.90 adjusted); ~10%
  revenue growth on track [Fact: Q3 2026 release]. The adjusted figures strip out a one-off **gain** (GBTG stake sale) net of
  restructuring — adjustments in both directions, which is fair. [Inference]
- **Conduct is the weak point:**
  - **January 2025:** ~$230M to resolve DOJ and Federal Reserve investigations into "historical sales practices for certain
    U.S. small business customers", which "the company ended in 2021 or earlier" [Fact: 8-K 2025-01-16]. Press reports said
    sales staff misled small businesses about tax benefits and opened cards without consent [Reference: Reuters, NBC, Jan 2025].
  - **8 October 2026:** cease-and-desist orders from the **Federal Reserve** (on the holding company) and the **OCC** (on
    American Express National Bank) plus a **$350M** civil money penalty, for weaknesses in the financial-crimes (AML)
    program: risk assessment not fitted to the business, systemic breakdowns in suspicious-activity monitoring and reporting
    [Fact: 10-Q Q3 2026 Note 7 and Risk section; Reference: PYMNTS 2026-10-08 for the regulators' findings]. The company says
    "we know there is more work to do". The orders stay open until regulators decide the fixes are done. If AmEx fails them, it
    "could be required to ... comply with material regulatory restrictions" [Fact: 10-Q].
  - **Pending suits:** merchant class actions against anti-steering rules (Pizza Hazel, 5-Star General Store), Kabbage
    bankruptcy estate claim up to $746M, an ERISA suit over the employee 401(k) plan (May 2026). Reasonably possible losses
    above reserves: $0–$150M [Fact: 10-Q Q3 2026 Note 7].
- **Our reading [Inference]:** none of this is fraud against shareholders, and the money is small (the two fines ≈ 5% of one
  year's profit). But two enforcement actions in two years, one about how customers were sold to and one about controls,
  are exactly the "company with issues" pattern Murphy wants to avoid, and the banks rule treats an open AML order as an
  automatic Too hard.

### 3.3 Capital allocation 2016–TTM (USD m, common shareholders) [Fact: SEC companyfacts, Webull cash flow]

| | 2016–2020 | 2021–9M 2026 (5¾ years) |
|---|---|---|
| Net income | 24,352 | 53,951 |
| Dividends | 6,277 | 10,626 |
| Net buybacks | 15,774 | 32,156 |
| Kept in the business | 2,301 (9%) | 11,169 (21%) |
| Shares outstanding (end) | 904M → 805M | 805M → 671M (−17%) |

Buybacks were done at 11–24× earnings (P/E at year ends: 2018 10.8×, 2019 14.2×, 2022 14.3×, 2024 20.7×, 2025 23.8×) [Inference
from Webull monthly prices, which are dividend-adjusted and understate older prices slightly]. Buying back at 24× in 2025 was
less good value than at 11× in 2018; 2026 buybacks (~$5.8B in 9M at ~$300–$350) were at ~18–20×. AmEx has made no big
acquisitions; it sold its GBTG travel stake in 2026 for a $982M pre-tax gain [Fact: 10-Q Q3 2026].

### 3.4 Pay, SBC, insiders

- CEO pay **$46.2M** in 2025, CEO pay ratio **814:1** [Fact: DEF 14A 2026, Pay Ratio]. High even for a large bank; a minor
  flag. All named executives meet stock ownership guidelines [Fact: DEF 14A].
- Stock-based pay $551M in 2025 = 0.8% of revenue; share count falls ~2–3% a year net [Fact: SEC companyfacts].
- Insiders: only sales of vested awards (e.g. Feb 2026 at ~$350, Nov 2026 at ~$328); one director (Quarles) bought 742 shares
  in May 2026 [Fact: Form 4 via Webull]. No signal either way.

## 4. Financials and quality

### 4.1 Summary (USD m, common shareholders; from `valuation.md` and SEC data)

| Year | Revenue net of interest | Net income | Equity at start | ROE on start equity | Diluted EPS | DPS |
|---|---|---|---|---|---|---|
| 2016 | 35,438 | 5,252 | 19,089 | 27.5% | 5.62 | 1.22 |
| 2017 | 36,878 | 2,646 | 18,917 | 14.0% | 2.99 | 1.34 |
| 2018 | 40,338 | 6,787 | 16,677 | 40.7% | 7.91 | 1.48 |
| 2019 | 43,556 | 6,631 | 20,706 | 32.0% | 7.99 | 1.64 |
| 2020 | 36,087 | 3,036 | 21,487 | 14.1% | 3.77 | 1.72 |
| 2021 | 42,380 | 7,917 | 21,400 | 37.0% | 10.02 | 1.72 |
| 2022 | 52,862 | 7,400 | 20,593 | 35.9% | 9.85 | 2.08 |
| 2023 | 60,515 | 8,252 | 23,127 | 35.7% | 11.21 | 2.40 |
| 2024 | 65,949 | 9,995 | 26,473 | 37.8% | 14.01 | 2.80 |
| 2025 | 72,229 | 10,701 | 28,680 | 37.3% | 15.38 | 3.28 |
| TTM Q3 2026 | 77,586 | 12,115 | 31,890 | 38.0% | 17.75 | 3.67 |

ROE 5-year average **37%**; 10-year average 32%. The company reports ROE on *average* equity of 35% for 9M 2026 (43% in Q3 with
the GBTG gain) [Fact: Q3 2026 supplement]; our start-of-year ROE is a bit higher because equity grows during the year.
TTM equity start = 31 Dec 2025 (tool rule), a small mismatch with a 12-month window ending September. Adjusted for the GBTG gain
(~$0.5B after restructuring), TTM ROE ≈ 36%.

### 4.2 Retained earnings test (Buffett: does each $1 kept earn ≥ $0.20 a year?)

Two ways, as in the payments study:

| Window | Company basis: ΔNI ÷ Σ(NI − dividends − net buybacks) | Per share: ΔEPS ÷ Σ(EPS − DPS) |
|---|---|---|
| 2015 → 2025 | 69% (kept 13% of profit) | 16% (2017 tax charge added back) |
| 2018 → TTM | 37% | 16% |
| 2019 → TTM | 52% | 17% |
| **2021 → TTM (5 years)** | **46%** ✅ | **16%** ❌ |
| 2020 → TTM (COVID start) | 93% | 28% |

**What this means [Inference]:** the money AmEx actually keeps in the business (to fund new card balances) earns very well —
about 45–70 cents a year per dollar. The per-share figure is low because it counts buybacks as "retained": AmEx spent
$32B on buybacks since 2021 at 15–24× earnings, which earns only ~4–7% a year per dollar. The payments study's 30% per share
came from starting in the 2020 COVID trough (EPS $3.77), which flatters it; from any normal year the per-share figure is
15–17%. So: **the business passes; the buyback policy at today's prices is mediocre.** For an owner, it would be better if AmEx
bought back hard when the stock is cheap (2018: 11× earnings) and less at 24× (2025).

### 4.3 Earnings quality, one-offs

- Cash from operations exceeded net income every year 2016–2025 (CFO/NI 1.9 over 5 years) [Fact: Webull cash flow], but for a
  lender this mostly reflects deposits and balances moving, so it proves little [Inference].
- One-offs: 2017 tax reform −$2.6B; 2018 +$0.5B tax items; 2024 Accertify sale gain; Q3 2026 GBTG gain +$982M pre-tax, $400M
  legal reserve build (incl. the OCC fine), restructuring (~5% job cuts, $336M [Reference: Motley Fool 2026-12-08]); Q3 2026
  tax rate 18.1% from discrete benefits [Fact: 10-Q Q3 2026, Q3 release].
- Reserves: credit reserve $5.6B = 2.5% of card balances at 30 Sep 2026 (2.9% a year earlier); Q3 2026 had a **reserve
  release**. Annual write-offs run ~$4.8B. Reserves cover ~14 months of write-offs at today's pace, but a recession would
  require a build of several billion [Inference].

### 4.4 Balance sheet and the three bank gates (`methodology/06_banks.md`)

Balance sheet, 30 Sep 2026 [Fact: Q3 2026 supplement, Webull]: total assets $310B; card balances and other loans $233B; cash
and investments ~$48B; deposits ~$155B; long-term debt $58.5B; total equity $35.8B (common $34.2B); CET1 10.9%, Tier 1
leverage 10.3%.

**Gate 1 — disqualify at once:**

| Test | Finding | Result |
|---|---|---|
| Loan growth far above peers 3+ years | Card balances grew ~16% a year 2021–2025 from a COVID-depressed base, ~8% now; credit metrics stayed best in class | ⚠️ watch, not a fail |
| Uninsured deposits + unrealised securities losses | Uninsured deposits 8.5%; securities small, unrealised loss ~$57M | ✅ |
| **Open regulatory enforcement on AML / sales practices** | **Fed and OCC cease-and-desist orders on AML, 8 Oct 2026, still open; $350M fine. Sales-practices settlement Jan 2025 (closed).** | ❌ **fails** |
| Earnings propped up by reserve releases while problems rise | Q3 2026 had a release, but write-offs and delinquencies are flat to lower | ✅ |

**Gate 2 — quality vs peers:** ROE 37% (peers ~10–20%) ✅; ROA ~3.9% (NI $12.1B / ~$305B average assets) ✅; cost of deposits
higher than big banks (online savings, no branches) ⚠️; write-offs lowest among card lenders ✅; CET1 10.9% vs 7.0% required ✅;
retained test 46% company basis ✅.

**Gate 3 — Buffett's 1990 Wells Fargo stress test:** card balances and loans $233B × 10% in trouble × 30% lost = **$7.0B** of
losses. Pre-provision profit TTM ≈ $20.2B (pretax $15.5B + provisions $4.7B; ~$19.2B without the GBTG gain) [Inference from Q3
2026 supplement and Webull]. One year of pre-provision profit absorbs the loss and leaves ~$12B before tax. ✅ **Passes easily.**
Real history agrees: profitable in 2009 and 2020.

## 5. Invert: what makes this investment fail?

1. **Regulators restrict the business** if the AML fixes fall short (growth limits, like Wells Fargo's asset cap). Probability
   low but the damage would be large. [Inference]
2. **A 10% interest-rate cap** on credit cards. Net interest income is 24% of revenue; most of it is earned above 10% APR. A
   cap would cut profit by perhaps a quarter and shrink lending to riskier customers [Guess]. Status: bills pending in
   committee since early 2025; President Trump called for a cap in January 2026; no law or executive order [Reference:
   congress.gov, advorahq 2026-09-24]. AmEx is hurt less than Capital One or Synchrony.
3. **Premium card war:** banks keep raising rewards; AmEx's customer engagement costs (rewards, partner payments, lounges)
   already eat ~44% of revenue and grew faster than revenue in 2026 (services +44% in 9M). Margins could get squeezed.
4. **Delta leaves** in 2029 or demands much more (13% of spending, 21% of loans).
5. **Merchant antitrust suits** force AmEx to allow steering customers to cheaper cards, cutting the merchant fee.
6. **A deep recession:** write-offs could rise from 2% to 6–10% (2009 level) [Reference]; one or two poor years, not a threat
   to survival (gate 3).
7. **Overpaying:** at 5.85× book, the price assumes ROE stays ~35% and growth ~9%.

### Red flags checked (`methodology/04_red_flags.md`)

- Regulatory enforcement: **yes** — open AML orders (2026) and sales-practices settlement (2025). ❌
- Dilution: no (shares −17% in 5 years). ✅
- Accounting: no restatements found; one-offs disclosed and adjusted both ways. ✅
- Related parties: board members' companies are ordinary merchant/partner relationships (disclosed in 8-Ks). ✅
- Leverage: 9× assets/equity, normal for a bank, funded mostly by insured deposits. ✅
- CEO pay: very high ($46M). ⚠️

### Pabrai checklist (short)

- Simple business I understand? Yes, more complex than Visa (credit, funding, regulation).
- Durable moat? Yes (brand + premium customers + closed loop).
- Management honest and able? Able yes; compliance culture has failed twice → doubt.
- Big discount to intrinsic value? No (price ~4% above our intrinsic value).
- Few things to be right about? Credit, regulation, competition — more than for Visa.

## 6. Valuation

**Method:** AmEx is a lender, so we value it on book value and ROE (`type: financial`, methodology 03 §6), not EV/owner
earnings. The repo's one-stage formula P/B = (ROE − g) ÷ (r − g) assumes growth falls to 3% at once, which is wrong for a
company that grew EPS 12% a year for a decade. So this deep dive added an optional **two-stage earnings model** to
`tools/valuation.py` (same shape as the Visa/Mastercard DCF): normalised EPS grows at `growth_1_5` for 5 years, the average of
that and 3% for 5 more, then 3% forever; each year AmEx keeps only what growth needs (growth ÷ ROE) and pays out the rest;
discount rate 10%. The one-stage value is shown as a cross-check.

| Input | Value | Why |
|---|---|---|
| Book value per share | $50.99 | Common equity $34,213M / 671M shares, 30 Sep 2026 [Fact] |
| Normalised EPS | $16.50 | Adjusted TTM $17.02 less ~3% because credit is near its best and Q3 had a reserve release [Inference] |
| Sustainable ROE | 30% | 36–38% in good years, 14% in bad ones, 10-year average 32%; trimmed for rate-cap and competition risk [Guess] |
| Growth years 1–5 / 6–10 / after | 9% / 6% / 3% | EPS +11.8%/yr and revenue +8.2%/yr over 10 years; company aims for ~10% revenue growth [Guess] |
| Discount rate | 10% | Repo default |
| Retention (for the 20% test) | 20% | Kept 19–21% of profit 2021–TTM [Fact] |
| Exit P/B after 5 years | 4.5× | AmEx's year-end P/B 2016–2026 ran 3.1–7.9×, median ~4.5×; 4.5× ≈ 13× year-5 earnings [Guess] |
| Margin of safety | 35% | Default 30% + 5 points for credit, open orders, rate-cap bill [Guess] |

**Result** (`valuation.md`):

| Item | Value |
|---|---|
| Price (close 2026-12-17) | $298.17 → P/B 5.85×, 17.5× adjusted TTM EPS |
| Intrinsic value (two-stage) | **$286** (fair P/B 5.6×) |
| Cross-check: one-stage P/B 3.86× | $197 |
| After 35% margin of safety | $186 |
| Highest price for 20% a year (5 years, exit P/B 4.5×) | **$164** |
| **Buy price** | **$164** (price is 82% above it) |
| Expected return at today's price | ~5% a year |

**Range by assumption [Inference, from the model]:** EPS $16–17 and growth 8–12% with ROE 30–33% give intrinsic $265–$346;
the one-stage view gives $175–$240. The 20%-return price is $143–$186 for exit P/B 4.1–4.9× and ROE 26–34%. Either way the
20% target binds, as for Visa and Mastercard.

**Relative check:** P/E 17.5× vs its own 10-year range of ~11–24× (median ~15×) and vs V/MA at ~34×; P/B 5.85× vs a 3.1–7.9×
range. The stock fell ~22% from its January high ($383) on job cuts, the AML fine, slowing fee growth as the Platinum price rise
laps, the rate-cap talk and weakness in card lenders (Capital One, Synchrony −20%+ in 2026) [Reference: Motley Fool
2026-12-08]. Cheaper than a year ago, not cheap.

## 7. Decision and what would change it

- **Decision: Watch, buy price $164** (Murphy's choice 2026-12-17, overriding bank gate 1, which would say Too hard while
  the October 2026 AML orders are open).
- **Before any buy:** check that the orders have not grown into growth limits or new penalties (8-Ks, 10-K legal note), and
  refresh the numbers. Move to Too hard if regulators restrict the business or a new enforcement action appears.
- **What would make it worse:** a growth restriction from regulators; a 10% rate cap becoming law; Delta not renewing in 2029;
  write-offs rising above 3% while the reserve ratio falls.
- **What would make it better:** buybacks shifting to times when the stock is cheap; customer engagement costs growing slower
  than revenue; the merchant steering suits dismissed.

## Sources read

- AXP 10-K FY2025 (filed 2026-02-06): Item 1, Supervision and Regulation, Risk Factors, MD&A tables 1, 5, 17, deposits note.
- AXP 10-Q Q3 2026 (filed 2026-10-23): legal proceedings (Note 7), other expenses, taxes, AML section, equity statement.
- Q3 2026 earnings release and statistical supplement (8-K 2026-10-23, exhibits 99.1, 99.2).
- 8-Ks: 2025-01-16 (sales-practices settlement), 2026-08-12 (Series E preferred, Series D redemption), 2026-11-25 and
  2026-12-03 (board), 2026-12-15 (November credit statistics).
- DEF 14A 2026 (filed 2026-03-25): pay ratio, ownership guidelines.
- SEC EDGAR companyfacts (CIK 4962): net income, equity, dividends, buybacks, EPS, DPS, revenue 2007–2025.
- Webull: income statements, balance sheets, cash flows (annual 2016–2025, quarterly 2025–Q3 2026), monthly prices, insider
  transactions, snapshot 2026-12-17.
- [Reference] PYMNTS 2026-10-08 (AML orders); Motley Fool 2026-12-08 (2026 share price drop); Payments Dive 2026-12-10 (Squeri
  on rate cap); advorahq.com 2026-09-24 and congress.gov (S.381 / H.R.1944 status); Reuters/NBC January 2025 (sales practices).
