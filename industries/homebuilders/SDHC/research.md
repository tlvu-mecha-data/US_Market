# SDHC — Smith Douglas Homes Corp.

> **Reference price only: $4.09** (2026-12-29: middle-case value $6.82 less a 40% margin of safety). It is not a buy price, because the study is Too hard. Figures: `valuation.md`. There is no yearly return target any more. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | homebuilders (cheaper new homes in Georgia, Alabama, the Carolinas, Tennessee and Texas) |
| Exchange | NYSE, listed January 2024 at $21 |
| Updated | 2026-12-29 (full study from the listing prospectus and every annual report since; replaces the short note of 22 December) |
| How good is the business? | **Below average now.** It builds quickly and owns almost no land, but its overhead takes nearly all it makes on a home |
| Verdict | **Too hard.** What a normal year earns can't be pinned down, and each point of margin moves the value by a third |
| Fair value (USD/share) | **$6.82** middle case (range $1.29 weak – $18.45 good, section 7) |
| Reference price (USD/share) | **$4.09** (the old buy price was $6.67). Price on 2026-12-29: $6.76, 1% below the middle case |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity, taxed in full | 13% in FY2025, about 4% on the last 12 months; 42–110% in 2021–24 |
| $ earned per $1 added | **$0.01** from 2021 to our normal year ❌, below zero to the last 12 months ❌ (our rule asks for $0.20) |

> Plain-English Claude Doc: https://claude.ai/artifact/B2GxbgYS8rqbvpTUerSJGb (updated Dec 29, 2026 with the full study)

> Labels: **[Fact]** company filing or release · **[Inference]** our reasoning · **[Reference]** third party, not verified · **[Guess]** an
> assumption we chose. Money in USD millions. "TTM" = 12 months to 30 Sep 2026. "All shares" = 8.37M public Class A shares + 42.44M founder units. The sums are in `data/ten_year.py`, the cases in `data/cases.py`.

## 0. Summary

- **What it is:** a builder of about 3,100 homes a year at about $320,000, started in Atlanta in 2008. It buys finished lots through options instead of owning land.
- **What is good:** homes built in 57–59 working days, only 517 unstarted lots owned, moderate debt (19% of capital), orders still up 13% last quarter when most rivals' fell.
- **What is bad:** the home margin fell from 29.5% (2022) to **16.3%**. Overhead rose from 11.0% to **15.4%** of sales. What is left is about 1%.
- **"Land-light" has become heavier.** Lots, houses and deposits were $0.39 per $1 of sales at the end of 2024 and are $0.53 now. $138.4M of lot deposits can't be refunded, and walking away would also cost fees.
- **Who owns it:** the founder's family trust and the chief executive hold 84% of the shares and units and 98% of the votes. The public's 8.4M shares own about 17%.
- **Why Too hard and not Wait:** the business is simple. Its normal profit isn't. No margin from before the 2021 boom was ever published, and today's profit is close to zero.

### What changed from the short note

| Step | Before | Now | Reference price after the step | Why |
|---|---|---|---|---|
| Normal profit after tax, before debt interest | $45M | **$50.5M** | $7.62 | Built from homes, margin and overhead (section 7.1) |
| Growth pays for lots, deposits and houses; a slow 2027–28 | 10% of profit | **31% of profit** | $4.46 | New money earns only 9–10% |
| Lots it can buy back ($14.5M), tax deal with the founders ($9.4M) | missed | **counted as debt** | $4.17 | Both are owed |
| Staff shares not yet handed over | missed | **0.95M** | **$4.09** | 11% on top of the public shares |

The old note counted both share classes correctly. It called the lot deposits "long-term investments", which was the data provider's label.

## 1. The business and its advantage

### 1.1 What it sells

- **Cheaper homes for first-time and older buyers,** priced under the government's FHA loan limits. 87% of 2025 homes came from 30 floor plans, 73% of orders came through agents [Fact: 10-K FY2025].
- **It buys finished lots.** 22,693 of 24,724 lots are under option, 517 are owned and not started, the rest are being built on [Fact: 10-Q Q3 2026].
- It used to build mostly for a named buyer: 68% of homes in 2023, 63% in 2024, **46% in 2025** [Fact]. Like the rest, it now starts more homes without one.
- It runs on software called SMART Builder, which belongs to a company of the founder's family. The licence is exclusive, permanent and free [Fact: 10-K FY2025; the prospectus called it non-exclusive].

