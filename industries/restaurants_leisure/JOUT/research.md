# JOUT — Johnson Outdoors Inc.

> **Rule change 2026-12-29:** the owner dropped the old 20%-a-year return test. Reference prices below that rest on it are history; the verdict has not been reviewed again. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | restaurants_leisure (outdoor gear: fishing electronics and motors, diving, camping, canoes and kayaks) |
| Exchange | Nasdaq (Class A). Family-held Class B isn't traded |
| Updated | 2026-12-25 (full 10-year deep dive from the annual reports; replaces the lean study of 22 December) |
| Status | **Too hard for now** (was Watch, buy $19.92) |
| Intrinsic value (USD/share) | **$17.27** middle case, for reference only (weak $5.64, good $42.04, section 6) |
| Reference price (USD/share) | **$10.36**, not a buy price. Price on 2026-12-24: $25.94 |
| Expected return at $25.94 | about **−7% a year** in the middle case, about 21% in the good one, most of the money lost in the weak one |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity | 2.0% in FY2026 (a loss without the tariff refund); 9.4% average FY2017–26, 17–22% only in FY2017–21 |
| $ earned per $1 retained | **nothing** ❌ (kept $183M in FY2017–26; operating profit before one-offs fell $36M) |

> No Claude Doc yet (none found on 25 December). The text for it is in `claude_doc_draft.md`.

> Labels: **[Fact]** company filing or release · **[Inference]** our reasoning · **[Reference]** third party, not verified · **[Guess]** an
> assumption we chose. Money in USD millions. Years end around 1 October. The sums are in `data/ten_year.py`, the cases in `data/cases.py`.

## 0. Thesis summary

- **How it makes money:** it sells Minn Kota electric motors and Humminbird fish finders to freshwater fishermen, through big stores and dealers. Diving (SCUBAPRO), Jetboil stoves and Old Town canoes add sales but almost no profit.
- **What went wrong:** operating profit went from **+$111M in FY2021 to −$44M in FY2024**. Stores were overstocked after the boom, prices were cut, and Garmin arrived in trolling motors in 2019–20 with better sonar.
- **Is the recovery real?** Partly. Fishing sales are up 9% from the low. But the FY2026 profit of $6.1M includes **$15.6M of tariff money paid back**. Without it the company lost $9.5M, a third year of losses. Last quarter's sales fell 23.5%.
- **What is good:** no debt, $127M of cash, brands fishermen know, and assets well above the share price on paper ($39.53 of equity a share).
- **What is missing:** nobody can say from the reports what a normal year is. It was an 11% margin before the boom, 3.6% on average in the seven years outside it, and below zero now.
- **Decision: Too hard for now.** We can explain the past, but we can't tell whether Fishing goes back to a 15% margin or stays near 6%, and that decides whether a share is worth about $6 or $42. **Look again** when a full year shows at least ~$20M of operating profit without refunds and a Fishing margin of 10% or more.

### What changed from the 22 December study

| Step | Before | Now | Buy price after the step | Why |
|---|---|---|---|---|
| Owner earnings | $20M | **$11M** | $13.24 | Normal operating profit $20M, not $30M (section 6.1); capex above depreciation; ~$1M a year for small purchases |
| Cash kept back | $40M | **$79M** | $10.97 | The season drains about $70M every winter, and over half the cash is abroad |
| Left for owners | 70% | **80%** | $10.97 | Lower growth needs less stock. Doesn't change the price |
| Debt | none | **$6M** | $10.62 | Unsettled tax positions |
| Shares | 10.3M | **10.55M** | **$10.36** | All Class A and B on 27 Nov 2026, plus performance shares |

The old "$30M, a 5% margin" had no reason behind it. The company has never earned a margin near 5% for long: it was 6–7% in FY2015–16, 10–16% in FY2017–21 and below zero since FY2024.

## 1. How the business makes money

### 1.1 Sales by business [Fact: 10-K segment tables]

