# MHO — M/I Homes, Inc.

> **Current buy price: $79.38** (2026-12-29: fair value $113.39 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | homebuilders (single-family homes in 17 US markets, with its own mortgage and title business) |
| Exchange | NYSE |
| Updated | 2026-12-25 (full 10-year deep dive from the annual reports; replaces the lean study of 21 December) |
| Status | **Watch: wait** |
| Intrinsic value (USD/share) | **$113.39** base case (range $62 weak – $193 good, section 7) |
| Old buy price, before 2026-12-29 (USD/share) | **$72.28** (was $96.61). Price on 2026-12-24: $115.21, 59% above |
| Expected return at $115.21 | about 9% a year base; −7% weak; 23% good |
| Risk / margin of safety | Medium / 30% |
| ROE on start-of-year equity | 13.7% in FY2025, about 9% on the last 12 months; 9–15% in 2016–19 before the boom |
| $ earned per $1 retained | **$0.10** to the last 12 months ❌ (kept $2.4 billion since 2015, yearly profit rose from $47M to $277M); $0.15 to FY2025 |

> Plain-English Claude Doc: https://claude.ai/artifact/BTCro18qo6m9YdFAZM2ZxY (updated Dec 25, 2026 with the full study)

> Labels: **[Fact]** company filing or release · **[Inference]** our reasoning · **[Reference]** third party, not verified · **[Guess]** an
> assumption we chose. Money in USD millions. "TTM" = 12 months to 30 Sep 2026. The sums are in `data/ten_year.py`, the cases in `data/cases.py`.

## 0. Thesis summary

- **What it is:** a well-run, family-led builder of about 8,700 homes a year at an average $460,000. Half the sales come from its cheaper "Smart Series". Its mortgage arm finances 96% of its buyers.
- **What is good:** almost no net debt (2% of capital, against about 50% in 2015), a price 11% below book value, $60–70M a year of extra profit from mortgages and title, and shares bought back at about $91 on average since 2018.
- **What is bad:** profit per home has halved, from $81,000 in 2024 to $39,000 last quarter. Help to buyers rose from $14,500 a home to $32,700. The land it has lined up costs $68,000 a lot, against $37,000 in 2019.
- **What the old study got wrong:** it took about $360M as a normal year, which leaned on the boom years, and it assumed 90% of profit could be paid out. In ten years only about 30% came out as cash; the rest went into land and houses.
- **Decision:** a sound company at a fair price, not a 20%-a-year price. **Wait for $72.28**, about 0.56 times book.

### What changed from the 21 December study

| Step | Before | Now | Buy price after the step | Why |
|---|---|---|---|---|
| Normal profit after tax, before debt interest | $345M | **$325M** | $90.69 | Built up from homes and margins, boom left out (section 7.1) |
| Share of profit left for owners | 90% | **68%** | $81.65 | Growing 3% a year ties up about a third of profit in land and houses |
| Sale after five years, times profit | 10x | **9x** | $75.74 | Its own year-end median P/E is 8.5x; 9x means about 0.85 times book |
| Land joint ventures counted as spare | $87M | **$0** | **$72.28** | It is land being developed for its own future homes; notes also at their full $700M |

## 1. How the business makes money

### 1.1 The parts [Fact: 10-K FY2025, 10-Q Q3 2026]

| Operating income | 2019 | 2022 | 2024 | 2025 | 9M 2025 | **9M 2026** |
|---|---|---|---|---|---|---|
| **North** (Columbus, Cincinnati, Indianapolis, Chicago, Minneapolis, Detroit) | 96 | 218 | 281 | 278 | 214 | **159** |
| **South** (4 Florida, 4 Texas, 2 Carolina markets, Nashville) | 115 | 452 | 451 | 250 | 228 | **132** |
| Mortgage and title | 27 | 44 | 63 | 68 | 56 | **50** |
| Head office | −52 | −76 | −89 | −90 | −66 | **−70** |
| **Total** | **187** | **638** | **706** | **507** | **432** | **271** |

- **The South did the damage in 2025, the North joined in 2026.** Southern home-building margin fell from 26.6% (2024) to 19.8% (2025) and 16.9% in Q3 2026. The North held 22.0% in 2025, then fell to 20.1%.
- The company gives no profit by city. On the Q3 call it named **Chicago, Columbus, Minneapolis, Dallas and Charlotte** as its best divisions, and called Florida's west coast (Tampa, Sarasota, Fort Myers) challenged [Reference: Q3 call].

### 1.2 Eleven years [Fact: 10-Ks FY2015–FY2025; TTM and per-home sums are ours]

| Year | Homes | Revenue | Home-building margin | Operating margin | Pre-tax profit per home | Net income | ROE (start equity) | EPS | Book/share |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 3,883 | 1,418 | 19.1% | 7.9% | $22,400 | 52 | | 1.68 | 22.25 |
| 2016 | 4,482 | 1,691 | 17.6% | 6.4% | $20,500 | 57 | 9.4% | 1.84 | 24.56 |
| 2017 | 5,089 | 1,962 | 18.1% | 7.1% | $23,600 | 72 | 10.9% | 2.26 | 26.83 |
| 2018 | 5,778 | 2,286 | 17.6% | 7.1% | $24,500 | 108 | 14.4% | 3.70 | 31.08 |
| 2019 | 6,296 | 2,500 | 17.9% | 7.5% | $26,400 | 128 | 14.9% | 4.48 | 35.35 |
| 2020 | 7,709 | 3,046 | 20.0% | 10.5% | $40,200 | 240 | 23.9% | 8.23 | 43.68 |
| **2021** | 8,638 | 3,746 | 22.1% | 13.8% | $58,900 | 397 | 31.5% | 13.28 | 56.99 |
| **2022** | 8,366 | 4,131 | 23.6% | 15.4% | $75,900 | 491 | 30.2% | 17.24 | 75.46 |
| **2023** | 8,112 | 4,034 | 23.5% | 14.6% | $74,900 | 465 | 22.5% | 16.21 | 90.66 |
| **2024** | 9,055 | 4,505 | 24.7% | 15.7% | $81,000 | 564 | 22.4% | 19.71 | 108.62 |
| 2025 | 8,921 | 4,418 | 20.8% | 11.5% | $59,000 | 403 | 13.7% | 14.74 | 122.90 |
| TTM | 8,662 | 4,207 | 18.3% | 8.2% | $41,700 | 277 | ~9% | 10.52 | 129.94 |

Margins are after write-offs. We leave out 2024 too, not only 2021–23, because its margin was the highest of all: homes on land bought years earlier were sold at boom prices [Inference].

**What the table says:**

1. **The growth is real.** Homes sold rose 2.3 times in ten years, almost all of it by opening its own communities. It bought only two small builders: Hans Hagen (Minneapolis, 2015, $24M) and Pinnacle (Detroit, 2018, $101M).
2. **The jump in profit was the boom.** Without 2021–24 the operating margin averages 8.3%. The last 12 months are at 8.2%: **we are already back to the old normal**, and still falling (7.7% in Q3).

### 1.3 Help to buyers [Fact: 10-K FY2025, 10-Q Q3 2026; per home is our sum]

| | 2024 | 2025 | 9M 2026 | **Q3 2026** |
|---|---|---|---|---|
| Incentives and closing costs taken off revenue | $131M | $200M | $189M | **$73M** |
| Per home | $14,500 | $22,400 | $29,700 | **$32,700** |

- Most of it is **paying lenders to cut the buyer's mortgage rate**. That cost alone rose $53M in 2025 and another $59M in nine months of 2026.
- The company puts no figure on incentives in the FY2022–FY2024 reports, so the years before 2024 can't be compared.

### 1.4 The mortgage business [Fact]

- Pre-tax $56M in 2025 (after $12.5M of interest on its loan lines), $42M in nine months of 2026 against $47M. That is **15% of all profit now**, against 14% in 2019.
- It finances 96% of its own buyers (82% in 2019). It sells the loans, so little credit risk stays.
- Part of this profit is paid for by the home business, whose rate cuts bring the buyers in [Inference]. It would shrink with home sales.

## 2. Orders, cancellations and unsold homes

| | 2019 | 2021 | 2022 | 2024 | 2025 | 9M 2026 |
|---|---|---|---|---|---|---|
| New contracts | 6,773 | 9,084 | 6,668 | 8,584 | 8,199 | 6,598 (+5%) |
| Cancelled | 13.0% | 7.8% | 14.3% | 10.3% | 11.2% | 9.6% (Q3: 12.3%) |
| Homes ordered, not delivered | 2,671 | 4,835 | 3,137 | 2,531 | 1,809 | 2,046 |
| Unsold homes being built or finished | 1,459 | 1,266 | 1,827 | 2,502 | 2,779 | **3,242** |
| Money in them | $304M | $193M | $432M | $551M | $681M | **$763M** |

- **It has changed from building to order to building first.** Homes started without a buyer were 35% of deliveries in 2021 and 68% in 2025; 80% of Q3 2026 sales. That is quicker, but it needs price cuts when buyers wait.
- Only 721 of the unsold homes were finished in September, fewer than a year before (776) [Reference: Q3 call]. That is healthy.
- **The trend turned down inside Q3:** contracts +15% in July, −6% in August, −16% in September, as mortgage rates went from about 6.75% to 7.75% [Reference: Q3 call].
- **Since then the market got worse:** US new-home sales fell 26% in November from a year before, with 10.1 months of homes for sale; builder confidence is at 24, the lowest since 2012; 64% of builders offer incentives [Reference: Inman, NAHB, December 2026]. The Midwest is holding up better than the South, which helps M/I more than most.

## 3. Land

| Year end | Owned lots | Under contract | Total | Price per lot under contract | Bought in the year | Developed in the year |
|---|---|---|---|---|---|---|
| 2015 | 11,399 | 11,023 | 22,422 | $47,000 | 233 | 205 |
| 2019 | 14,666 | 18,593 | 33,259 | **$37,000** | 332 | 268 |
| 2021 | 24,593 | 19,364 | 43,957 | $42,000 | **630** | 422 |
| 2022 | 25,004 | 17,049 | 42,053 | $47,000 | 341 | 496 |
| 2024 | 23,836 | 28,320 | 52,156 | $49,000 | 473 | 646 |
| 2025 | 25,652 | 24,329 | 49,981 | $66,000 | 524 | 646 |
| Sep 2026 | ~23,400 | 25,509 | ~48,900 | **$68,000** | 346 (9M) | 414 (9M) |

[Fact: 10-Ks and 10-Q; price per lot is our division. The mix of raw and finished lots changes it, so read the direction, not the exact dollar.]

- **Dearer land is still on its way into the homes.** Lot prices under contract are up about 85% since 2019 while the average home price is up 20%. Lot costs took $65M more in 2025 and $19M more in nine months of 2026.
- **It bought the most at the top:** $630M in 2021. Since then owned lots have stayed near 24,000, and growth came from options, which can be walked away from by losing the deposit ($78M in all).
- About 2.7 years of owned land and 5.6 years in total. It develops over 80% of its lots itself, which earns more but ties up more money.
- **Write-offs in the good years were small:** $4–10M a year in 2015–24 (none in 2021, $18M in 2022), then $48M in 2025, of which $41M in the South, and $9M so far in 2026.
- Two older problems cost extra: wall repairs on Florida homes built before 2014 ($29M in 2015–20) and attic ventilation in two Florida communities ($18M in 2025–26).

## 4. What happened in 2006–2011 [Fact: 10-Ks FY2006, 2008, 2010, 2012; sums are ours]

| (2006 on without West Palm Beach, sold in 2007) | 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 |
|---|---|---|---|---|---|---|---|---|
| Homes | 4,291 | 3,901 | 3,173 | 2,025 | 2,409 | 2,434 | 2,278 | 2,765 |
| Revenue | 1,348 | 1,274 | 1,016 | 608 | 570 | 616 | 566 | 762 |
| Net income | 101 | 39 | −128 | −245 | −62 | −26 | −34 | 13 |
| Cash from operations | −93 | −104 | 202 | 149 | 69 | −37 | −34 | −47 |
| Book value per share | 41.36 | 44.33 | 34.63 | 16.88 | 12.44 | 11.18 | **9.45** | 11.03 |

- **It wrote off $542M, about 44% of the land and houses it held at the end of 2006,** and lost money five years running. Book value per share fell **79%**.
- It lived because houses turned into cash ($420M in 2007–09, with $90M of tax refunds). It still had to sell 32% more shares in 2009 at about $12 net, below book, stop its preferred dividend and accept a smaller, secured bank line.
- Florida cost the most, then the Mid-Atlantic and the Midwest.

**Why a repeat should hurt less now** [Inference]: homebuilding debt was 50% of capital in 2006 and is 18% today, with $621M of cash; 52% of lots are only optioned, against 14%; and its buyers borrow more carefully (average credit score 748, 16% down) [Reference: Q3 call].

### What is book value worth in a slump? [Inference]

| Part of land and houses written off | Book value per share, tax relief counted | Without tax relief |
|---|---|---|
| None (today) | $130 | $130 |
| 10% | $119 | $115 |
| 25% | $102 | $93 |
| 44%, as in 2006–11 | **$80** | **$65** |

So today's $115 is covered by book value only if write-offs stay near 10%. The buy price of $72 sits inside the range of a full repeat. That is a comfort, not a promise.

## 5. Where the money went

### 5.1 Ten years of cash, 2016–2025 [Fact: cash flow statements; sums are ours]

| | $M |
|---|---|
| Net income | 2,924 |
| Cash from operations, after buying and developing land | 1,249 |
| Rise in the mortgage arm's loan lines, which fund loans waiting to be sold | +153 |
| Offices and equipment | −105 |
| Money put into land joint ventures | −333 |
| Pinnacle Homes | −101 |
| **Cash left for owners** | **863, or 30% of profit** |

- After stock pay of $91M it is about 26%. In 2024–25, near record profits, only $186M of $967M came out before the mortgage lines.
- **Cash comes out when growth stops:** $552M in 2023, when it bought less land.
- Cash from operations was negative in 2015, 2017, 2018 and 2021.

### 5.2 What did the kept money earn?

| 2015 to | Kept | Extra yearly profit | Per $1 kept |
|---|---|---|---|
| FY2025 | $2,329M | +$356M | $0.15 ❌ |
| Last 12 months | $2,392M | +$230M | **$0.10** ❌ |
| Our normal year | $2,392M | +$255M | $0.11 ❌ |

Our rule asks for $0.20. In fairness, part of the kept money paid down risk: net debt went from about half of capital to 2%.

### 5.3 Buybacks and dividends

| | Shares | Paid | Average price | Against book |
|---|---|---|---|---|
| 2018–2021 | 2.2M | $84M | $38 | 0.8–1.2x |
| 2022 | 1.2M | $55M | **$46** | 0.7x |
| 2023 | 0.7M | $65M | $90 | 1.1x |
| 2024 | 1.2M | $177M | **$143** | 1.4x |
| 2025 | 1.6M | $202M | $126 | 1.1x |
| 9M 2026 | 1.1M | $150M | $140 | 1.1x |

- **All together $734M at about $91,** 21% below today's price. But the most money went out at the highest prices, and it bought least at $46. The $650M spent since 2022 cost about $111 a share, close to today's price.
- **The share count is where it was in 2015:** 24.6M then, 25.0M now. Shares given to staff and convertible notes used up the buybacks until 2021; since then the count is down 12%.
- No common dividend. $207M of buybacks still approved.

## 6. Management, debt and risks

### 6.1 The family and pay [Fact: 2026 proxy]

- **Robert Schottenstein,** 73, son of a founder, is chairman, CEO and president. No successor is named in what we read. CFO Phillip Creek is also a director. The board is elected in three classes, which makes a takeover harder.
- He holds 600,182 shares (2.3%, about $69M); all directors and officers hold 3.6%. **The family does not control it.** BlackRock has 16.7%.
- **Pay is high for the size:** $9.9M in 2025 and $10.9M in 2024, 82 times the median worker. The bonus depends only on **pre-tax profit** ($563M against a $625M target paid 94%). Three-year stock awards are 80% the same profit and 20% share return.
  **Nothing rewards return on the money used,** so building a bigger book pays them too [Inference].
- The 2023–25 award had a target of $1.2 billion of profit over three years; the boom brought $1.92 billion and the maximum was paid.
- No related-party deals in 2025. No large open-market purchase by insiders in three years; the CEO sold 21,522 shares at $137 in August 2025 and the CFO 10,904 at $134 in February 2026 [Fact: Form 4 list on Webull].
- **No red flag found** in the auditor (Deloitte since 1976), lawsuits (routine only) or restatements. We did not read every note.

### 6.2 Debt

| 30 Sep 2026 | $M |
|---|---|
| Cash | 621 |
| 4.95% notes, **due 1 February 2028** | 400 |
| 3.95% notes, due 15 February 2030 | 300 |
| $900M bank line to September 2030 | unused |
| Mortgage arm's loan lines, matched by $233M of loans being sold | 230 |
| Equity | 3,253 |

- **Strong.** Cash alone covers the 2028 notes. Replacing both at today's rates of perhaps 7% would cost about $17M more a year before tax, or $0.50 a share [Guess].
- Cash has fallen from $822M (2024) to $621M, for buybacks and unsold homes.

### 6.3 How we could lose money

1. **A long slump with write-offs.** Section 4.
2. **Margins keep falling** as buyers need more help and dearer lots reach the homes.
3. **Land bought at today's prices** and sold into a weaker market.
4. **Buybacks at high prices** while profit falls.
5. **Our own error:** if rates drop below 6% and the margin returns to 22.5%, the stock earns about 23% a year from here and we will have waited for nothing.

## 7. Valuation

### 7.1 What a normal year earns [Inference]

| Way of looking at it | Home-building margin | Operating margin |
|---|---|---|
| Average of 2015–20, 2025 and TTM | 18.7% | 8.3% |
| Last 12 months | 18.3% | 8.2% |
| 2025 | 20.8% | 11.5% |
| **We use** | **19.5%** | **9.8%** |

| Normal profit | $M |
|---|---|
| About 8,700 homes at $460,000, plus some land sales | 4,050 |
| Margin of 19.5% | 790 |
| Selling and office costs, 11% (10.6% in 2025, 11.3% TTM) | −446 |
| Mortgage and title, after its own interest | +51 |
| **Pre-tax profit** | **395** |
| Net income / EPS | **302 / $11.80** |
| Interest on the notes that sits inside building costs, added back because the debt is counted in the price | +30 |
| **After-tax profit before debt interest** | **325** |

- We go above the average because the mortgage arm is bigger, overhead is spread over more homes and there is less interest to pay. It needs margins to **recover** by about a point from today.
- Interest earned on cash ($32M before tax in 2025) is left out, because the cash itself is counted.
- **Cross-check:** $325M is 9.4% on the $3.5 billion at work. The business earned 8–10% on that measure in 2016–19.
- **Growth needs land.** At a 9.4% return, growing 3% a year takes 32% of profit. That leaves **$221M a year** for owners.

### 7.2 Result (`valuation.yaml`, `valuation.md`)

Company value: $2,949M market value + $700M notes − $471M spare cash ($150M is needed to run it) = **$3,178M, 9.8 times normal profit, or 14.4 times what is left after growth**.

| Case | What happens | Margin, sales, growth, sale multiple | Value | Price for 20% a year | Return at $115.21 |
|---|---|---|---|---|---|
| Weak | Rates stay above 7%, no big write-offs | 17% on $3.5B, 1%, 8x | $62 | $33 | −7% |
| **Base** | Slow return to normal | **19.5% on $4.05B, 3%, 9x** | **$113** | **$72.28** | **9%** |
| Good | Rates fall, half the boom margin returns | 22.5% on $4.6B, 4%, 10x | $193 | $128 | 23% |

**Buy price: the lower of** $113.39 less 30% ($79.38) **and** the 20%-a-year price ($72.28) = **$72.28**.

- At $100 the base return is about 12% a year, at $90 about 14.5%, at $80 about 17%.
- One more point of margin adds about $9 to the buy price. Selling at 10x instead of 9x adds $6.
- If the last 12 months are the new normal, the buy price is about $59 and the return 4%.
- **Is $72 realistic?** The stock sold at 0.68 times book at the end of 2018 and 0.61 times at the end of 2022. The buy price is 0.56 times. It takes a real scare.

### 7.3 Against other builders (Webull, 24 Dec 2026)

| | MHO | LEN | DHI | PHM | NVR | TOL | KBH | MTH | GRBK | CCS |
|---|---|---|---|---|---|---|---|---|---|---|
| Price / book | 0.89 | 0.70 | 1.54 | 1.61 | 3.74 | 1.38 | 0.64 | 0.72 | 1.04 | 0.48 |
| P/E, last 12 months | 10.9 | 11.9 | 13.0 | 12.2 | 13.4 | 11.0 | 11.2 | 12.7 | 7.8 | 11.5 |

M/I is one of the better-financed mid-size builders. The other builders' buy prices in this repo come from shorter studies done at the same time as our old one. We did not recheck them, so don't line them up against $72 yet: some may be too high for the same reasons [Inference].

## 8. Decision and what would change it

- **Decision: Watch, buy price $72.28. Wait.** It passes on understanding, honesty and balance sheet. It fails on money kept (rule 5), on ROE today and on price.
- **Next date:** Q4 2026 results, late January 2027 (28 January last year).
- **Raise the buy price if:** home-building margin holds above 20% with less buyer help, or it cuts land spending and buys back stock well below book.
- **Lower it if:** the margin goes under 17%, write-offs pass $50M a quarter, or finished unsold homes pile up well above 721.

**Not read or not verified:** no annual report was read cover to cover; the business, land, results, cash and inventory parts were, the tax notes, most risk factors and most legal text were not. The FY2007, FY2009 and FY2011 reports were not opened; their figures come from the later reports. For the Q1 and Q2 2026 reports we read the statements and notes but not the discussion. Profit by city is not published.
The 2025 cash put into joint ventures ($59M) is worked out from the report's text.

## Sources read

- Annual reports FY2015 to FY2025, all opened on sec.gov; FY2006, FY2008, FY2010 and FY2012 for the slump.
- [10-Q Q3 2026](https://www.sec.gov/Archives/edgar/data/0000799292/000079929226000033/mho-20260930.htm); 10-Qs Q1 and Q2 2026 (part); [2026 proxy](https://s26.q4cdn.com/420683219/files/doc_financials/2026/sr/MI-Homes-2026-Proxy-Statement.pdf); total pay from [gloom.sh's summary of it](https://gloom.sh/stocks/mho/proxy/2026).
- [Q3 2026 call, Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/10/21/mi-homes-mho-q3-2026-earnings-call-transcript/); [Inman on November sales](https://www.inman.com/2026/12/23/new-home-sales-december-2026/); [NAHB, December](https://www.nahb.org/news-and-economics/press-releases/2026/12/housing-market-in-deep-freeze-as-2027-approaches)
- Webull: prices, year-end prices, Form 4 list, peer ratios