### 1.2 Five years, and all there is [Fact: prospectus, 10-Ks, 10-Qs; last three columns are ours]

| Year | Homes | Home sales | Home margin | Overhead | Left over | Pre-tax profit | Per home | Profit taxed in full | ROE (start equity) |
|---|---|---|---|---|---|---|---|---|---|
| 2021 | 1,848 | 519 | 23.7% | 12.4% | 11.3% | 57 | $31,000 | 43 | 58% |
| **2022** | 2,200 | 755 | **29.5%** | **11.0%** | 18.5% | 140 | $63,800 | 105 | 110% |
| **2023** | 2,297 | 765 | 28.3% | 12.1% | 16.2% | 123 | $53,600 | 92 | 56% |
| **2024** | 2,867 | 975 | 26.2% | 14.0% | 12.2% | 117 | $40,800 | 88 | 42% |
| 2025 | 2,908 | 971 | 21.9% | 14.4% | 7.5% | 71 | $24,400 | 53 | 13% |
| TTM | 3,074 | 1,002 | 18.2% | **15.4%** | 2.9% | 26 | $8,600 | 19 | ~4% |
| Q3 2026 | 831 | 263 | **16.3%** | 15.4% | 0.9% | 3 | $4,000 | | |

2021 is without a forgiven $5.1M pandemic loan. The company paid no income tax itself before 2024, so we tax every year at about 25%. For 2015 only homes (526) and revenue ($109M) are published.

1. **Homes grew 19% a year from 2015 to 2025** [Fact], nearly all from its own new communities and cities.
2. **Two things ate the profit: the margin fell 13 points and overhead rose more than 4.** Head-office cost went from $26M in 2023 to $50M in 2024 when it listed, and was 5.7% of sales in the nine months. NVR's whole overhead is 5.7%.
3. **Last quarter flatters itself.** $2.1M of its $3.3M pre-tax profit came from releasing old warranty reserves ($1.2M) and from a gain on property sold (about $0.9M).

### 1.3 Is it as fast and cheap a builder as it says?