| Year | Fishing | Diving | Camping | Watercraft | **Total** | Fishing share |
|---|---|---|---|---|---|---|
| 2015 | 262.5 | 72.1 | 47.6 | 49.0 | **430.5** | 61% |
| 2016 | 274.9 | 69.1 | 40.0 | 50.4 | **433.7** | 63% |
| 2017 | 328.1 | 76.7 | 37.9 | 48.3 | **490.6** | 67% |
| 2018 | 391.1 | 78.9 | 37.8 | 36.3 | **544.3** | 72% |
| 2019 | 412.1 | 76.3 | 40.4 | 33.5 | **562.4** | 73% |
| 2020 | 449.9 | 60.9 | 41.6 | 41.9 | **594.2** | 76% |
| 2021 | 553.0 | 69.4 | 62.9 | 66.6 | **751.7** | 74% |
| 2022 | 526.6 | 78.9 | 70.4 | 67.9 | **743.4** | 71% |
| 2023 | 492.9 | 85.1 | 45.3 | 40.8 | **663.8** | 74% |
| 2024 | 452.3 | 73.6 | 37.8 | 28.8 | **592.8** | 76% |
| 2025 | 459.2 | 75.5 | 58.1 together | | **592.4** | 78% |
| 2026 | 492.0 | 78.8 | 58.1 together | | **629.0** | 78% |

Small sales between businesses explain the rounding gaps.

### 1.2 Operating profit by business, as reported [Fact]

| Year | Fishing | Diving | Camping | Watercraft | Head office | **Total** | Total margin |
|---|---|---|---|---|---|---|---|
| 2015 | 26.1 | 0.9 | 3.8 | 1.6 | −14.6 | **17.9** | 4.2% |
| 2016 | 43.1 | −9.4 | 2.1 | 3.3 | −16.2 | **22.9** | 5.3% |
| 2017 | 58.7 | 1.8 | 1.9 | 2.9 | −19.8 | **45.6** | 9.3% |
| 2018 | 83.7 | 2.8 | 1.9 | −1.6 | −23.8 | **63.0** | 11.6% |
| 2019 | 84.1 | 3.0 | 2.9 | −2.8 | −23.4 | **63.8** | 11.3% |
| 2020 | 95.9 | −2.6 | 4.4 | −0.3 | −26.3 | **71.1** | 12.0% |
| 2021 | 122.5 | 1.5 | 14.0 | 9.2 | −35.9 | **111.3** | 14.8% |
| 2022 | 65.4 | 4.7 | 13.4 | 6.2 | −23.4 | **66.3** | 8.9% |
| 2023 | 41.3 | 6.1 | 0.5 | −1.8 | −34.4 | **11.7** | 1.8% |
| 2024 | −6.6 | −1.2 | 3.8 | −4.3 | −35.2 | **−43.5** | −7.3% |
| 2025 | 19.6 | 1.7 | 0.9 together | | −38.3 | **−16.2** | −2.7% |
| 2026 | 42.2 | 2.5 | 0.5 together | | −39.1 | **6.1** | 1.0% |

**Fishing is nearly all of it.** Over ten years (FY2017–26) Fishing earned $607M before head office costs, and the other three together about $72M, more than half of that in FY2021–22. [Inference: our sums]

**Head office costs doubled**, from $16M in FY2016 to $39M in FY2026, on sales up 45%. Part of this is not a true cost: gains on the managers' savings plan are booked here as a cost and again as income further down. That was $3.3M in FY2026 and $7.0M in FY2024. [Fact]

### 1.3 The same years without one-offs [Inference: our sums on filed figures]

"Clean" takes out one-offs and the savings-plan effect.

| Year | Reported | One-offs | Savings plan | **Clean** | Margin | Fishing margin before one-offs |
|---|---|---|---|---|---|---|
| 2015 | 17.9 | +7.3 Garmin patent case | −0.1 | **25.1** | 5.8% | 12.7% |
| 2016 | 22.9 | +6.2 diving write-off | +1.1 | **30.2** | 7.0% | 15.7% |
| 2017 | 45.6 | | +2.1 | **47.7** | 9.7% | 17.9% |
| 2018 | 63.0 | | +1.7 | **64.7** | 11.9% | 21.4% |
| 2019 | 63.8 | | +0.6 | **64.4** | 11.5% | 20.4% |
| 2020 | 71.1 | | +2.5 | **73.6** | 12.4% | 21.3% |
| 2021 | 111.3 | | +5.3 | **116.6** | 15.5% | 22.2% |
| 2022 | 66.3 | | −5.9 | **60.4** | 8.1% | 12.4% |
| 2023 | 11.7 | | +3.2 | **14.9** | 2.2% | 8.4% |
| 2024 | −43.5 | +11.2 fishing write-off | +7.0 | **−25.3** | −4.3% | 1.0% |
| 2025 | −16.2 | | +3.4 | **−12.8** | −2.2% | 4.3% |
| 2026 | 6.1 | −15.6 tariff refund | +3.3 | **−6.2** | −1.0% | 6.0% |

