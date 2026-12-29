# ISRG — Intuitive Surgical, Inc.

> **Current buy price: $202.82** (2026-12-29: fair value $289.74 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | medical_devices |
| Exchange | Nasdaq |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $290 (bear ~$233 if growth is 9% then 7%; bull ~$361 at 17% then 11%) |
| Buy price (USD/share) | **$203** (price $410.22, Webull close 2026-12-17) |
| Risk / margin of safety | Medium / 30% |
| ROE on start-of-year equity (5y avg) | 15.9% (FY2021–25: 17.5%, 11.1%, 16.3%, 17.5%, 17.4%); ~28% on equity excluding the ~$9B cash pile |
| $ earned per $1 retained (5y) | 27 cents (company total, FY2020→FY2025); ~22 cents per share. Passes the 20c hurdle |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), following the repo rules. Lean pass; TODOs at the end. **Numbers:** data.sec.gov was
> blocked from this session again, so yearly figures are Webull's annual statements; the key 2024–2026 lines (revenue, SBC,
> EPS, cash, settlement, buybacks) were checked against Intuitive's own 8-K earnings releases on sec.gov and match.

## 0. Thesis summary

- **How it makes money:** sells the da Vinci surgical robot (and the Ion lung-biopsy robot), then instruments and accessories
  used in every operation plus a service contract on every robot. FY2025 revenue $10.06B: instruments and accessories ~$6.02B
  (60%), systems ~$2.47B (25%), service ~$1.57B (16%). About three quarters of revenue recurs with procedures. [Fact: 8-K Q4 2025]
- **Why it is good:** ~3.15m da Vinci procedures in 2025 (+18%), installed base 12,094 robots at Sep 2026 (+12%). Net margin
  21–31% every year for 10 years, no debt, ~$6.8B of cash and bonds. [Fact: 8-K Q3 2026; Webull]
- **Management:** CEO Dave Rosa (since July 2025, took over from Gary Guthart, who became executive chair), CFO Jamie Samath.
  Conservative balance sheet; buybacks stepped up in 2026 ($2.94B in Q3 alone). [Fact: 8-K Q3 2026] [Reference: call participants]
- **Biggest risks:** US procedure growth slowing every quarter (16% → 10% in a year), bariatric surgery shrinking for 7+ quarters
  (GLP-1 drugs), new robot rivals (Medtronic Hugo, J&J Ottava), China price caps, tariffs on Mexico-made instruments, and the
  $450m antitrust settlement whose conduct terms may open instruments and repairs to third parties from 2027. [Fact/Reference]
- **Valuation:** 2026E normal owner earnings ~$3.2B vs EV ~$138B (43×, 2.3% yield). Intrinsic ~$290, buy price **$203**.
  Expected return at $410 is about 5.5% a year. **Watch.**

## 1. How the business makes money

### 1.1 Products, customers, channels
da Vinci multiport systems (Xi, X, and da Vinci 5 since 2024), da Vinci SP (single port), Ion for lung biopsy. Customers are
hospitals and surgery centres worldwide; the US is ~62% of da Vinci procedures [Reference: Finsee Q3 2026]. Main procedures:
general surgery (hernia, colorectal, cholecystectomy, bariatric), gynaecology, urology, thoracic. [Inference from company material]

### 1.2 Revenue mix

| | FY2025 | 9M 2026 | Source |
|---|---|---|---|
| Instruments and accessories | ~6,020 (60%) | 5,218.7 (60%) | 8-K Q4 2025, Q3 2026 |
| Systems | ~2,470 (25%) | 2,104.8 (24%) | same |
| Service | ~1,570 (16%) | 1,388.3 (16%) | same (FY2025 by difference) |
| **Total** | **10,064.7** | **8,711.8** | |

About half of new robots go out on operating leases (872 of 1,721 in 2025), 29% are usage-based (Intuitive is paid per
procedure). That makes system revenue more recurring but ties up the company's own capital in the robots. [Fact: 8-K Q4 2025]

### 1.3 Drivers
Procedures × instrument revenue per procedure (~$1,800–1,900) + robots placed + service per robot. da Vinci 5 sells at a higher
price and brings force-feedback instruments. Offsets: the Extended Use Program lowers cost per use of instruments from 2027, and
China's national price framework for robotic surgery. [Fact: 8-K; Reference: Finsee]

