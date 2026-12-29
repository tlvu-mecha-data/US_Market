# NRDS — NerdWallet, Inc.

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Reference prices below that rest on it are history; the verdict has not been reviewed again. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | it_services on our list; in practice an online comparison site for financial products |
| Exchange | Nasdaq, listed November 4, 2021 |
| Updated | 2026-12-25 (full deep dive, every report since the listing, Duet; replaces the Dec 22 look) |
| Status | **Too hard for now** (was Watch at $6.04) |
| Reference price (USD/share) | **$3.97**, not a buy price. Price $7.95 on Dec 24, about twice as high |
| Value (USD/share) | ~$6.60 middle · ~$2 weak · ~$14 good |
| Expected return at $7.95 | ~2% a year in the middle case, ~21% in the good one, most of the money lost in the weak one |
| Risk / margin of safety | high / 40% |
| ROE on start-of-year equity | −4% (2022), −3% (2023), 8% (2024, all of it a tax gain), 13% (2025), ~12% (2026 guidance) |
| $ earned per $1 kept | ~9 cents since 2019. Fails 20 cents |

> Claude Doc: https://claude.ai/artifact/BoQdnpszPsMV4V3mqHKHEv
>
> Labels: **[Fact]** company or government filings · **[Inference]** ours · **[Reference]** third party, not verified · **[Guess]** an assumption we chose.
> USD millions unless noted. Sums and cases: `data/cases.py`.

## 0. Summary

- **Reported sales grow, but what is left after buying the visitors shrinks.** In nine months of 2026 revenue rose 8%. Revenue less paid advertising fell **12%**, from $319M to $281M.
- **Free visitors from Google were the profit.** Management says free search is now "a fraction of what it was". It has never said how much revenue or profit still comes from it.
- **The 2025-26 profit came from cuts.** Brand advertising and staff were cut. That can't be repeated every year.
- **The next quarter is guided sharply down:** revenue −13%, operating profit $2-8M against $19.4M a year before.
- **One unnamed customer paid 26% of 2025 revenue**, about $218M. It must be mostly insurance (section 4).
- **It publishes less as things get worse.** Monthly users stopped after a 20% fall. Revenue by product stopped after cards fell 24%.
- **Why too hard:** the three facts that decide the value are not published: the share of profit from free traffic, the margin on paid traffic, and who the big customer is.
- **For it:** no bank debt, $73.5M of cash, share count down 11% in 2026, a well-known name, and new loan and banking lines that are growing.

## 1. How it makes money, by product

People compare cards, loans, insurance and bank accounts. The bank, lender or insurer pays when they click, apply, or get a product [Fact: 10-K 2025, Item 7].

| Revenue | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 9M 2026 against 9M 2025 |
|---|---|---|---|---|---|---|---|---|
| Insurance (nearly all car) | in other | in other | in other | 34.5 | 45.0 | 191.6 | **280.8** | car insurance **−30.3** |
| Credit cards | 112.4 | 78.2 | 123.8 | 210.3 | 209.7 | 176.4 | 133.4 | **−25.9** |
| Loans | 55.1 | 81.3 | 126.4 | 109.1 | 101.6 | 84.5 | 133.4 | personal **+38.3**, student **+28.5** |
| Small business | in other | in other | in other | 91.4 | 101.2 | 109.8 | 100.0 | −5.7 |
| Banking, investing, abroad | in other | in other | in other | 93.6 | 141.9 | 125.3 | 189.0 | deposits **+39.1** |
| Other, before the split | 60.8 | 85.8 | 129.4 | | | | | |
| **Total** | **228.3** | **245.3** | **379.6** | **538.9** | **599.4** | **687.6** | **836.6** | **659.1 (+7.8%)** |

[Fact: prospectus, 10-Ks, 10-Q Sept 2026]

- **Shrinking:** cards (down every quarter since spring 2023), small business, and now car insurance.
- **Growing:** personal loans (it now serves weaker borrowers too), student loans (new federal borrowing limits, plus a company bought in February 2026), and bank deposits.
- **The growing ones lean on outside events.** Deposit revenue follows interest rates and bank budgets. Student loans follow a law change and the summer season.
- From Q1 2026 only two lines are published: consumer and small business. The dollar changes above come from the text of the quarterly report.

## 2. The number that matters: revenue after paid advertising

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Last 12 months |
|---|---|---|---|---|---|---|---|---|
| Revenue | 228 | 245 | 380 | 539 | 599 | 688 | 837 | 885 |
| Paid ("performance") advertising | ~46 | ~49 | ~98 | 168 | 207 | 297 | 417 | 503 |
| Paid ads per $1 of revenue | 20c | 20c | 26c | 31c | 34c | 43c | 50c | **57c** |
| **Left after paid ads** | **~182** | **~196** | **~282** | **371** | **393** | **390** | **420** | **382** |
| Operating profit | 28.4 | 1.9 | −39.0 | −19.0 | 3.6 | 9.4 | 65.2 | 73.0 |

