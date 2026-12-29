# MPWR — Monolithic Power Systems

> **Current buy price: $427.03** (2026-12-29: fair value $656.97 less a 35% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | semiconductors (fabless power-management chips and modules) |
| Exchange | NASDAQ |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value | $657 |
| Buy price | **$427** (price $1,483.59, Webull 2026-12-18 intraday; close 2026-12-17 $1,539.97) |
| Risk / margin of safety | High / 35% (restated FY2024 + material weakness in internal control; investor suit; AI boom; Asian supply chain) |
| ROE on start-of-year equity (5y avg) | 27% (2022–26E: 35%, 26%, 23%*, 20%*, 29%*). *Equity includes ~$1.1–1.2B of deferred tax assets since 2024; without them ROE ~30–45% |
| $ earned per $1 retained | 78 cents over 2016→2026E; 118 cents over 2021→2026E (passes easily) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified · **[Guess]**.
> Deep dive done in Duet (2026-12-18). Lean pass; TODOs at the end. **Numbers:** data.sec.gov was blocked, so yearly figures are
> Webull's annual statements (calendar year). Q3 2026 revenue, net income, EPS, end-market split, buyback and the Q4 guide were
> checked against MPS's earnings release (SEC 8-K, exhibit 99.1, 2026-10-29) and match. Webull's FY2024 net income ($1,592M) is
> the **restated** figure (original $1,787M less $194.6M per the FY2025 10-K). **FY2026E** = Q1–Q3 actual + Q4 guide midpoint
> (revenue $1,350M) at ~22.5% net margin.

## 0. Thesis summary

- **How it makes money:** designs small, efficient power chips and power modules (the parts that turn a board's power into the
  exact voltages each processor needs). Chips are made by outside foundries; MPS owns its own process technology. Sells mostly
  through distributors (top three = 54% of 2025 revenue) into AI servers, storage/PCs, telecom, cars, industry, consumer.
  [Fact: FY2025 10-K; Q3 2026 release]
- **Why it is great:** revenue $389M (2016) → $2.79B (2025), 24.5% a year, with a profit every year, no debt, and net margin
  14% → 22–24%. ROE on start-of-year equity 15–35%. It keeps winning share with each product generation. [Fact: Webull]
- **Now a boom:** Q3 2026 revenue $1,202M (+63% a year); enterprise data (AI servers) $507M, +165%, now 42% of sales;
  communications +135%. Q4 guide $1,315–1,385M. [Fact: Q3 2026 release]
- **Issues found:** the FY2025 10-K restated FY2024 and all 2025 quarters (deferred tax on a one-off foreign tax incentive,
  −$194.6M) and reported a **material weakness** in internal control. An investor class action (CEO Michael Hsing and the former
  CFO named) says MPS downplayed problems with its AI chips that sent Nvidia to rivals; a judge let most of it proceed (May 2026).
  [Fact: FY2025 10-K; Reference: Bloomberg Law 2026-05-07]
- **Valuation:** normal owner earnings ~$820M vs EV ~$72B (88×, 1.1% yield). Intrinsic ~$657, buy price **$427**. Expected return
  at $1,484 about −1% a year. **Watch.**

## 1. How the business makes money

### 1.1 Products, customers
Q3 2026 by end market: enterprise data $507M (+165%), storage & computing $192M (+3%), communications $187M (+135%), automotive
$181M (+19%), industrial $71M (+29%), consumer $64M (−12%). 2025: three distributors were 26%, 18% and 10% of revenue; 92% of
revenue billed to customers in Asia (94% in 2024). [Fact: Q3 2026 release; FY2025 10-K]

### 1.2 Revenue and profit (USD millions, Webull)

| Year | Revenue | Net income | Net margin | ROE (start equity) | Capex / revenue | Dividend/share |
|---|---|---|---|---|---|---|
| 2016 | 389 | 53 | 13.6% | — | 10% | $0.80 |
| 2017 | 471 | 65 (117 before tax-reform charge) | 13.8% | 15% | 14% | $0.80 |
| 2018 | 582 | 105 | 18.1% | 20% | 4% | $1.10 |
| 2019 | 628 | 109 | 17.3% | 17% | 15% | $1.50 |
| 2020 | 844 | 164 | 19.5% | 21% | 7% | $1.90 |
| 2021 | 1,208 | 242 | 20.0% | 25% | 8% | $2.30 |
| 2022 | 1,794 | 438 | 24.4% | 35% | 3% | $3.60 |
| 2023 | 1,821 | 427 | 23.5% | 26% | 3% | $4.00 |
| 2024 | 2,207 | 481 normalized (1,592 reported) | 21.8% | 23% | 9% | $5.00 |
| 2025 | 2,790 | 621 | 22.3% | 20% | 6% | $6.24 |
| 2026E | 4,337 | 1,026 | 23.7% | 29% | 7% | $8.00 |

2024 reported net income includes a one-off ~$1.1B tax benefit (deferred tax asset booked for a foreign tax incentive; the
10-K cut it by $194.6M in the restatement); normalized = pre-tax $573M × 84%. Stock pay is large and already in these
profits: $106M in Q3 2026 alone (~9% of revenue). Shares grew 41.9M → 49.2M diluted (2016–26), about 1.6% a year.
[Fact: Webull; Q3 2026 release; Inference]

### 1.3 Drivers
Each new AI accelerator, server, car and factory needs more, and more precise, power stages. MPS's edge is its own process
(BCD) and packaging, which lets it put more power in less space at lower cost; it moves into a new market roughly every few
years (cars, then data center modules). Booms come with GPU build-outs; a 2024 setback with Nvidia shows a design slot can be
lost in one generation. [Inference; Reference: lawsuit coverage]

### 1.4 Capital needs
Fabless, so light: capex 3–15% of revenue, mostly test facilities (largest in Chengdu, China) and offices. Working capital
grows with sales (inventory $565M → $765M and receivables $256M → $462M in the first nine months of 2026). Cash from
operations was ~100% of net income over 2016–25; TTM to Q3 2026 it was $873M vs $897M net income, with capex $264M.
[Fact: Webull; FY2025 10-K]

## 2. Industry and competitive position

In the industry study MPWR scored as an excellent fabless grower (ROE 27–36%, margin never below 14%, EPS +30%/yr) and was the
top small/mid name to set a watch price on. Rivals in power: Infineon, Renesas (Intersil), Texas Instruments, Analog Devices,
Vicor, onsemi, plus Chinese makers. [Fact: _industry.md; Inference]

**Moat:** own process and packaging know-how, a 20-year record of design wins, and a habit of entering new markets. It is
narrower than TXN's: products last one to three product generations, and a big customer can switch at the next one.
[Inference]

**Bad years:** no losing year in the decade; 2023 revenue flat (+1.5%) and profit −2% in the chip downturn. [Fact: Webull]

## 3. Management and capital allocation

- Founder Michael Hsing has been CEO since 1997 and owns a meaningful stake [Reference]. No debt ever in the decade.
- Dividends since 2014, raised every year ($0.80 → $8.00 a share, 2016–26E). Buybacks: $640M in 2024 and $453M in Q3 2026, with a
  new $500M authorization (total $1B) in October 2026. Buying at 50–90× earnings does little for owners. [Fact: Webull; Q3 2026
  release; Inference]
- Heavy stock pay (~7–9% of revenue). [Fact: Q3 2026 release; Webull]
- TODO: proxy statement — pay, insider sales (the lawsuit calls executive sales "plausibly suspicious").

## 4. Financials and owner earnings

- **ROE:** 15–35% on start-of-year equity, 5-year average 27%. No debt behind it. Since 2024 equity includes ~$1.1–1.2B of
  deferred tax assets, which lowers ROE on paper; on tangible operating equity ROE is ~30–45%. [Computed; Webull]
- **Retained earnings test:** 2016→2026E: net income +$973M on ~$1,245M kept = **78 cents per $1** (passes). 2021→2026E: +$784M
  on $662M kept = **118 cents** (passes). Retained = net income − dividends − net buybacks; 2024 uses normalized net income.
  [Computed; valuation.md]
- Earnings quality: good cash conversion except 2022 (inventory build). [Fact: Webull]

## 5. Red flags

- **Restatement and material weakness (Feb 2026):** FY2024 and the 2025 quarters restated for an unintentional deferred-tax error
  on a one-time foreign tax incentive (tax benefit −$194.6M); material weakness in internal control over financial reporting.
  No cash effect described. Not a sign of dishonesty by itself, but it must be fixed. [Fact: FY2025 10-K; TODO: Item 9A and the
  auditor's opinion; whether it was remediated in the 2026 10-Qs]
- **Investor class action** (W.D. Washington, Judge Robart): says MPS and executives hid problems with AI power chips that led
  Nvidia, its largest end customer, to turn to rivals; insider sales "plausibly suspicious as alleged"; motion to dismiss mostly
  denied (May 2026). [Reference: Bloomberg Law 2026-05-07; Law360]
- **Asia and China:** 92% of revenue billed in Asia; wafers made in China, Taiwan, South Korea, Singapore; largest test site in
  Chengdu, China. Export rules or tariffs could hurt. [Fact: FY2025 10-K]
- **AI boom:** 42% of sales now AI/enterprise data, up 165% in a year. [Fact: Q3 2026 release]
- **Price swings:** 52-week range $902–$1,709. [Fact: Webull]

## 6. Valuation

- **Normal earnings, not boom:** 2025 revenue $2.79B grown at the 24% decade trend gives ~$3.46B for 2026; actual 2026E is $4.34B
  and the Q4 run rate ~$5.4B. Normal **$3.8B** × 22.5% net margin (2022–26E range 21.8–24.4%) = $855M, less ~$35M of capex that
  is upkeep → **$820M owner earnings**, ~$16.70 a share. No debt; ~$0.8B spare cash. [Inference]
- Growth 18% a year for 5 years, 12% for 5, then 3.5%; discount 10% → **intrinsic ~$657**. [Guess]
- 20% a year test: 60% of owner earnings paid out, exit at 35× in 5 years → **highest price $600**. After a 35% margin of safety
  the intrinsic gives **$427**. Buy price is the lower: **$427**. [Computed: valuation.md]
- At $1,484 the expected return is about −1% a year (EV/OE 88×). Even if today's boom ($4.3B at 24%, OE ~$1.0B) is the new
  normal and growth is 22% with a 41× exit, the 20%-price is ~$810–1,000 — still well below the market. [Computed; Inference]

## 7. Decision

**Watch, buy price $427.** One of the best growth businesses in chips: no debt, 24% a year growth for a decade, high returns,
and every $1 kept has earned far more than 20 cents. But the market prices it as if the AI boom never ends (88× normal
earnings), and two issues need watching: the restatement / material weakness and the investor suit about Nvidia. A chip
downturn or a lost AI socket has taken this stock down 40–50% before; that is when to look again. If the material weakness is
not fixed by the FY2026 10-K, or the suit uncovers dishonesty, move to **Too hard**. Review on Q4 2026 results and the FY2026
10-K (Feb 2027). [Inference]

## TODO
- FY2025 10-K Item 9A (what the weakness is, remediation, auditor's opinion) and Q3 2026 10-Q (is it fixed?).
- Revenue by country (China share) and the Chengdu facility's role; the size and terms of the foreign tax incentive.
- Proxy: pay, stock-pay size, insider sales; lawsuit class period and status.
- Check FY2016–2025 figures against the 10-Ks (Webull used).

## Sources
- Webull annual statements FY2016–2025, quarterly Q4 2025–Q3 2026, price 2026-12-18.
- MPS Q3 2026 earnings release, SEC 8-K exhibit 99.1 (2026-10-29): revenue $1,202.4M (+63.1%), GAAP NI $271.1M, EPS $5.51,
  SBC $106.3M, Q4 guide $1,315–1,385M, gross margin 55.2–55.8%, cash+investments $1,091M, buyback $453.4M, new $500M authorization.
- MPS FY2025 Form 10-K (company IR copy): restatement (−$194.6M FY2024 tax benefit), material weakness, distributor concentration
  (26/18/10%), Asia 92%, manufacturing locations.
- [Reference] Bloomberg Law 2026-05-07 and Law360 on the investor suit.
