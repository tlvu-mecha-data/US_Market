# UFPI — UFP Industries, Inc.

> **Current buy price: $51.39** (2026-12-29: fair value $73.42 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | building_construction (treated lumber and decking, pallets and crates, trusses and wall panels) |
| Exchange | Nasdaq |
| Updated | 2026-12-24 (full 10-year deep dive from the annual reports; replaces the lean study of 22 December) |
| Status | **Watch: wait** |
| Intrinsic value (USD/share) | **$73.42** base case (range $48.08 bear – $99.38 bull, section 6) |
| Old buy price, before 2026-12-29 (USD/share) | **$43.09** (was $60.61). Price on 2026-12-24: $71.84, 67% above |
| Expected return at $71.84 | about 5% a year base; −10% bear; 14% bull |
| Risk / margin of safety | Medium / 30% |
| ROE on start-of-year equity | 9.1% in FY2025, about 7% on the last 12 months; 14.5% average FY2016–25 without 2021–23 |
| $ earned per $1 retained | **$0.11** FY2016–25 ❌ (kept $1,956M, yearly profit rose from $81M to $295M); $0.08 to the last 12 months |

> Plain-English Claude Doc: https://claude.ai/artifact/8yWmNJXjZPguzeisdndxxy (updated Dec 25, 2026 with the full study)

> Labels: **[Fact]** company filing or release · **[Inference]** our reasoning · **[Reference]** third party, not verified · **[Guess]** an
> assumption we chose. Money in USD millions. Fiscal years end in late December. "TTM" = 12 months to 26 Sep 2026. The sums are in `data/ten_year.py`, the cases in `data/cases.py`.

## 0. Thesis summary

- **How it makes money:** it buys about 6.5% of North America's softwood lumber, then treats, cuts and assembles it into decking and fence boards for Home Depot and
  Lowe's, pallets and crates for factories, and trusses and wall panels for home builders. It adds a fixed amount per piece on top of the lumber cost, or quotes a fixed price.
- **What is good:** $677M of cash against $234M of debt; a profit every year, even 2008–2011; the largest US treater of wood by far; pay tied to return on investment.
- **What is bad:** since 2019 it has put about **$1.4 billion** into bought companies and extra plants. Units without purchases are **7% below 2019**, and operating profit
  for each unit sold is back where it was in 2019, before inflation.
- **What the old study got wrong:** it took $450M as normal operating profit (7% of sales). That average includes the 2021–23 lumber boom. Without it the average is 5.5%, or about **$350M**. It also left out money spent buying companies.
- **Decision:** a sound, honest company, easy to understand, at a price near its value. That is not a 20%-a-year price. **Wait for $43.09.**

### What changed from the 22 December study

| Step | Before | Now | Buy price after the step | Why |
|---|---|---|---|---|
| Owner earnings | $340M | **$270M** | $49.33 | Normal operating profit $350M, not $450M (section 6.1) |
| Growth, years 1–5 | 4% | **3%** | $47.51 | Units without purchases have not grown since 2017 |
| Exit multiple | 12x | **11x** | $45.31 | Fair for 3% growth with 75% paid out at a 10% cost of capital |
| Left for owners | 90% | **75%** | $42.93 | About $68M a year goes to buying companies; the old study left it out |
| Cash kept in the business | $100M | **$155M** | $41.93 | 2% of sales plus $27M for Apache Products |
| Half of Dempsey (a joint venture) | $0 | **$51M** | $42.85 | Its profit is outside operating profit |
| Shares | 55.0M | **54.7M** | **$43.09** | 54.6M outstanding, staff shares included |

The margin of safety went from 35% to 30%, but the 20%-a-year rule sets the price either way.

## 1. How the business makes money

### 1.1 The parts [Fact: 10-K FY2025 segment note; Q3 2026 release; TTM is our sum]

| | Sales FY2025 | Operating profit 2019 | 2022 | 2024 | 2025 | **TTM** | Margin 2019 | Margin TTM |
|---|---|---|---|---|---|---|---|---|
| **Retail** (treated lumber, decking, siding) | 2,434 | 62 | 150 | 179 | 115 | **110** | 4.1% | 4.5% |
| **Packaging** (pallets, crates) | 1,604 | 83 | 335 | 103 | 88 | **55** | 7.6% | 3.3% |
| **Construction** (trusses, panels, concrete forms) | 2,004 | 82 | 397 | 176 | 119 | **93** | 5.0% | 4.7% |
| International and in-house insurer | 272 | 19 | 59 | 21 | 17 | **20** | | |
| Head office | 8 | −1 | 9 | 13 | 24 | **19** | | |
| **Total** | **6,320** | **245** | **950** | **492** | **364** | **297** | **5.5%** | **4.6%** |

- **Packaging is the disappointment.** It bought PalletOne for $259M in December 2020 and two more pallet makers for $68M in 2026. It earns **a third less than in 2019** on 56% more sales.
- **Site-built housing swung most.** Gross profit there fell $77M in 2024 alone, mainly on apartment projects and price competition [Fact: 10-K FY2024].

### 1.2 Ten years [Fact: 10-Ks FY2016–FY2025]

| Year | Lumber price ($ per 1,000 board feet) | Sales | Units sold | Operating profit | Margin | Net income | ROE (start equity) | EPS |
|---|---|---|---|---|---|---|---|---|
| 2015 | 331 | 2,887 | +11.5% | 135 | 4.7% | 81 | 11.5% | 1.33 |
| 2016 (53 weeks) | 344 | 3,240 | +11.2% | 164 | 5.1% | 101 | 13.2% | 1.65 |
| 2017 | 412 | 3,941 | +14.9% | 181 | 4.6% | 120 | 13.9% | 1.94 |
| 2018 | 462 | 4,489 | +6.0% | 207 | 4.6% | 149 | 15.3% | 2.40 |
| 2019 | 355 | 4,416 | +6.3% | 245 | 5.5% | 180 | 16.5% | 2.91 |
| 2020 | 552 | 5,154 | +6.0% | 346 | 6.7% | 247 | 19.6% | 4.00 |
| **2021** | **844** | 8,636 | +28.0% | **738** | 8.5% | 536 | 37% | 8.59 |
| **2022** (53 weeks) | **795** | 9,627 | +2.0% | **950** | 9.9% | 693 | 35% | ~10.97 |
| **2023** | 410 | 7,218 | −9.0% | **647** | 9.0% | 514 | 20% | ~8.07 |
| 2024 | 400 | 6,652 | −1.0% | 492 | 7.4% | 415 | 13.8% | ~6.77 |
| 2025 | 425 | 6,320 | −3.0% | 364 | 5.8% | 295 | 9.1% | 5.00 |
| TTM | | 6,407 | | 297 | 4.6% | 232 | ~7% | 4.12 |

(EPS marked ~ is from Webull.)

**What the table says:**

1. **Sales grew 2.2 times in ten years: about 74% more units and 26% higher prices and mix.** Most of the units were bought. From 2018 to 2025, units without purchases
   were flat (+1% in all); from 2019 to 2025 they fell 7% [Inference from company tables].
2. **The boom was in profit per unit, not in units.** With 2019 = 100, operating profit per unit went 280 (2022), 161 (2024), 123 (2025), **99 now**. Prices in the whole economy rose roughly a quarter
   in that time [Reference], so in real money each unit earns less than in 2019.
3. **The slide has not stopped.** Q3 2026 operating profit was $70M, down 22%, although sales rose 11%.

### 1.3 How lumber prices reach profit [Fact: 10-K FY2025; examples from several years]

- Lumber was 41.6% of sales in 2025. The company sells two ways:
  - **Market price plus a fixed dollar amount** (treated lumber, about 21% of sales, and other basic goods). The dollar profit should stay the same; only the percentage moves. The company's example: lumber from $300 to $400
    cuts gross margin from 12.5% to 10.0% with the same $50 profit.
  - **Fixed quotes** (trusses, crates, decking). Rising lumber hurts until prices are changed, falling lumber helps. In 2015 falling lumber gave it $17–20M extra.
- **Old stock is the risk.** Treated lumber is bought weeks before it is sold at the day's price. When prices dropped in June–October 2021, the treated-lumber unit's gross profit fell $26M in the biggest boom year ever; it recovered $29M in 2023. It
  happened again in Q3 2026. Stock on hand is $748M; about 13% of purchases come on consignment, where the supplier carries the risk.
- **What this means:** the lumber price itself is mostly passed on. The 2021–22 profits came from shortage, when customers paid anything for supply. That is why we leave those years out [Inference].

### 1.4 Freight: the new problem in 2026 [Fact: Q3 2026 release; Reference: Q3 call]

Truck costs rose $56M in nine months, of which only about $7M was passed on. Management expects a $65M net cost for 2026, calls it "a structural change", and wants to win it back through
prices. That is about a fifth of a normal year's operating profit. We assume part of it comes back [Guess].

### 1.5 Customers

- **Home Depot was 17% of sales and Lowe's 11% in 2025: 28% together.** Lowe's was 4% in 2019–20 and jumped to 10% in 2021. Home Depot went 19%, 24%, 16%, 15%, 17% in 2019–23. If all of it sits in Retail, the two are
  about **three quarters of that segment** [Inference].
- They can move volume between suppliers every season. Big-box units fell about 7% in 2025; management blames missing storm demand and weak remodeling, and says it lost no share [Reference: Q4 2025 call].

## 2. Industry and competitive position

### 2.1 Market shares, the company's own estimates [Fact: 10-K FY2024 and FY2025]

| Product | Share of the US market |
|---|---|
| Residential treated wood | ~28%, no rival close |
| Wood fencing | ~17% |
| Trusses for factory-built homes | ~35% (45% in the FY2021 report) |
| Site-built trusses and panels | ~12% |
| New machine-built pallets | 8–10% |
| **Composite decking and railing** | **6–8%** |

### 2.2 Its own decking brand (Deckorators) against the leader

| | Deckorators | Trex |
|---|---|---|
| Sales | ~$245M of decking and railing in 2025 | $1,296–1,306M guided for 2026 |
| Growth | Decking +20% in 2025, +69% in Q3 2026 (44 points of the plastic-wood part from a purchase) | +26% in Q3 2026, +11% in nine months |
| Profit | Gross profit **fell** $9M in 2025 | ~28% EBITDA margin in nine months of 2026, down from ~31% |

[Reference: UFP Q4 2025 and Q3 2026 calls; Fact: 10-K FY2025, Trex Q3 2026 release; margins are our sums.]

- Its mineral-based board (Surestone) sells faster than it can be made: sales +45% in nine months, orders waiting $18M.
- It has cost a lot first: $129M of capital spending in Retail in 2025, $20M more advertising in 2025, a $30M program in 2026, and $55M for MoistureShield in April 2026.
- **Retail profit has not moved yet:** $95M in nine months against $100M a year before. The $100M growth target for 2026 is now about $85M. Management wants to double its share in five years and expects +$50M in 2027 [Reference: calls].
- **What it could be worth:** if decking adds $200M of sales at a 15% margin, that is $30M a year, or about $3 on the buy price [Guess]. Good, but not enough to change the answer.

### 2.3 The market now

Single-family home starts in November 2026 ran at 786,000 a year, down 15% and the lowest since 2020; permits fell 18% [Reference: NAHB, December 2026]. The company's own report stops at 26 September. Management sees "limited visibility"
for 2027 [Reference: Q3 call].

### 2.4 What happened last time [Fact: 10-K FY2010 and FY2015]

| Year | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 |
|---|---|---|---|---|---|---|
| Sales | 2,665 | 2,513 | 2,232 | 1,673 | 1,891 | 1,822 |
| Net income | 70 | 21 | **4** | 24 | 17 | 5 |

Sales fell 37% and profit fell 94%, but it never lost money in a year, and debt went down from $206M to $54M as stock turned into cash. A strong sign of survival, and a warning about how thin the margin is.

### 2.5 Is there a moat?

A small one in treated lumber: many plants close to stores, heavy goods that cost a lot to ship, and scale in buying. In pallets and trusses there is little; prices fell as soon as demand did. Return on equity of 13–16% before the boom says "good operator", not "wide moat" [Inference].

## 3. Management

- **CEO:** Will Schwartz since 29 December 2024. Matt Missad, CEO from 2011 to 2024, is executive chairman. CFO Mike Cole has held the job since 2000 [Fact: 10-K FY2025, 2026 proxy].
- **Pay:** the CEO got $3.7M for 2025 (70 times the median worker), the chairman $2.2M, down from $5.9M. Bonuses depend on operating profit and on **return on investment**: 14.15% in 2025 against a 6% threshold.
  Cash bonuses stop at twice the salary; the rest is paid in stock that vests after five years [Fact: proxy]. This is one of the better pay plans we have read. The low threshold is its weak spot.
- **Ownership:** directors and officers hold 2.45%. Missad has 473,800 shares, worth $34M; Schwartz 98,758, worth $7M [Fact: proxy].
- **Trades:** no large open-market purchase in the last 20 months, only small plan purchases, while the stock fell from about $110 to $72. One director sold about 1,100 shares at $80 in November [Fact: Form 4 list on Webull].
- **Related parties:** $3.9M paid in 2025 to a trucking company run by a director, Ben McLean; approved by the audit committee [Fact: proxy]. Small.
- **No red flag found** in accounting, lawsuits (none expected to be material) or the auditor (Deloitte since 2014).

## 4. Where the money went

### 4.1 Ten years of cash, FY2016–FY2025 [Fact: cash flow statements; sums are ours]

| | $M | Note |
|---|---|---|
| Cash from operations | 4,604 | 142% of net income ($3,248M) |
| Stock pay (a real cost) | −168 | |
| Capital spending, less assets sold | −1,273 | depreciation was 821 |
| Paid to minority owners | −55 | |
| **Free cash flow after stock pay** | **3,108** | 311 a year; **196 a year without 2021–23** |
| Buying companies | −1,149 | 115 a year; 75 without 2021 |
| Dividends | −445 | |
| Buybacks | −846 | including shares kept back for staff taxes |
| Left over: debt and cash | +668 | |

**True owner cash after buying companies: $196M a year in ten years, $133M without the boom, $296M in 2024–25** (when profit was above normal and interest on cash added about $33M a year after tax).

### 4.2 What did the growth money earn?

From 2020 to September 2026 it spent **$944M on companies** and **$490M on plants beyond depreciation**: $1,435M together.

| Compared with 2019 ($245M operating profit) | Gain | Per $1 spent, before tax |
|---|---|---|
| TTM ($297M) | +$52M | **$0.04** ❌ |
| FY2025 ($364M) | +$119M | **$0.08** ❌ |
| Our normal year ($350M) | +$105M | **$0.07** ❌ |

Our rule asks for $0.20.

- **The big year was 2021:** $476M for nine companies with $1.2 billion of sales. They added $50.5M of operating profit, about 11 cents on the dollar, in the best market ever. PalletOne ($259M, $698M of sales) and Spartanburg Forest Products ($153M) were the large ones.
- **The 2026 purchases lose money so far.** MoistureShield $55M, John Rock $48M and Berry Pallets $20M, with two small 2025 deals, added $78M of sales and an **operating loss of $7.8M** in nine months [Fact: 10-Q Q3 2026, Note F]. Start-up costs explain
  part of it [Inference].
- **In fairness:** the end point is a weak market with a freight shock, and new decking plants are not full. But seven years and $1.4 billion later, the burden of proof is on the spending.

### 4.3 Dividends and buybacks

- **Dividend:** $0.36 a quarter, 2.0% at $71.84. Up from $0.29 a share in 2016 to $1.40 in 2025. Costs about $79M; well covered.
- **Buybacks:** shares fell from 61.4M (2019) to 54.6M, −11%.

| | Paid | Average price |
|---|---|---|
| 2017–2020 | $67M | $32 |
| 2022–2023 | $178M | $80 |
| 2024 | $160M | $114 |
| 2025 | $443M | $98 |
| 2026, nine months | $183M | $84 |

- **They bought most when the price was high.** The $964M spent since 2022 cost about $94 a share, 30% above today. At $72 a buyback is likely worth more than another pallet company [Inference]. About $198M is still approved, to 30 April 2027.
- **A good sign:** 2026 capital spending was planned at $300–325M and has been cut to $150–175M.

## 5. Financial strength

| 26 Sep 2026 | $M |
|---|---|
| Cash | 677 (914 in December 2025, 1,172 in December 2024) |
| Debt | 234, credit line of $750M unused |
| Leases still to pay | 177; the rent is already a cost in profit |
| Stock and unpaid customer bills | 748 + 685 |
| Securities held by the in-house insurer | 99, not counted as spare |
| Equity | 3,036, of which goodwill and brands 477 |

- **Strong.** It can live through a 2008. Tangible book value is about $47 a share.
- **Cash is falling:** −$237M in nine months: $123M of purchases, $181M of buybacks, $60M of dividends. About $100M should come back in Q4 as seasonal stock is sold; it is needed again each spring, so we do not count it as spare.
- **Cash cycle:** 63 days in 2025 and 60 in 2024 on today's way of counting. Every $100M of sales growth ties up about $17M [Inference].
- Orders already placed for plants: $159M.

## 6. Valuation

### 6.1 What a normal year earns [Inference]

| Way of looking at it | Operating profit |
|---|---|
| Average margin 2016–20, 2024, 2025 and TTM (5.5%) on today's $6.4B of sales | $355M |
| 2025 actual, before most of the freight shock | $364M |
| Last 12 months | $297M |
| Old study: average including 2021–23 (7%) | $450M |
| **We use** | **$350M** |

| Owner earnings | $M |
|---|---|
| Operating profit 350, after 24.5% tax | 264 |
| Plus depreciation and amortization | +171 |
| Less capital spending, middle of the 2026 plan | −163 |
| **Owner earnings, rounded** | **270** |

- Interest on the cash is left out, because the cash itself is counted in the price.
- $350M needs profit to rise 18% from the last 12 months. That gives credit for some freight recovery and fuller decking plants.
- **Management says only about $75M of the spending is upkeep.** We do not use that: 2018–25 spending ran $546M above depreciation and units without purchases did not grow, so much of the "growth" money only kept the business in place.
- **Cross-check:** $270M less $68M of purchases is $202M a year. The real figure for 2024–25, without interest income and at a $350M profit, works out at about the same.
- Normal EPS is about $5.00, so the stock sells at 14 times normal profit and 17 times the last 12 months.

### 6.2 Result (`valuation.yaml`, `valuation.md`)

Enterprise value: $3,930M market value + $234M debt − $522M spare cash + $21M minority − $51M Dempsey = **$3,612M, 13.4 times owner earnings**.

| Case | What happens | Operating profit, growth, exit | Value | Price for 20% a year | Return at $71.84 |
|---|---|---|---|---|---|
| Bear | Housing keeps falling, freight stays | $240M, 1%, 8x | $48.08 | $25.47 | −10% |
| **Base** | Slow recovery | **$350M, 3%, 11x** | **$73.42** | **$43.09** | **5%** |
| Bull | Decking works, margin 7% | $450M, 4%, 12x | $99.38 | $58.95 | 14% |

**Buy price: the lower of** $73.42 less 30% ($51.39) **and** the 20%-a-year price ($43.09) = **$43.09**. At $60 the base return is about 10% a year, at $50 about 15%.

Even the bull case does not give 20% a year from today's price. Each $10M of normal operating profit moves the buy price by about $1.10.

## 7. How we could lose money

1. **A long housing slump.** Profit fell 94% from 2006 to 2008.
2. **Freight stays high and customers refuse to pay.** That alone is $65M a year.
3. **More pallet companies.** The cash goes into a business where rivals set the price.
4. **Home Depot or Lowe's shifts volume.** 28% of sales.
5. **A sudden drop in lumber** with $748M of stock on hand.
6. **Our own error:** if 2023–24 margins of 7–9% are the new normal, as management's 12.5% EBITDA target implies, we are too careful. The last six quarters say no.

## 8. Decision and what would change it

- **Decision: Watch, buy price $43.09. Wait.** It passes on understanding, honesty and balance sheet. It fails on ROE today, on money kept (rule 5) and on price.
- **Next date:** Q4 2026 results, second half of February 2027 [Inference from last year's 24 February].
- **Raise the buy price if:** operating margin is back above 5.5% with freight passed on, the bought companies turn profitable, and Retail profit grows with decking sales.
- **Lower it if:** units without purchases fall again, Packaging stays under 4%, or a large purchase is announced.

**Not read or not verified:** none of the annual reports was read cover to cover; the main discussion, segment and cash flow parts were read, the other notes mostly not. The discussion part of the three 2026 quarterly reports did not load, so the Q3 release and
call were used for it. Whether the Apache Products purchase closed in November was not confirmed. Company market shares are its own estimates.

## Sources read

- Annual reports FY2015 to FY2025, all opened on sec.gov (main discussion, segment tables, cash flow; for FY2015–FY2023 in exhibit 13), and FY2010 for the last housing crash. Acquisition note of FY2021.
- 10-Qs for Q1, Q2 and Q3 2026 (statements, segment, acquisition and commitments notes); 2026 proxy statement (pay, ownership, related parties).
- [Q3 2026 release](https://www.ufpinvestor.com/news-releases/news-release-details/ufp-industries-announces-third-quarter-2026-results); [Q3 2026 call, Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/10/29/ufp-industries-ufpi-q3-2026-earnings-call-transcript/);
  [Q4 2025 call, Yahoo](https://finance.yahoo.com/markets/stocks/articles/ufp-industries-ufpi-q4-2025-154936437.html); [Q2 2026 call summary, Nasdaq](https://www.nasdaq.com/articles/ufp-industries-q2-earnings-call-highlights)
- [Trex Q3 2026 release](https://www.sec.gov/Archives/edgar/data/1069878/000119312526446144/trex-ex99_1.htm); [NAHB on November starts](https://eyeonhousing.org/2026/12/single-family-starts-fall-to-six-year-low-as-affordability-challenges-persist/)
- Webull: prices, balance sheets, quarterly income, Form 4 list