| Quarter | Q1 '25 | Q2 '25 | Q3 '25 | Q4 '25 | Q1 '26 | Q2 '26 | Q3 '26 | Q4 '26 guidance |
|---|---|---|---|---|---|---|---|---|
| Revenue | 209.2 | 186.9 | 215.1 | 225.4 | 222.2 | 197.3 | 239.6 | 191-203 |
| Left after paid ads | 111.6 | 97.4 | 110.3 | 100.4 | 100.5 | 81.2 | 99.7 | ~80 |
| Operating profit | 0.7 | 10.7 | 34.4 | 19.4 | 27.2 | 7.0 | 19.4 | **2-8** |

[Fact: 10-Ks, 10-Qs, releases; subtractions ours. 2019-21 advertising is rounded shares times the total. The last cell is ours: guidance plus this year's other costs]

- **Three years of growth added nothing after ads.** From 2022 to the last 12 months revenue rose $346M. Paid ads rose $334M.
- **In Q3 2026 it spent $35M more on ads to get $25M more revenue.** The gap is free traffic being replaced by bought traffic [Inference]. The finance chief says ads pay back "in quarter" and part of the spending builds its own agencies [Reference: Q3 call].
- **Where the extra profit came from in 9M 2026:** left after ads −$38M; other marketing −$41M (no Super Bowl ad, less brand); cost of revenue −$9M; research and office costs +$5M. Together: +$8M.
- **That lever is nearly used up.** Other marketing has been $27-29M a quarter in 2026, before the one-time stock pay, against $62M in Q1 2025.

## 3. Free traffic from Google

- **What the company says:** "over 70%" of visits were free or direct in every report from 2021 to 2024. That counts visits, not revenue, and it doesn't split search from people typing the address [Fact].
- **Promises that did not hold:** signs of recovery (Q2 2024) → "growth by early 2026" (Q4 2024) → "expect organic search to remain under pressure" (Q4 2025) → "a fraction of what it was for us after 3.5 years of rapid declines", now steadier "in recent months" (Q3 2026) [Reference: letters and calls].
- **Monthly users:** 23M average in 2023 and 2024, **19M in Q4 2024 (−20%)**, then no longer published [Fact].
- **Outside estimates:** Ahrefs puts US visits from Google at 25M a month at the peak and **6.8M in January 2026, −73%**. Semrush shows 9.9M from search in November 2026, up 19% on the month, out of 23.6M visits [Reference].
- **AI assistants send almost nothing yet:** about 51,000 visits in November 2026 [Reference: Similarweb].
- **What it already cost:** cards and small business, the two lines that management ties to search, went from $311M in 2023 to $233M in 2025. Cards lost another $26M in nine months of 2026.
- **It happened before.** Google punished the site in 2017 and rankings fell for a while [Fact: prospectus].
- Management says guides are hit hardest and comparison pages less, since "you cannot summarize a marketplace" [Reference: Q3 call].

## 4. The biggest customers

| Share of revenue | 2019 | 2020-21 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Largest | 18% | under 10% | 12% | 13% | 22% | **26% (~$218M)** |
| Second | 11% | under 10% | under 10% | 11% | 11% | under 10% |

[Fact: notes on credit risk]

- **No names are given.** At $218M it can't be a card issuer alone: cards brought $133M in total. So it is most likely one car insurer [Inference].
- Partners aren't tied in and "may cease participating". We found no notice period [Fact: risk factors].
- **Car insurance fell $17M in Q3 2026 while rivals grew.** EverQuote's car line rose 21% and LendingTree's insurance rose 15% [Reference: releases]. So this is NerdWallet's own problem, not the market.
- The chief executive's reason: it has direct deals with only "a few of the top-10 carriers", others are now bidding harder, and "we were overly optimistic on partnership timelines". No fix is expected in Q4.
- The quarterly report gives no update on the 26%.

## 5. Swings with credit and insurance

| What happened | Effect |
|---|---|
| Card issuers pulled back in spring 2020 | Cards $36.8M → **$11.4M in one quarter**. Total revenue −48%. Profit $14.0M → a $12.6M loss |
| Rates rose in 2022 | Mortgage revenue −44% |
| Car insurers lost money in 2023 | Insurance $20.5M (Q1) → $6.8M (Q3) |
| Car insurers came back in 2024-25 | Insurance $45M → $192M → $281M |

[Fact: prospectus, 10-Ks, letters]

- The mix sometimes softens the blow. In 2020 mortgages rose while cards fell. The reports say that can't be counted on.
- **Since 2019 it has never had a year when everything was weak at once**, except for one quarter in 2020. So we have no true low year to use.

## 6. What is normal profit?

| | Reported | One-offs |
|---|---|---|
| 2024 net profit $30.4M | includes a **$27.2M** tax release and an $8.1M write-off of a private stake | nearly nothing left |
| 2024 operating profit $9.4M | after $9.0M of layoffs. Our old file said $1.3M: the data provider had moved the write-off up | |
| 2025 operating profit $65.2M | Q3 2025, the best quarter ever at $34.4M, was helped by $8M of brand ads not spent as planned | |
| Last 12 months $73.0M | includes Q4 2025 and Q1 2026, which won't repeat at guidance | |
| **2026 guidance $56-62M** | after $3.9M of one-time stock pay and ~$1.2M of deal costs: ~$64M clean | |

- **Seven years, 2019 to 2025, add up to $50M of operating profit**, and $65M of that is 2025.
- **Stock pay is real:** $31.9M in 2025, $25.7M in nine months of 2026. It is inside operating profit, so it isn't added back here.
- The company's own measure (non-GAAP operating income) was guided at $95-110M in February 2026 and cut twice, to $85-91M. In Q3 its definition changed, which added $3.9M.
- **Interest on cash** was $1.8M in nine months: small. No boom there.

**Owner earnings at the 2026 level: about $45M.** Clean profit $64M, plus $7M (old software written down faster than new software costs) and $12M (write-downs of bought companies), less 27% tax, less $16M a year for buying companies. **We use $40M**, because free traffic is still falling and 2027 brings more spending [Inference].

**Reported free cash flow of $129M is far too high a guide.** Out of it come $31M of stock pay, about $23M of taxes that are only delayed or refunded, and $16M of purchases. That leaves about $59M, on a profit $14M higher than 2026 guidance.

**A trap ahead:** the company has agreed longer payment terms with suppliers. It expects **$50-60M more cash flow** in Q4 2026 and Q1 2027 from this alone. It is not profit, and suppliers can take it back [Fact: 10-Q Sept 2026].

Also watch: estimated fees not yet confirmed rose from $3.5M to $15.7M in nine months [Fact: 10-Q note 2].

## 7. Purchases and kept money

| Bought | Cost | What became of it |
|---|---|---|
| Know Your Money, UK (2020) | $12M cash plus later payments | Work outside North America **closed in Q1 2026** |
| Fundera, small business loans (2020) | $29M plus up to $61M later | Small business revenue peaked in 2024 |
| On the Barrelhead, loan matching (2022) | $76M cash plus 4.9M shares ($43M) | Sam Yount, who came with it, left in April 2026. Personal loans now growing |
| Stake in a private company (2024) | $8.1M | **Written off in full the same year** |
| Next Door Lending, College Finance, an adviser firm and others (2024-26) | ~$37M | Too early |

[Fact: 10-Ks, 10-Q, proxy]. Two more people who came with a purchase left on October 1, 2026; the report doesn't say which one

- Goodwill is $140M of the $341M equity. None has been written down.
- **Kept money:** equity rose $265M since the end of 2019 (listing, stock pay, profit, less buybacks). Operating profit after tax rose about $22M. **About 9 cents per dollar.** The rule asks for 20.

## 8. Owner, pay, buybacks

- **Tim Chen**, 43, founder, chairman and chief executive, holds half the shares and **about 91% of the votes** [Fact: proxy April 2026]. Outsiders can't change anything.
- His pay is modest: $1.54M in 2025, with **no stock**. The new finance chief got $6.3M, mostly a joining award.
- Before the listing he sold about $37M of shares at $14. The listing was at $18. We found no sizeable purchase on the market since [Fact: prospectus; Reference: Webull].
- **No related-party deals** in 2025. Directors: two of the four named in the proxy joined since 2022.
- **Buybacks:** $270M for 24.4M shares since 2023, **$11.07 on average**. Today's price is $7.95. Half only made up for shares given to staff (12.6M). Shares went from 75.1M to 63.3M.
- $100M of that was spent in nine months of 2026 at $10.14. It lowered cash from $98M to $74M.
- **The auditor changes.** On December 17, 2026 the board's audit committee decided to replace Deloitte after the 2026 audit, following a tender. No disagreements are reported, and no new auditor is named yet [Fact: 8-K].

## 9. Valuation

| | Weak | **Middle** | Good |
|---|---|---|---|
| Story | free traffic keeps falling, big insurer cuts back | paid lines just replace what is lost | 2025's profit was real and it grows |
| Owner earnings | 15 | **40** | 60 |
| Growth, years 1-5 / 6-10 / after | −5% / −3% / 0% | **0% / 0% / 0%** | 4% / 3% / 2% |
| Sale multiple in 5 years | 6x | **9x** | 11x |
| **Value per share** | **$2.20** | **$6.61** | **$13.65** |
| Return a year at $7.95 | −27% | **2%** | 21% |

- **Shares:** 65.0M (63.4M out, plus part of 5.6M stock units). Options cost $11.49 on average and count for nothing today.
- **Cash:** $73.5M less a $3.7M loan line and $40M to run the business. Costs are about $70M a month.
- After a 40% margin of safety: $3.97. Price for 20% a year: $4.34. The lower one is the reference.
- **To earn 20% a year from $7.95** it would need about $78M of owner earnings. It has never made that.

**From $6.04 to $3.97:** owner earnings 40 instead of 50 (−$1.11); no growth instead of 2% (−$0.76); $40M of working cash instead of $20M (−$0.18); shares (−$0.02).

**If we are too careful:** at $50M the reference would be about $4.70, and at $60M $5.81. None reaches $7.95.

## 10. Against others (Dec 24, 2026 prices)

| | Last quarter | Notes |
|---|---|---|
| **NerdWallet** | revenue +11%, operating profit −44% | car insurance falling, Q4 guided −13% |
| Credit Karma (Intuit) | +9% | year guidance cut in November from +11-13% to **+3-7%**, reported reasons: weaker demand and AI. Has members who log in, so it needs Google less [Inference] |
| LendingTree (TREE), $37.14 | revenue +12%, insurance +15%, consumer +2% | wrote off $98.8M; Too hard in this repo |
| EverQuote (EVER), $28.14 | +25%, car +21% | insurance only, buys nearly all its traffic; Watch $19.39 |
| QuinStreet (QNST), $20.99 | | 2.7% operating margin in its last year; Watch $5.10 |
| Bankrate (private), MoneyLion (part of Gen Digital) | | no separate figures found |

[Reference: company releases as read by page extract; verdicts from this repo]

- **NerdWallet's edge was the free visitor.** Without it, it buys the same clicks as QuinStreet, LendingTree and EverQuote. Those keep about 3 to 11 cents of each dollar as operating profit [Inference].

## 11. Law and rules

- **No open case is reported** in the 2025 annual report or the September 2026 quarterly. Two web searches found none. That isn't proof there is none.
- The consumer bureau's 2024 warning against comparison sites that steer people to higher-paying products was **withdrawn on May 12, 2025** [Fact: consumerfinance.gov]. State and other federal rules on misleading ads still apply.
- It now runs its own insurance agency, mortgage broker and adviser firm. That adds licences and rules, and it competes with some of its own customers [Inference].

## 12. Decision

**Too hard for now. Reference price $3.97.**

Rule 2 asks whether we can say what it will earn in five to ten years within a fair range. We can't. The range runs from $2 to $14 a share, and the facts that would narrow it aren't published.

**The honest second view:** Watch at about $4. It has no debt, it makes real cash today, and the shares are down 72% from the first day's close of $28.30. If free traffic has truly levelled off, 2027 could surprise.

**Look again when both are true:**
1. Revenue after paid ads grows for four quarters in a row.
2. Car insurance has several large insurers, or the largest customer is under 15% of revenue.

**Dates:** Q4 results around February 19-25, 2027. Read four things: the new largest-customer share, revenue after paid ads in Q4, the 2027 profit forecast, and the auditor's first opinion on controls.

## Not opened or checked

- No report was read cover to cover. The prospectus and all five annual reports (2021-2025) were opened and their main parts read. The older ones and most letters were read through a page extract. All three 2026 quarterlies were opened.
- Not found: profit or revenue by traffic source, names of big customers, notice periods, margins on paid traffic, profit before 2019.
- Traffic numbers are outside estimates that differ from each other.
- Calls were read by page extract. The Q3 2026 shareholder letter sat behind a paywall where we tried it; the release and the call were used.
- Why the $8.1M stake failed isn't told.

Sources: 424B4 of Nov 2021; 10-Ks FY2021-FY2025; 10-Qs March, June and Sept 2026; results releases Q2 2023-Q3 2026; 2026 proxy; 8-K of Dec 23, 2026; Q3 2024-Q1 2025, Q4 2025 and Q3 2026 calls; growtika.com (Ahrefs), semrush.com, similarweb.com; LendingTree, EverQuote and Intuit Q3 2026 results; consumerfinance.gov; Webull prices.