FY2015 looks better here than it felt: the case against Garmin cost $7.3M that year. In FY2014 there was also an $8.5M write-off at Jetboil. [Fact]

### 1.4 How much of 2020–22 was the boom? [Inference]

| Years | Clean margin | On today's $629M of sales |
|---|---|---|
| FY2017–19, before the boom | 11.1% | $70M |
| FY2020–22, the boom | 12.0% | $75M |
| FY2023–26, after it | −1.2% | −$7M |
| All ten | 6.5% | $41M |
| Seven years outside FY2020–22 | **3.6%** | **$23M** |

- The boom lifted **sales**: from $562M (FY2019) to $752M (FY2021), and by FY2025 they were back at $592M.
- It did not make the margin. The company already earned 11–12% before it. So the boom explains why sales fell. It does not explain why the margin is below zero on **more sales than in FY2019**.
- Something else changed: costs, prices and competition (section 1.5).

### 1.5 Why it lost money after the boom

1. **It built too much.** Stock went from $97M (FY2020) to $249M (FY2022) and **$261M** (FY2023) while stores were full. Operations used $62M of cash in FY2022. [Fact]
2. **Price cuts.** Management said promotions cost about 2.5 points of margin in Q4 FY2024. [Reference: call]
3. **Garmin.** The FY2024 report blames "ongoing market challenges and competitive pressure" for writing off all the goodwill in Fishing, $11.2M. [Fact]
4. **More spending on less profit.** Advertising went from $28M (FY2019) to $42M (FY2026), +47%, with sales up 12%. Research was $32.7M in FY2026. [Fact]
5. **Plants less full**, so each motor carried more fixed cost. Gross margin went from 44.4% (FY2019) to 33.9% (FY2024). [Fact]

Gross margin [Fact]: FY2017 43.0%, 44.4, 44.4, 44.6, 44.5, FY2022 36.5, 36.8, 33.9, 35.1, FY2026 39.3 (**36.8% without the refund**). So less than a third of the fall has come back.

### 1.6 Is the recovery real? [Fact unless marked]

| FY2026 quarter | Sales | Against a year before | Operating profit |
|---|---|---|---|
| Q1 (Oct–Dec) | 140.9 | +31% | −2.9 |
| Q2 (Jan–Mar) | 194.5 | +16% | 10.3 |
| Q3 (Apr–Jun) | 189.7 | +5% | 18.3, about 15 of it refund |
| Q4 (Jul–Sep) | 103.9 | **−23.5%** | **−19.7** |

- The first half grew 22% and the second half **shrank 7%**. That fits stores filling their shelves with new models early, more than fishermen buying more all year. [Inference]
- Management says "We don't think it was a demand issue at all" and points to a strong quarter a year before and to launch timing. [Reference: call, 11 Dec 2026]
- Stock on hand rose from $171M to **$226M** in a year. That is 36% of yearly sales, against 16% in FY2020, 33% in FY2022 and 39% in FY2023. Either it is ready for a big 2027 season, or the FY2022 mistake is back. We can't tell from outside. [Inference]
- Fishing's 7% growth came from trolling motors **and price rises**; units are not published.
- There is no forecast for 2027. Memory chips, raw materials and freight are named as costs that go on rising, with no size given.

**Refund doubt.** The FY2026 report says the refunded tariffs belong to goods sold in FY2025. The FY2025 report said most of those tariffs were still sitting in stock at year end. If so, part of FY2026's costs included them, and the refund cancels a cost of the same year. FY2026's true profit then lies between −$9.5M and +$6.1M. Either way it is close to nothing. [Inference]

## 2. Competition

### 2.1 Against Garmin [Fact: company filings and calls]