- **Fast: yes, but the lead is small now.** 57–59 working days is about 80–84 calendar days. Trophy (Green Brick) takes 88, KB Home aims for 90, Meritage is under 110, Lennar 120, Century 118 [Reference and Fact: rivals' reports; start and finish points may differ]. D.R. Horton says two to four months.
- **Cheap: not proved.** No rival publishes cost per square foot, and neither does Smith Douglas. What we can see is the home margin, and it is ordinary: 16.3% last quarter against 17–20% at most of the bigger rivals.
- Lots cost more: 27.8% of sales in Q3 2025 against 24.8% a year before, and up about another 3 points by early 2026. The finance chief doesn't expect relief "for at least a couple of years" [Reference: calls].

### 1.4 Will it still have an edge in ten years?

- **The company: probably.** People need cheaper homes and its debt is moderate.
- **An edge: we doubt it.** Quick building and options can be copied, and the big builders are doing both. Size matters more than speed: NVR gets its lots from the same kind of deals and spends 9 points of sales less on overhead.
- **Can it build on it?** Only if new cities fill up. It added Greenville, Central Georgia, Chattanooga, Dallas and the Gulf Coast in two years. They carry overhead before they sell many homes.

## 2. The industry now: a bad time

- US new-home sales fell 26% in November from a year before, with 10.1 months of homes for sale. Mortgage rates average 7.21%. Builder confidence is 24, the lowest since 2012 [Reference: Inman, Freddie Mac, NAHB, December 2026].
- **Its main cities are among the weak ones** [Reference]: **Atlanta has the third-largest glut of building lots of 30 cities** (index 130, "significantly oversupplied"), and Homes.com expects its home prices to fall 2.7% in 2027, the most of 40 cities. Houston has 9.5 months of new homes. Charlotte permits are down 24%. On the other side, LGI Homes calls Atlanta its best market, and Smith Douglas says it has been "pretty good".
- Builders are out of favor. SDHC fell from $37.78 (September 2024) to $6.76.

### 2.1 Orders, cancellations, discounts and unsold homes, by quarter

| | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | **Q3 26** |
|---|---|---|---|---|---|---|---|
| Net orders | 768 | 736 | 690 | 532 | 981 | 970 | **777** |
| Against a year before | | | | | +28% | +32% | **+13%** |
| Cancelled | 8.1% | 10.0% | 11.2% | ~16% | 9.3% | 12.7% | **11.3%** |
| Help to buyers, % of price | 4.3 | 4.8 | 6.1 | 6.8 | 7.3 | 7.8 | **7.4** |
| Home margin | 23.8% | 23.2% | 21.0% | 19.8% | 19.6% | 17.6% | **16.3%** |
| Overhead | 14.7% | 15.5% | 13.8% | 13.8% | 17.4% | 15.3% | **15.4%** |
| Pre-tax profit | 19.6 | 17.2 | 17.2 | 16.9 | 4.3 | 1.9 | **3.3** |
| Communities | 87 | 92 | 98 | 100 | 108 | 110 | **113** |
| Homes being built | 995 | 1,091 | 1,098 | | 1,035 | 1,208 | **1,514** |
| Homes sold, not delivered | 791 | 858 | 760 | 512 | 869 | 1,000 | **947** |

[Fact: releases and 10-Qs; help to buyers from the calls; Q4 2025 is the year less nine months.]

- **7.4% is about $25,000 a home** [Inference]: closing-cost help, discounts and money paid to cut the buyer's mortgage rate. It is less than M/I's $32,700 a home, Century's 13% or Lennar's 12.8%. Management expects a little more in the fourth quarter.
- **The orders are bought with new communities, not better sales.** Communities grew 15% and orders 13%. Each community sold about 2.3 homes a month, against about 2.4 a year ago; it was 3.0 in 2024 and 2.6 in 2025 [Fact for the years].
- **Unsold homes are piling up.** 1,514 homes are being built or finished and only 947 are sold. So at least 567 (37%) have no buyer, against at least 338 (31%) a year before [Inference]. At the end of 2025 it had 442 unsold homes, 200 of them finished [Fact]. The company gives no count of finished unsold homes for 2026.
- It plans "to minimize new starts" in the fourth quarter, because sales "did not keep pace with our production". **It guides to a margin of 15.5–16.5%** on 800–875 homes. In August the finance chief said 15% is where it would have to change course. At today's overhead that is about zero profit.

## 3. Against its rivals over the years

| | Homes, 2021 → TTM | Home margin 2022 | 2025 | Last quarter | Overhead, last quarter | Pre-tax margin, TTM | ROE 2022 | ROE TTM | Debt to capital | Price / book |
|---|---|---|---|---|---|---|---|---|---|---|
| NVR | 21,540 → 20,009 | 25.8% | 21.2% | 18.3% | **5.7%** | 14.6% | 57% | 27% | 21% | 3.67 |
| Green Brick | n/a → 3,971 | 29.8% | 31.4% | 28.0% | 11.5% | 19.1% | 33% | 15% | 14% | 1.02 |
| D.R. Horton | n/a → 84,202 | | | 19.5% | 11.3% | 11.8% | 39% | 12% | 21% | 1.53 |
| M/I Homes | 8,638 → 8,662 | 23.6% | 20.8% | 18.4% | 11.3% | 8.6% | 30% | 9% | 22% | 0.88 |
| Meritage | 12,801 → 13,634 | 28.6% | 19.7% | 17.4% | 10.9% | 7.4% | 33% | 6% | 27% | 0.72 |
| LGI Homes | 10,442 → 4,736 | 28.1% | 20.7% | 20.2% | 14.0% | 5.6% | 23% | 3% | 42% | 0.36 |
| Century | 10,805 → 9,990 | 24.5% | 17.6% | 15.0% | 14.1% | 3.8% | 30% | 4% | 41% | 0.47 |
| Dream Finders | 4,874 → 8,663 | 18.4% | 17.4% | 14.9% | 12.8% | 3.5% | 49% | 7% | 55% | 0.36 |
| **Smith Douglas** | **1,848 → 3,074** | **29.5%** | **21.9%** | **16.3%** | **15.4%** | **2.6%** | **110%** | **~4%** | **19%** | **0.79** |

[Fact for homes, home margins and overhead where a filing was read; the rest Webull figures, not checked. Rivals' ROE on year-end equity. Dream Finders' overhead is without the cost of its Beazer purchase, its debt is before that purchase.]

- **Fastest growth with Dream Finders, highest margin in the boom, and now the thinnest pre-tax margin of the nine.** Its margin fell 13 points from 2022, more than any other here.
- **The gap is overhead, not the houses.** At NVR's overhead it would earn 10 points more. It has 113 communities spread over 11 areas for 3,100 homes: few in each.
- **NVR shows the model can work.** In 2006–11 it made money every year. But it went in with a 27.8% margin and low overhead, wrote off about $601M of lot deposits, more than all it held at the start, and had about $1.5 billion of cash by 2009. Smith Douglas has $5.9M of cash and a 1-point cushion.
- **Dream Finders shows how it fails.** It has the same land-light model with 55% debt, and paid about $2.2 billion for Beazer just as the market fell. Smith Douglas has not done that.
- **The closest twin was sold this year.** United Homes in South Carolina, land-light with $341,000 homes and almost no profit, went for 0.54 times sales and about 1.2 times book. On those marks Smith Douglas is worth $8 to $10 a share. Beazer went for 0.8 times book, which would be $6.74.

## 4. Lots, deposits and who is on the other side

| | End 2024 | End 2025 | Sep 2026 |
|---|---|---|---|
| Lots controlled | 19,522 | 22,268 | **24,724** (8 years of building) |
| Deposits and money in option deals, $M | 104 | 140 | **142** |
| Of which can't be refunded | | | **$138.4M** on 15,099 lots |
| Lots, houses and deposits per $1 of sales | 0.39 | 0.45 | **0.53** |

[Fact: 10-Ks, 10-Qs; last line ours.]

- **How it works:** it pays 5–20% of the price up front and buys the lots in stages. About 30% of the lots sit with land bankers (investors who hold land for a fee), 40% with developers and 30% with land owners [Reference: Q1 2026 call]. Land bankers are the growing part: $62.8M of deposits at the end of 2025 against $34.2M a year before. **It doesn't name any of them.**
- **What it could lose:** the deposits, plus walk-away fees and costs already spent. The filing puts the second part at about $55M [Fact; our reading of the note]. Together about **$198M, 45% of equity.**

| If it walks away from | Loss before tax | Loss per share after tax | Book value left |
|---|---|---|---|
| Half the deposits | $71M | $1.04 | $7.55 |
| Half of deposits and fees | $99M | $1.45 | $7.15 |
| All of it | $198M | $2.90 | **$5.70** |

- It would live through the first two. Losing all of it would bring it under the net worth its bank requires (about $290M).
- Write-offs so far are small: none in 2024, $4.9M in 2025, $10.2M in the nine months. In November the finance chief said: "We are negotiating everything. Everything is on the table." **More write-offs in the March results would not surprise us** [Inference].
- $14.5M of lots were sold to a land banker with a right to buy them back. The accounts show a matching debt. We count it.

### 4.1 Atlanta and the new cities

- **Atlanta was 46% of homes in 2022, 44% in 2023 and 55% of the cities' profit in 2023** ($82.9M of $149.4M) [Fact]. Since 2024 it only publishes two regions. In April the finance chief said Atlanta should run at close to 1,000 homes a year, so about a third today.
- Region with Atlanta (Southeast): profit fell from $124.8M in 2024 to $86.2M in 2025, and to **$35.1M in the nine months, −47%.** The rest (Central): $41.9M, $22.9M, then $14.4M, −23%.
- **New cities:** Greenville, Dallas and Central Georgia are closing homes. The Gulf Coast "hasn't added much yet". No figures for any of them.

### 4.2 The Houston purchase

- It paid **$84.9M for Devon Street Homes** in July 2023: $72M borrowed, a $5M note to the seller, and a bonus that was paid early and in full at $5M [Fact]. $25.7M of that is goodwill.
- Devon Street sold 324 homes in 2022 and made $19.3M before tax, about $60,000 a home. **In its first five months here it made $2.4M on 94 homes, about $25,000 each.** It was bought on boom profit.
- Houston now sells about 400 homes a year and management calls it "a little on the weaker side". Its profit isn't published.

## 5. The two share classes and the founders

| | Units and shares | Share of the business | Votes |
|---|---|---|---|
| Public (Class A) | 8.37M | ~17% | ~2% |
| Founder's family trust (Tom Bradbury) | 38.19M | ~75% | 88% |
| Chief executive Greg Bennett | 4.24M | ~8% | 10% |
| Not yet handed over to staff | 0.95M | | |

[Fact: 10-Q Q3 2026, 2026 proxy; shares ours.]

- **We value every share and unit together,** because founders can swap units for public shares one for one. Net income shown for the public is small ($10.7M of $68.4M in 2025) because the rest is the founders'.
- Book value is $9.72 a public share and $8.38 a founder unit. The public company keeps cash from tax payments that are larger than its own tax, and used it for buybacks. That may be worth about 6% more to a public share. **We don't count it** [Inference].
- **Tax deal:** the public company pays the founders 85% of tax it saves from their unit sales. $9.4M is booked. If they swapped everything at the listing price it would be about **$202M over 26 years** [Fact: prospectus]; at today's price much less. It would come out of tax savings, but a buyer of the company would have to pay it at once. **That makes a takeover less likely.**
- **What founders took out:** $191M in 2021–23, $47.6M at the listing and about $78M since, mostly to pay their tax.
- **Deals with the founder:** it bought its head office from his family for $4.0M in 2025 and borrowed $3.0M of that from his trust at 8.5%, more than its bank charges. Aircraft and building use are small, and the software is free.
- The founder's votes drop to one a share only when founders own under 10%.

## 6. Management

### 6.1 The record

- **Tom Bradbury,** founder, sold an earlier Atlanta builder to KB Home in 2003, before the crash, and started this one in 2008, in the middle of it. That is good timing twice. His daughter is on the board.
- **Good years:** it grew without buying land, kept debt low and listed at a fair time for itself. **Bad years:** it kept opening cities and adding overhead as the margin fell, and calls it "pace over price".
- **What the added money earned:** equity went from $96M at the end of 2021 to $437M. A normal year would earn about $46M after tax, against $43M in 2021. **That is about 1 cent for each added dollar.**
- **Cash:** operations brought in $227M in 2021–25 and used $28.5M in the nine months, even after delaying $36M of supplier bills.
- **Buyback:** 790,000 shares for $10.4M in 2026 at **$13.19**, twice today's price. Only about 28,000 of them in the last quarter, when the price was lower. No dividend.
- Bradbury bought about 70,000 public shares for about $1.0M at $19.47, $11.36 and $10.31. Small next to his trust's 38M units. At the listing he sold 2.19M units at $21.

### 6.2 Pay [Fact: 2026 proxy]

- Bennett got $3.3M in 2025, down from $6.3M. Bradbury got $1.25M as chairman.
- The bonus depends 60% on net income and 30% on homes sold, lots, orders on hand and turnover. **Growth is paid for, return on money and overhead are not.**
- For 2025 those parts paid 3% and 5% of target. The committee then paid the maximum on the part it decides itself, and gave the finance chief an extra 25%.
- The auditor is Ernst & Young since 2023. A weakness in computer controls found for 2024 was fixed by the end of 2025. No restatement.

### 6.3 Debt

| 30 Sep 2026 | $M |
|---|---|
| Cash | 5.9 |
| Bank line, $325M to May 2029, 6.32% | 99.0 |
| Founder trust and other notes | 2.4 |
| Lots it can buy back; tax deal | 14.5; 9.4 |
| Equity | 436.7 |

- **Moderate, and rising:** $3M at the end of 2024, $44M in 2025, $101M now. It still had $204M it could borrow.
- **The bank's tests:** net worth above about $290M (it has about $411M without goodwill), debt under 60%, cash profit at least 2 times interest, $15M of ready money. Interest: cash profit in the nine months, with write-offs and share pay added back, was $30.5M, or 5.7 times the $5.4M of interest [ours; the contract's own count may differ]. Without those add-backs it is much thinner.

