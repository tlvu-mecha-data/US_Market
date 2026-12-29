# KLAC — KLA Corporation

> **Current buy price: $64.52** (2026-12-29: fair value $99.26 less a 35% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | semiconductors (equipment: process control, i.e. inspection and measurement) |
| Exchange | NASDAQ |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value | $99 |
| Old buy price, before 2026-12-29 | **$63** (price $147.23, Webull 2026-12-18; close 2026-12-17 $151.30) |
| Risk / margin of safety | Medium-high / 35% (China ~30% of sales, chip capex near a peak) |
| ROE on start-of-year equity (5y avg) | 132% (FY2022–26: 98%, 242%, 95%, 121%, 103%). Not meaningful: buybacks keep equity tiny. Return on invested capital (equity + net debt) ~80% in FY2026 |
| $ earned per $1 retained (5y) | 109 cents (FY2021→FY2026); 88 cents over FY2017→FY2026. Passes the 20c hurdle easily, but part of the "retained" money was replaced with debt |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified · **[Guess]**.
> Deep dive done in Duet (2026-12-18). Lean pass; TODOs at the end. **Numbers:** data.sec.gov was blocked from this session, so
> yearly figures are Webull's annual statements (fiscal year ends 30 June). Q1 FY2027 revenue, EPS, cash, debt, buybacks and
> the Q2 guide were checked against KLA's earnings release of 2026-10-28 and match. **Split:** KLA split its shares 10-for-1 in
> June 2026; all per-share figures here are post-split. Webull's per-share data before FY2020 is not adjusted and is not used.

## 0. Thesis summary

- **How it makes money:** sells the machines that find defects and measure features on wafers, masks and packages, so chip
  makers can raise yields. Plus service contracts on a large installed base (~23% of revenue, +14% a year). [Fact: Q1 FY2027
  release; Reference: Panabee summary of the FY2026 10-K]
- **Why it is great:** the leader in process control by a wide margin. Net margin 21–36% every year for 10 years, no loss year,
  worst EPS fall 16% (FY2024). Almost no capital needed: capex ~3% of revenue, free cash flow ~94% of net income FY2022–26.
  [Fact: Webull]
- **Management:** CEO Rick Wallace (since 2006). Returns nearly all free cash: FY2026 dividends $1.06B + buybacks $2.12B on
  $4.83B profit; shares down 16% since FY2020. Dividend per share up every year ($0.33 → $0.80, FY2020→26). ~$8.8B buyback
  authorization left. [Fact: Webull; Reference: sec-api summary of the Q1 FY2027 10-Q]
- **Biggest risks:** China was 29.8% of FY2026 revenue and 34.5% of Q1 FY2027 (mature-node foundry and logic); new US export
  rules could cut that. Chip capex is running hot (2026 looks like a cycle peak in the industry study). The largest customer was
  21% and the second 13% of Q1 FY2027 revenue. [Reference: sec-api; Inference]
- **Valuation:** normal owner earnings ~$4.96B vs EV ~$195B (39×, 2.5% yield). Intrinsic ~$99, buy price **$63**. Expected
  return at $147 is about 0% a year. **Watch.**

## 1. How the business makes money

### 1.1 Products, customers
Semiconductor process control (wafer and reticle inspection, metrology, data analytics) is the core, plus specialty
semiconductor process (etch/deposition tools for specialty chips) and PCB/display tools from the 2019 Orbotech purchase.
Customers are TSMC (over 10%), Samsung, Intel, memory makers and Chinese foundries. [Reference: Panabee; Inference]

### 1.2 Revenue and profit (USD millions, Webull)

| Fiscal year (June) | Revenue | Net income | Net margin | ROE (start equity) | FCF / NI |
|---|---|---|---|---|---|
| 2017 | 3,480 | 926 | 26.6% | — | 104% |
| 2019 | 4,569 | 1,156 | 25.3% | 71% | 89% |
| 2020 | 5,806 | 1,217 | 21.0% | 46% | 134% |
| 2021 | 6,919 | 2,078 | 30.0% | 78% | 94% |
| 2022 | 9,212 | 3,322 | 36.1% | 98% | 90% |
| 2023 | 10,496 | 3,387 | 32.3% | 242% | 98% |
| 2024 | 9,812 | 2,762 | 28.1% | 95% | 110% |
| 2025 | 12,156 | 4,062 | 33.4% | 121% | 92% |
| 2026 | 13,579 | 4,831 | 35.6% | 103% | 78% |
| Q1 FY2027 | 4,136 | 1,549 | 37.4% | — | — |

FY2018 net income excludes the one-off $391M US tax reform charge. FY2026 free cash was lower because inventory and
receivables grew with sales. Q2 FY2027 guide: revenue $4.7B ± $0.2B, GAAP EPS $1.41 ± $0.11, so the run rate is now ~$18B a
year, a third above FY2026. [Fact: Webull; Q1 FY2027 release]

### 1.3 Drivers
More process steps per chip (gate-all-around transistors, backside power, high-bandwidth memory and advanced packaging all add
inspection and measurement steps), so process control has grown faster than total equipment spending. Service grows with the
installed base and tool use. [Inference; Reference: StockStory on the Q1 FY2027 call]

### 1.4 Capital needs
Very light: capex $376M (2.8% of revenue) in FY2026, about equal to D&A. Owner earnings are close to net income. [Fact: Webull]

## 2. Industry and competitive position

Of the big four equipment makers (ASML, KLA, Lam, Applied), none lost money in 10 years; KLA has the highest returns on
capital. In inspection and metrology its rivals (Applied, Hitachi High-Tech, Onto, Nova, Camtek) are much smaller in the core
wafer-inspection market. [Fact: industry study; Inference]

**Moat:** a decade-plus lead in optics, algorithms and the defect data chip makers rely on; a new fab qualifies each step on
a KLA tool, and switching risks yield. [Inference]

**Bad years:** FY2020 (net margin 21%, Orbotech amortization and COVID), FY2024 (memory slump, EPS −16%). Still well
profitable both times. [Fact: Webull]

## 3. Management and capital allocation

- Pays out most profit: dividends + net buybacks were 83% of net income over 10 years; some buybacks were funded with debt
  (FY2022: $3.9B of buybacks against $3.2B of new bonds). Debt $5.7B against $4.7B cash and investments — fine for a business
  that makes ~$5B a year. [Fact: Webull; Q1 FY2027 release]
- Orbotech (2019, ~$3.4B) brought goodwill and intangibles; PCB/display has been the weak part. [Fact: Webull; Inference]
- TODO: proxy statement — pay, share-based pay size, board.

## 4. Financials and owner earnings

- **ROE is not a useful test here.** Because KLA hands back more than it keeps and borrowed to buy back shares, equity is small
  ($6.3B on $4.8B profit), so ROE reads 95–242%. On equity plus net debt (invested capital ~$6.1B at the start of FY2026)
  the after-tax operating return is ~80%. Either way it is far above our 15% floor. [Computed]
- **Retained earnings test:** FY2021→FY2026 net income rose $2.75B on $2.52B kept = 109 cents per $1; FY2017→FY2026, 88 cents.
  Passes. Caveat: net debt rose ~$3B over the decade, so part of the growth was paid for with borrowed money, not only
  retained profit. [Computed; Inference]
- Earnings quality: cash from operations ran 0.86–1.46× net income; free cash ~94% of net income FY2022–26. [Fact: Webull]

## 5. Red flags

- No accounting or honesty issues found in this lean pass. [Inference]
- **China export rules:** China ~30% of sales, rising to 34.5% last quarter; mostly mature-node customers. The BIS "Affiliates
  Rule" was suspended for one year until November 2026; the proposed MATCH Act would also limit servicing tools at SMIC, CXMT,
  YMTC, Hua Hong and Huawei. Some China-bound shipments were held by US Customs (10-K). A hard cut could take a third of sales
  away for a while. [Reference: sec-api summary; industry study]
- **Cycle:** the industry study calls 2026 a chip-cycle peak (memory prices +345%). KLA is guiding up for "the next several
  quarters", but equipment orders fall when chipmakers pause. [Reference; Inference]
- **Customer concentration:** top customer 21% of Q1 FY2027 revenue (likely TSMC). [Reference: sec-api]
- **Price swings:** 52-week range $116–$307; the stock is down 52% from its high. [Fact: Webull]

## 6. Valuation

- **Normal earnings, not peak:** run rate ~$18B revenue at a 36–37% net margin. We assume normal revenue ~$15.5B (about 15%
  under the run rate, 14% over FY2026) at the 10-year average net margin of ~31% = $4.8B, plus ~$0.16B after-tax interest
  (debt is in EV) = **$4.96B owner earnings**, ~$3.78 a share. [Inference]
- Growth 11% a year for 5 years, 8% for 5, then 4%; discount 10% → **intrinsic ~$99**. [Guess]
- 20% a year test: 90% of owner earnings paid out (FCF/NI history), exit at 20× in 5 years → **highest price $63**. After a
  35% margin of safety the intrinsic gives $65. Buy price is the lower: **$63**. [Computed: valuation.md]
- At $147 the expected return is ~0% a year (EV/OE 39×). At $63 the stock would be ~17× normal earnings.
- **What would prove me wrong:** if ~$18B revenue at 36% margin is the new normal (OE ~$6.6B), the 20%-price rises to about
  $85 — still far below $147. Sensitivity (growth 7–15%, exit 14–26×): $41–93 (valuation.md).

## 7. Decision

**Watch, buy price $63.** The best business among the chip-tool makers, with very high returns on capital and almost no
capital needs, but today's price already pays for several more boom years. A big China cut or a capex slowdown is what could
bring the price toward $63–85. Review after Q2 FY2027 results (late January 2027) and any new China export rule. [Inference]

## TODO
- Read the FY2026 10-K: segment split, China detail, the held shipments, share-based pay.
- Check FY2017–2026 yearly numbers against the 10-K (Webull used).

## Sources
- Webull annual and quarterly statements, price 2026-12-18.
- KLA Q1 FY2027 earnings release, 2026-10-28 (Morningstar/PR Newswire copy).
- [Reference] sec-api.io analysis of the Q1 FY2027 10-Q (China 34.5%, Taiwan 24.7%, top customers 21%/13%, buyback $8.81B).
- [Reference] Panabee summary of FY2026 results (China 30%, services 23%, TSMC >10%).
- [Reference] StockStory, Q1 FY2027 call (services +14%, "sequential growth for the next several quarters").
- [Reference] FMP / Barchart, 10-for-1 split June 2026.