### 1.4 Capital needs
Capex was high in 2023–24 (~$1.1B a year, new campus and plants), $540m in 2025, ~$330m in 9M 2026. Leased robots, inventory and
receivables absorb cash as it grows: working capital used $1.27B in 2025. Free cash after SBC was ~60% of net income in 2025.
[Fact: Webull cash flow] [Inference]

## 2. Industry and competitive position

### 2.1 Industry
Tailwind: ageing population, robotic share of soft-tissue surgery still rising outside the US. 2026 headwinds: GLP-1, ACA subsidy
expiry, China price caps, tariffs. See `../_industry.md`.

### 2.2 Peers (from `../_industry.md`, Webull, [Reference] until checked per company)

| Metric | ISRG | SYK | RMD | BSX |
|---|---|---|---|---|
| Net margin 5y | 27% | 13% | 24% | 10% |
| ROE (start equity), 5y | 16% (≈28% ex cash) | 16% | 26% | 8% |
| Debt/assets | 0.12 (no borrowings) | 0.53 | 0.27 | 0.44 |
| P/E | ~52 | ~35 | ~23 | ~23.5 |

### 2.3 Moat
Wide moat [Inference]: 25+ years and ~17m+ procedures of clinical data, 12,000+ robots installed, tens of thousands of surgeons
trained on the console, hospitals' programmes built around it, and instruments that work only on da Vinci. Switching a hospital
costs years of retraining. Evidence: margins never below ~21% net through COVID (2020) and the 2022 cost squeeze. [Fact: Webull]
Threats: Medtronic and J&J launching soft-tissue robots, Chinese local robots, and the settlement's conduct terms (third-party
reprocessed instruments and repairs may become easier). The moat is narrowing at the edges, not broken. [Inference]

### 2.4 Bad years
2020 (COVID): revenue −3%, net income −23%, still a 24% net margin. 2022: net income −22% on cost inflation and China lockdowns.
No losses in the record. [Fact: Webull]

## 3. Management and capital allocation

- No dividend. Buybacks: $2.37B in 2022, $1.95B net in 2025, ~$4.1B in 9M 2026 (7.8m shares for $2.94B in Q3 at ~$377). Before
  2025 buybacks barely offset stock grants. Diluted shares 351.6m in Q3 2026, −2.8% year on year. [Fact: 8-K Q3 2026; Webull]
- SBC is a real cost: $676.8m (2024), $788.1m (2025), $632m in 9M 2026, about 7–8% of revenue. Counted in owner earnings. [Fact: 8-K]
- Antitrust: $450m class-action settlement in Q3 2026, no admission of wrongdoing, plus agreed "injunctive relief" (terms not in
  the release; court approval pending). [Fact: 8-K Q3 2026]
- Guidance record: 2026 procedure growth guided 13–15% in January, narrowed to 14–15% in October (top cut from 15.5%). [Fact; Reference: Bloomberg]
- TODO: proxy (insider stakes, pay metrics); settlement court filing for the conduct terms.

## 4. Financials and owner earnings

### 4.1 Summary (USD millions)

| Year | Revenue | Operating profit | Margin | Net income | Equity (end) | ROE (start equity) | Diluted EPS |
|---|---|---|---|---|---|---|---|
| 2019 | 4,479 | 1,375 | 31% | 1,379 | 8,264 | 20.7% | 3.85 |
| 2020 | 4,358 | 1,050 | 24% | 1,061 | 9,732 | 12.8% | 2.94 |
| 2021 | 5,710 | 1,821 | 32% | 1,705 | 11,901 | 17.5% | 4.66 |
| 2022 | 6,222 | 1,577 | 25% | 1,322 | 11,042 | 11.1% | 3.65 |
| 2023 | 7,124 | 1,767 | 25% | 1,798 | 13,308 | 16.3% | 5.03 |
| 2024 | 8,352 | 2,349 | 28% | 2,323 | 16,434 | 17.5% | 6.42 |
| 2025 | 10,065 | 2,946 | 29% | 2,856 | 17,824 | 17.4% | 7.87 |
| 9M 2026 | 8,712 | 2,420 (after $450m settlement) | 28% | 2,162 | 15,986 (Sep) | — | 6.07 (non-GAAP 8.30) |