### 6.4 How we could lose money

1. **The margin stays near 16–17%.** At today's overhead there is then no profit, and the stock is worth its lots.
2. **Atlanta gets worse,** and it has to walk away from dear lots.
3. **It keeps growing** into 15–20% more communities in 2027 while each new dollar earns under 10%.
4. **We have no say.** Two people decide everything.
5. **Our own error:** in the boom it earned 40–100% on equity. If the margin returns to 22.5% and overhead to 13%, a share is worth about $18.

## 7. Valuation

### 7.1 What a normal year earns [Inference]

**This is the weak point of the study.** For Meritage or M/I we could use 2015–19. Here nothing before 2021 exists, and 2021 was already a boom year for prices.

| Ways to look at the home margin | |
|---|---|
| 2021, the earliest year | 23.7% |
| Meritage 2015–19, at today's interest; NVR 2019 | 19.2%; 19.0% |
| Last 12 months | 18.2% |
| Last quarter; guidance for Q4 | 16.3%; 15.5–16.5% |
| **We use** | **19.5%** |

It was within about 2 points of Meritage in 2022, 2025 and last quarter (4 points below in 2021), so we use the same normal margin.

| Normal profit | $M |
|---|---|
| 3,500 homes at $320,000 | 1,120 |
| Margin of 19.5% | 218 |
| Overhead of 14.0% (2024: 14.0%, 2025: 14.4%, TTM 15.4%) | −157 |
| Title and mortgage ventures, less interest outside building costs | 0 |
| **Pre-tax profit** ($17,600 a home) | **61** |
| Tax at 25.5% | −16 |
| Net income; per share | **46; $0.88** |
| **Profit before debt interest** | **50.5** |