| Calendar year | Garmin Marine sales | Margin | Johnson Fishing sales (fiscal year) | Margin before one-offs |
|---|---|---|---|---|
| 2018 | 442 | 14–17% | 391 | 21% |
| 2019 | 509 | 22% | 412 | 20% |
| 2021 | 875 | | 553 | 22% |
| 2022 | 904 | | 527 | 12% |
| 2023 | 917 | | 493 | 8% |
| 2024 | 1,073 | 22% | 452 | 1% |
| 2025 | 1,183 | **21%** | 459 | 4% |
| 9 months 2026 | 1,006 (**+13.6%**) | 28% (some refund in it) | 492 (full year, **+7%**) | 6% |

- In 2018 the two were about the same size. Garmin is now about **2.4 times** as big. Part of that is JL Audio, bought in September 2023, and Garmin also sells to large sea boats, so this is not a clean share figure. [Inference]
- Garmin's LiveScope live sonar led the market. Garmin and Lowrance both brought out trolling motors in 2019–20, the product where Minn Kota had led. LiveScope 2 came out in Q3 2026. [Reference]
- **Lowrance's owner Navico** grew 6% in Q3 2026 with a 6.1% margin. So Johnson isn't alone in earning little: only Garmin earns well. [Reference]
- Johnson won a trade-court ruling against Garmin over sonar patents in late 2015 (the case cost it $7.3M that year), and the two settled in 2016. It did not keep Garmin out. [Fact on the cost; Reference on the ruling]
- **No source we found gives market shares.** The company claimed gains in FY2019 and says nothing now.

### 2.2 The name change

On 6 October 2026 the company folded **Humminbird into a "New Minn Kota"** brand, with Humminbird kept as the name of a sonar line. An old, well-known brand is being moved in one season. It may help sell motor and screen as one set, as Garmin does. It also says that the fish finder was not winning alone. [Inference]

### 2.3 Is there a moat?

Minn Kota is a trusted name with parts and dealers across the country, and a motor ties in with the screen on the same boat. That was worth a 20% margin for five years. Since FY2022 it has not kept prices up. Our view: a **narrow moat that has been breached** in screens and is under attack in motors. [Inference]

## 3. Customers