Sources: Webull annual and quarterly statements; 2025 GAAP EPS $7.87 and non-GAAP $8.93, 9M 2026 EPS from 8-K releases.

### 4.2 Earnings quality
Net income includes interest income on the cash pile ($366m pre-tax in 2025). Non-GAAP figures add back SBC; we do not. Q3 2026
GAAP is cut by the $450m settlement ($0.99 a share after tax) and helped by $28m of tariff refunds. Operating cash flow ≥ net
income in most years. [Fact: 8-K]

### 4.3 Retained earnings test and returns
- Company total FY2020→FY2025: kept $6.6B (net income less net buybacks), net income rose $1.80B → **27 cents per $1**. Per share:
  book value per share $27.56 → $50.19 (+$22.63, mostly kept earnings and stock grants), EPS $2.94 → $7.87 (+$4.93) → **22 cents**.
  Passes the 20c hurdle. [Inference from Webull]
- ROE looks modest (16%) because about half of equity is cash and bonds earning ~4%. On operating equity (~$8.8B at end-2025)
  after-tax operating profit of ~$2.5B is ~28%. [Inference]

### 4.4 Balance sheet
No borrowings. Cash and investments $6.80B at Sep 2026 (down from $9.03B at end-2025 after buybacks). The $450m settlement is
still to be paid; we treat it as debt. [Fact: 8-K Q3 2026]

## 5. Red flags
- Antitrust class action settled for $450m; the conduct terms are unknown and may lower instrument revenue per procedure.
- Slowing US procedures five quarters running. - Rising competition. - Tariff exposure (Mexico, Germany).
- No accounting red flags found in this pass. Not on the too-hard list: the business is easy to understand and predictable within
  a range. [Inference]

## 6. Valuation

Normal owner earnings (unlevered, net cash): 2026E revenue ~$11.95B (9M $8.71B + Q4 ~$3.24B [Guess]); operating profit
excluding the settlement and Q2/Q3 one-offs ~$3.83B (~32% margin, after SBC) [Inference from Webull quarters]; tax ~16% →
**~$3.2B**. Interest income left out because cash is subtracted from EV. Growth 13% a year for 5 years (procedures +13–15% guided,
slowing; extended-use pricing from 2027), 9% for 5 more, 4% after; 10% discount rate; exit 28× owner earnings after 5 years;
60% of owner earnings free for buybacks or cash; margin of safety 30%.

| Case | Growth yrs 1–5 / exit multiple | Highest price for 20%/yr |
|---|---|---|
| Bear | 9% / 22× | ~$162 |
| **Base** | **13% / 28×** | **$229** |
| Bull | 17% / 34× | ~$315 |

- Intrinsic value $290; after 30% margin of safety **$203**. Highest price for 20% a year $229. **Buy price $203** (lower of the two).
- At $410.22: EV ~$138B = 43× normal owner earnings; expected return about **5.5% a year**. Even the bull case needs the price to
  fall to ~$315 for 20% a year. See `valuation.md`.

## 7. Decision
**Watch, buy price $203.** The best business in medical devices and one of the best in the repo, but the price ($410) already pays
for many years of strong growth. The 52-week low was $328.57; a fall to the low $200s would need a real scare (a bad settlement
outcome, a rival winning share, or a market crash). Revisit after the FY2026 10-K (Feb 2027), the 2027 procedure guidance and
the settlement's court filing.

What would change it: US procedure growth steadying at 12%+ with stable instrument pricing (raise the buy price toward ~$250),
or proof that rivals and reprocessors are taking instrument revenue (lower it).

## TODO
- Check FY2018–FY2023 figures and SBC for those years in the 10-Ks (SEC data blocked from this session).
- Settlement conduct terms (court filing); Extended Use Program pricing for 2027.
- Lease liabilities, segment of revenue by US / outside US (10-K FY2025 notes).
- Proxy: insider stakes, pay metrics.

Plain-English write-up for Murphy (Claude Doc): https://claude.ai/artifact/EfT9P2oZHARdoxFN462Evy