- That is 10.5% on equity, and more than twice the last 12 months. It needs the margin to **rise** 3 points from last quarter **and** overhead to fall as new cities fill.
- **Lots and houses.** The business earns 9% on $553M. Growing 3% a year takes 31% of profit. We let money tied up fall from $0.53 to $0.45 per $1 of sales, and take off $35M because 2027 and part of 2028 will earn less than normal.

### 7.2 Result (`valuation.yaml`, `valuation.md`)

| Case | What happens | Margin, overhead, homes, growth | Profit a share | Value | Less 40% |
|---|---|---|---|---|---|
| Weak | Rates stay high, help to buyers stays | 17.0%, 14.8%, 3,200, 1% | $0.31 | $1.29 | $0.77 |
| **Middle** | Back to an old normal by 2029 | **19.5%, 14.0%, 3,500, 3%** | **$0.88** | **$6.82** | **$4.09** |
| Good | Rates fall, new cities fill, a third of the boom returns | 22.5%, 13.0%, 4,000, 4% | $1.83 | $18.45 | $11.07 |

- **Each point of margin, or of overhead, is worth about $2.30 a share, a third of the value.** For Meritage it is 18%.
- At a 17.5% margin a share is worth $2.26, at 21.5% $11.39.
- If lots and houses go back to the 2024 level ($0.39), $8.35. If they stay at $0.53, $4.78.
- With a 30% margin of safety the reference would be $4.78. At a 9% discount rate the value is $8.30.
- **Growth adds nothing.** At 9–10% on new money, a company that stopped growing would be worth slightly more ($7.00). Growth of 6% for five years would make it worth $3.39.
- **Book value as a check:** $8.43 on all shares with staff shares. At 0.8 times book, $6.74.