**One customer has been 13–20% of sales** [Fact: 10-Ks; the reports don't name it]:

| FY2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| 80.8 | 90.6 | 93.1 | 93.5 | 114.0 | 97.2 | 113.5 | 119.5 | **120.2** |
| 16.5% | 16.6% | 16.6% | 15.7% | 15.2% | 13.1% | 19.1% | 20.2% | **19.1%** |

- It is probably **Bass Pro Shops / Cabela's**, which merged in September 2017. [Inference]
- We don't know how its orders split. If all of it were Fishing, it would be about a quarter of that business.
- Since FY2019 its purchases grew 29% and **sales to everyone else grew 8%**. The company leans on it more each year. [Inference: our sums]
- Losing a tenth of its orders would cost about $12M of sales and maybe $4M of profit. [Guess: 35% margin on lost sales]

## 4. Tariffs and imported parts

| Year | Cost of tariffs |
|---|---|
| FY2019 | about 3 |
| FY2020 | 3.5 |
| FY2021 | 7.2 in cost of sales; the report puts the full hit at about 12 |
| FY2025 | higher, most of it still inside the stock at year end |
| FY2026 | **$16.0M paid back** ($15.6M in cost of sales, $0.4M interest) |

[Fact] Much of the fishing gear is put together in the US with parts from abroad. The refund followed the end of the emergency-law tariffs. Management expects **no further refunds of any size**. New tariffs under other laws are in force. Their cost is not given, so it can't be put in the model.

By business the refund was Fishing 12.5, Camping and Watercraft 1.6, Diving 1.5.

## 5. Cash, money kept and the owners

### 5.1 Balance sheet, 2 October 2026 [Fact]

| | $M | |
|---|---|---|
| Cash | 127.2 | **68.8 of it abroad**; about 6.9 of tax if all foreign profit comes home |
| Bank debt | 0 | $50M credit line to December 2029. If the family loses control, it is in default |
| Owed by customers | 48.8 | |
| Stock | 226.3 | 108.5 raw materials, 117.8 finished |
| Plants and tools | 98.2 | |
| All liabilities | 202.6 | 49.4 of rent contracts, 32.7 owed to the managers' savings plan (matched by assets) |
| Equity | 413.4 | $39.53 a share; the share price is **0.66 times** that |

### 5.2 How much cash the season needs [Fact]

Cash went from $176.4M (October 2025) to $107.9M (April 2026), a drop of **$69M**. Fiscal 2025 looked the same, with cash at $89.6M in March 2025. So about $70M of the $127M is needed to build stock each winter. The other $57M is spare, but more than that sits abroad.

### 5.3 Ten years of cash, FY2017–26 [Fact; sums are ours]

| | $M |
|---|---|
| Cash from operations | 343 |
| Plants, tools and software | −201 |
| **Free cash** | **142** |
| Dividends | −94 |
| Purchases of companies, net of sales | small; EST, diving, October 2024, 12.2 |
| Buybacks | none |

Capex averaged $23M a year in the last five years and depreciation $18M. In FY2026 free cash was **−$33M**.

### 5.4 What did each kept dollar earn?

Net income FY2017–26 was $277M, dividends $94M, so **$183M was kept**. Clean operating profit went from $30M (FY2016) to −$6M. Even at our normal $20M it would be lower than ten years ago. **Each kept dollar earned nothing**, against the 20 cents we ask for. It was a fair result until FY2021 and then all of it went away.

### 5.5 Purchases and write-offs [Fact]

Written off in full: Jetboil $8.5M (FY2014), Diving $6.2M (FY2016), Fishing $11.2M (FY2024). The Eureka tents were given up in FY2023: consumer tents donated or closed at about $5M in all, military tents sold for $15.0M with a gain of $6.6M. No large purchase since, and no buyback at 0.66 times book.

### 5.6 The dividend: not cut

It is $0.33 a quarter on Class A ($0.30 on Class B), flat since late FY2023. The December 2026 payment was approved. That is $1.32 a year, a yield of **5.1%**, and costs $13.7M a year. **It is not covered.** Free cash was −$33M in FY2026, and our normal owner earnings are $11M. The cash can carry it for years, but it is paid out of savings. The board looks at it each quarter. [Fact; Inference on cover]

### 5.7 The Johnson family [Fact: 2026 proxy, 10-Ks]

- **Control:** about 75% of all votes, through nearly all Class B and about 40% of Class A. Class B elects six of nine directors. Outsiders can't change management or force a sale.
- **Helen Johnson-Leipold**, 69, chair and chief executive since 1999. Paid $2.45M in 2022, $2.15M, $2.08M and **$2.77M in 2025**, a year with a $34M loss. 73% of the financial part of the bonus was paid.
- **No named successor.** The chief financial officer retired; Asad Rahman took over on 30 June 2026.
- **Dealings with family firms** (S.C. Johnson services, headquarters rented from Johnson Bank, planes, products): $1.1M in FY2020, $1.5M in FY2024, $1.8M in FY2025, **$2.2M in FY2026**. Small, but doubled while profit vanished. The chief executive's son works there.
- **Pay goals got easier for FY2026:** performance shares are judged on one year, not three; payment starts at 70% of target, not 80%; half of the chief executive's award depends on time only.
- **Insiders:** nobody bought in the market in the data we saw. Two directors sold at $44–49 in 2026.
- For it: the family's own money is in the shares, pay is modest for the size, the company never took on debt, and share pay is under $5M a year.

## 6. Valuation

### 6.1 What a normal year earns [Inference]

| | $M | Why |
|---|---|---|
| Fishing | 52 | 10.5% of ~$495M: halfway between today's 6% and the 13–16% of FY2015–16 |
| Diving | 3 | Ten-year average about 2 |
| Camping and Watercraft | 1 | Last two years |
| Head office | −36 | $39M less the savings-plan effect |
| **Normal operating profit** | **20** | 3.2% of sales. The seven years outside the boom averaged 3.6%, or $23M |
| Tax at 25% | −5 | |
| Depreciation less capex | −3 | 20 less 23, the five-year average of spending |
| Small purchases | −1 | |
| **Owner earnings** | **11** | about $1.04 a share |

Share pay and rent are already costs in operating profit. Interest on cash ($4M) is left out because spare cash is counted on its own.

**This still assumes a recovery.** Today's figure is −$6M to +$6M.

### 6.2 Result (`valuation.yaml`, `valuation.md`)

| Case | Operating profit | Growth, exit | Value | Less 40% | Return at $25.94 |
|---|---|---|---|---|---|
| Weak: Fishing stuck near 7% | 5 | 0%, 8x | $5.64 | $3.38 | most of the money lost |
| **Middle** | **20** | 2%, 10x | **$17.27** | **$10.36** | **−7% a year** |
| Good: Fishing back at 15% | 45 | 3%, 12x | $42.04 | $25.22 | 21% a year |

What today's price needs [Inference]:

| Normal operating profit | 20 | 30 | 35 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|
| Buy price | $10.36 | $15.80 | $18.52 | $21.13 | $26.08 | $31.03 |
| Yearly return at $25.94 | −7% | 5% | 9% | 13% | 20% | 26% |

So a 20% return at today's price needs about **$50M a year, 8% of sales**. It earned more than that in every year from FY2018 to FY2022 and in no other year.

With a 30% margin the middle case gives $11.24. With 12 times as the exit it stays at $10.36.

### 6.3 The other side: what the assets are worth

- Cash, stock and unpaid bills, less **all** liabilities, come to about **$23.5 a share**. The price of $25.94 is close to it. Plants and brands come almost free. [Fact; our sum]
- In a forced sale, with stock at half its cost, we get about $12. [Guess]
- Unused US tax credits and deductions could be worth up to about $1 a share once profits return. Not counted.
- **Why it doesn't settle the matter:** the family has no reason to sell or shrink, there are no buybacks, and the stock count is going up. Cheap assets help only if they earn something or are paid out.

A buyer who trusts the people and the brands may be right to buy here. Our rule asks to understand what a normal year is, and we don't.

## 7. How we could lose money

- **Garmin keeps going.** With $251M of marine profit it can outspend Johnson's whole research budget many times.
- **The stock pile.** $226M after a quarter with sales down 23.5%. A repeat of FY2023 means price cuts again.
- **Costs we can't size:** new tariffs, memory chips, freight.
- **The biggest customer**, 19% of sales, asks for better terms or its own brand.
- **The name change** confuses buyers in the 2027 season.
- **The dividend** is cut and income holders sell.
- **Consumers:** a new motor or screen for a fishing boat can wait a year.
- Law firms have advertised investigations since the December fall. We found no suit. [Reference]

## 8. Decision and what would change it

**Too hard for now.** Reason group: unpredictable cash flow. The balance sheet is strong enough that we can wait and watch at no cost.

| We would look again if | We would drop it if |
|---|---|
| A full year of at least ~$20M operating profit without refunds, **and** a Fishing margin of 10% or more | Another season of price cuts, or a new write-down of stock |
| Or two spring quarters in a row (Jan–Jun 2027) with Fishing sales up and gross margin above ~39% | The spare cash is spent on a large purchase |
| Or a large buyback or payout below the value of its assets | Garmin's lead in motors shows in falling Minn Kota sales |

**Next dates:** Q1 results early February 2027 (winter orders, stock level), Q2 early May 2027, the test that matters. New proxy in January.

**To learn from:** if clean operating profit passes $50M by FY2028, we were too careful with a cheap, debt-free company at the bottom of its cycle. The shares would then have been a buy at $25.94.

### Not checked

- The FY2015–25 annual reports were opened through a page reader that stops before the end of the notes. Business, risks, results and segment tables were read; most small notes were not, apart from spot checks.
- The biggest customer's share in FY2023 and before FY2017; share pay in FY2023.
- Market shares in motors and sonar: no source.
- The cost of the new tariffs and of memory chips: not published.
- Prices paid for older purchases (Jetboil, SeaBear, Northport).

## Sources read

- 10-Ks FY2015 to FY2026, 10-Qs Q2 and Q3 FY2026, 2026 proxy (sec.gov, company number 788329).
- Calls: Q4 FY2024, Q2, Q3 and Q4 FY2026 (transcripts and summaries).
- Garmin annual reports, Q4 2025 and Q3 2026 results; Brunswick Q3 2026 (Navico).
- Webull: price, statements (checked against the 10-K), insider list.
- The earlier study of 22 December is in this file's git history.