### 7.3 Price against other builders

$6.76 is 0.79 times book and 7.7 times our normal year, where Meritage is 10 and M/I about 10. **It looks cheaper only because its normal year is so far away.** On the last 12 months it is about 18 times.

## 8. Decision and what would change it

- **Too hard.** It passes on honesty, on debt today and on trading: about $0.5M a day changes hands, well above our $50,000 line. It fails on a profit we can trust, on what added money earned, and on having a say.
- **It would come back if** two quarters in a row show overhead under 14% of sales with a margin over 19%, or if the price falls well under $4 while the deposits are safe.
- **Next date:** Q4 2026 results, about 11 March 2027. Look first at lot write-offs, then overhead, then homes without a buyer.

**Not read or not verified:** no report was read cover to cover; we read the statements, notes and management discussion parts named below. Anything before 2021, apart from two figures, isn't public. The Q2 2026 call was seen only through an article and its opening remarks. Not published: Atlanta or Houston profit now, new cities' results, finished unsold homes in 2026, cost per square foot, names of lot sellers and land bankers. The $55M of walk-away fees is our reading of one sentence. Rivals' figures are part filings, part Webull. The bank's exact interest test wasn't recalculated.

## Sources read

- [Prospectus, January 2024](https://www.sec.gov/Archives/edgar/data/1982518/000114036124002139/ny20009679x16_424b4.htm); 10-K [FY2023](https://www.sec.gov/Archives/edgar/data/1982518/000114036124016909/ef20025255_10k.htm), [FY2024](https://www.sec.gov/Archives/edgar/data/1982518/000198251825000007/sdhc-20241231.htm), [FY2025](https://www.sec.gov/Archives/edgar/data/1982518/000162828026017245/sdhc-20251231.htm); 10-Q [Q2](https://www.sec.gov/Archives/edgar/data/1982518/000162828026054313/sdhc-20260630.htm) and [Q3 2026](https://www.sec.gov/Archives/edgar/data/1982518/000162828026070123/sdhc-20260930.htm); releases for Q1, Q2 and Q3 2026; [2026 proxy](https://www.sec.gov/Archives/edgar/data/1982518/000162828026026561/sdhc-20260422.htm)
- Calls: [Q3 2025](https://www.aol.com/articles/smith-douglas-sdhc-earnings-call-050757402.html), [Q4 2025](https://www.fool.com/earnings/call-transcripts/2026/04/21/smith-douglas-sdhc-q4-2025-earnings-transcript/), [Q1 2026](https://www.fool.com/earnings/call-transcripts/2026/04/30/smith-douglas-sdhc-q1-2026-earnings-transcript/), [Q3 2026](https://www.fool.com/earnings/call-transcripts/2026/11/04/smith-douglas-sdhc-q3-2026-earnings-call-transcript/); [HousingWire on Q2 2026](https://www.housingwire.com/articles/smith-douglas-homes-doubles-down-on-pace-despite-margin-pain/)
- Rivals: [NVR 10-K 2009](https://www.sec.gov/Archives/edgar/data/0000906163/000095012310018033/w77487e10vk.htm) and later releases, [Dream Finders Q3 2026](https://www.sec.gov/Archives/edgar/data/0001825088/000162828026068063/dfh-q32026xer.htm), [Century Q3 2026](https://www.morningstar.com/news/pr-newswire/20261028la83514/century-communities-reports-third-quarter-2026-results), [LGI Q3 2026](https://finviz.com/news/414086/lgi-homes-inc-reports-third-quarter-2026-results), [United Homes sale](https://www.housingwire.com/articles/stanley-martin-acquires-uhg-221m/); `../MTH`, `../MHO` and `../GRBK`
- Market: [Inman](https://www.inman.com/2026/12/23/new-home-sales-december-2026/), [Freddie Mac](https://globenewswire.com/news-release/2026/12/24/3427322/0/en/mortgage-rates-average-7-21.html), [NAHB](https://www.nahb.org/news-and-economics/press-releases/2026/12/housing-market-in-deep-freeze-as-2027-approaches), [Zonda on Atlanta lots](https://atlantaagentmagazine.com/2026/09/09/zonda-lot-supply/), [Homes.com forecast](https://www.atlantanewsfirst.com/2026/12/07/report-metro-atlanta-home-sales-prices-drop-2027/?outputType=amp), [HomesUSA](https://www.globenewswire.com/news-release/2026/12/21/3425324/0/en/texas-new-home-sales-slump-deepens-as-prices-hold-steady.html). Webull: prices and rivals' statements
