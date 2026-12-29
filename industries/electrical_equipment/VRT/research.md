# VRT — Vertiv Holdings Co

> **Current buy price: $75.14** (2026-12-29: fair value $125.23 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | electrical_equipment |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $125 (bear ~$94 at a 15% margin, bull ~$169 if today's ~24% margin lasts) |
| Buy price (USD/share) | **$75** (price $190.33, Webull close 2026-12-17) |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity (5y avg) | 28% (FY2021–25: 23%, 5%, 32%, 25%, 55%); ~60% on 2026E |
| $ earned per $1 retained (5y) | ~$1.10 per share (FY2021→FY2025; passes, but the data-centre boom did most of it) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), following the repo rules. Lean pass; TODOs listed at the end.

## 0. Thesis summary

- **How it makes money:** power (UPS, switchgear, busway, power distribution) and thermal (precision cooling, chillers, liquid
  cooling) equipment, racks, and service for data centres and telecom networks; ex-Emerson Network Power. Sales $10.2B in FY2025,
  Americas 62%, APAC 20%, EMEA 18%. [Fact: 10-K FY2025 Item 1]
- **Why it is good now:** sales $4.4B (2019) → $10.2B (2025) → ~$14.65B guided 2026; adjusted operating margin ~10% (2022) →
  20.4% (2025) → ~24% (2026E); ROIC ~32% in 2025; net cash; backlog $15.0B at Dec 2025, about a year of sales. [Fact: 8-K Q4 2025, Q3 2026]
- **Management:** CEO Giordano Albertazzi (since 2023), Executive Chairman Dave Cote (ex-Honeywell). They fixed the 2022 margin
  collapse and kept the balance sheet strong. [Fact: 10-K] [Inference]
- **Biggest risk:** one end market at a boom. 2022 showed margins can fall to ~4% (GAAP) when costs jump; AI data-centre spending
  can pause; the company stopped reporting orders from Q3 2026. [Fact/Inference]
- **Valuation:** normal owner earnings ~$2.0B vs EV $74B (37×). Intrinsic $125, buy price **$75**. Even if record margins last,
  value is ~$169, below the $190 price. Expected return at $190 about 3% a year. **Watch.**

## 1. How the business makes money

### 1.1 Products, customers, channels
Critical digital infrastructure: UPS and power distribution, switchgear and busway, precision air and liquid cooling (incl.
CoolTera, chillers), racks and enclosures, monitoring software and a large field service business. Customers: hyperscale and
cloud, colocation, "neocloud" AI builders, enterprise data centres, telecom, commercial and industrial. No customer above 10% of
sales disclosed. ~34,000 employees; ER&D $441.7m (4.3% of sales). [Fact: 10-K FY2025 Item 1]

### 1.2 Segments (FY2025)

| Segment | Net sales ($m) | Adjusted operating margin | Source |
|---|---|---|---|
| Americas | 6,386.3 | 26.8% | 8-K Q4 2025 |
| APAC | 2,019.2 | 11.0% | 8-K Q4 2025 |
| EMEA | 1,824.4 | 20.7% | 8-K Q4 2025 |
| Total | 10,229.9 | 20.4% (GAAP operating margin 17.9%) | 8-K Q4 2025 |

TODO: need the data-centre share of sales and product vs service split from the 10-K FY2025 notes.

### 1.3 Drivers and cost structure
Volume (data-centre MW built) × content per MW (rising with AI: liquid cooling, higher-power racks) × price. Management targets
30–35% incremental margins and says price minus cost stays positive in 2026 including tariffs. [Reference: Q3 2026 call]

### 1.4 Capital needs
Capex $220m in FY2025 (2.2% of sales), ~$430m in the first nine months of 2026 (new plants in the US, Slovakia, Ireland, Johor
Malaysia). Inventory up over 100% year on year at Q3 2026. Customer advances fund part of working capital; cash conversion ~95%
of adjusted net income in 2026E. [Fact: Webull cash flow; Reference: Q3 2026 call]

## 2. Industry and competitive position

### 2.1 Industry
Tailwind: AI and cloud data-centre build-out needs more power and cooling per rack. Cyclical: data-centre capex comes in waves,
and orders can be cut or deferred (10-K Item 1A). See `../_industry.md`.

### 2.2 Peers (5-year averages where available; from `../_industry.md`)

| Metric | VRT | ETN | HUBB | POWL |
|---|---|---|---|---|
| Operating margin FY2025 / 5y | 18% / ~12% | 17% / 16% | 21% / ~18% | 16% / 11% |
| ROE (start equity), 5y | 28% | 18% | ~25% | 28% |
| Net debt | net cash ~$0.8B | 1.5× | low | net cash |
| Record since | 2020 listing (2016 carve-out) | decades | decades | decades |

### 2.3 Moat
Narrow moat [Inference]: one of few suppliers with the full power + thermal + service package at hyperscale, a global service
network on a large installed base, and early work with chip makers on liquid cooling and higher-voltage power. Competitors are
strong and named: Schneider, Eaton, Legrand, Huawei, Delta, Stulz, Johnson Controls, Socomec [Fact: 10-K Item 1]. Evidence of
pricing power is recent (2023–26). In 2022 it could not pass on cost inflation: operating margin 3.9%. Analysts raised quality
and share-loss questions on the Q3 2026 call; the CEO said "We are not perfect." [Reference]

### 2.4 Cyclicality: results in bad years
FY2019–22 (before the AI wave): GAAP operating margin −2% to 5%, net losses in 2019–20, ROE 5% in 2022. A normal margin is far
below today's ~24%. [Fact: SEC data, Webull]

## 3. Management and capital allocation

- Platinum Equity bought the business from Emerson (2016), listed it via Goldman's SPAC with Dave Cote (Feb 2020); Platinum sold
  its last shares in Feb 2024, partly back to Vertiv ($600m buyback in 2024). [Fact: 10-K FY2025 Item 1; SEC data]
- Capital use FY2021–25: capex ~$0.7B, acquisitions ~$2.4B (E+I Engineering 2021 $1.2B, CoolTera 2023, Great Lakes, Waylay,
  PurgeRite 2025 ~$1.2B; UIG and King Environmental 2026), buybacks $0.6B, small dividend (now $0.10 a quarter), debt held at
  ~$2.9B. [Fact: SEC data "acq" line; 10-K; Q3 2026 call]
- SBC low: $46m (0.4% of sales). [Fact]
- Guidance record: raised 2026 guidance each quarter (sales guide $13.25–13.75B in Feb → $14.45–14.85B in Oct). Q2 2026 sales
  missed analyst estimates on project timing. [Fact: 8-Ks; Reference]
- Concern: from Q3 2026 it no longer shares order figures, so we see less of the cycle. [Reference: Q3 2026 call]
- TODO: proxy (insider stakes, pay targets).

## 4. Financials and owner earnings

### 4.1 Summary (USD millions)

| Year | Revenue | Operating profit (GAAP) | Margin | Net income | Equity (end) | ROE (start equity) | Diluted EPS |
|---|---|---|---|---|---|---|---|
| 2019 | 4,431 | −104 | −2% | −141 | −705 (predecessor) | n/a | n/a |
| 2020 | 4,371 | 214 | 5% | −327 | 512 | n/a | −1.07 |
| 2021 | 4,998 | 260 | 5% | 120 | 1,418 | 23% | 0.33 |
| 2022 | 5,692 | 223 | 4% | 77 | 1,442 | 5% | 0.20 |
| 2023 | 6,863 | 872 | 13% | 460 | 2,015 | 32% | 1.19 |
| 2024 | 8,012 | 1,367 | 17% | 496 | 2,434 | 25% | 1.28 |
| 2025 | 10,230 | 1,830 | 18% | 1,333 | 3,941 | 55% | 3.41 |
| 9M 2026 | 10,237 | 2,053 (pretax) | 20% | 1,652 | 5,502 (Sep) | — | 4.21 |

Sources: SEC companyfacts (repo CSV), Webull statements. 2026 guide: sales $14.65B, adjusted EPS $7.15, adjusted FCF $2.7B.

### 4.2 Earnings quality
GAAP net income in 2020 and 2024 includes large non-cash warrant revaluation losses (all warrants gone by end-2024). Adjusted
figures exclude amortisation of acquired intangibles (~$200m a year). Operating cash flow above net income every year since 2023.

### 4.3 Retained earnings test and returns
- Per share FY2021→FY2025: retained ~$2.81 (EPS 2021–24 $3.00 less dividends $0.20); EPS rose $3.08 → **~$1.10 per $1**. Passes
  the 20c hurdle easily, but the boom did most of it. [Inference]
- ROIC (adjusted op profit after 22% tax ÷ debt + equity − cash): ~4% (2022) → ~32% (2025) → ~58% (2026E). On tangible capital
  it is far above 100%. [Inference from SEC data]

### 4.4 Balance sheet
Debt $2.93B (term loan and secured notes), cash and short-term investments $3.71B at Sep 2026 → net cash ~$0.8B; management
reports net leverage −0.2×. Strong enough for a downturn. [Fact: Webull balance sheet; Reference: Q3 2026 call]

## 5. Red flags
- Stopped reporting orders (Q3 2026). - Quality questions on the Q3 2026 call. - Short public record, PE-sponsor history.
- No accounting red flags found in this pass; no material weakness disclosed in the 10-K FY2025 text read. [Fact]

## 6. Valuation

Normal owner earnings (unlevered, net cash): 2026E sales $14.65B × **normal adjusted margin 18%** (between ~10% in 2022 and 24%
now; Eaton's normal is ~21%) = $2.64B; tax 22% → $2.06B; less SBC after tax and capex above depreciation → **~$2.0B**.
Growth 12% a year for 5 years, 7% for 5 more, 3% after; 10% discount rate; exit 22× after 5 years; margin of safety 40%.

| Case | Normal OE | Intrinsic value/share |
|---|---|---|
| Bear (15% margin) | ~$1.5B | ~$94 |
| **Base (18%)** | **~$2.0B** | **$125** |
| Bull (record ~24% lasts) | ~$2.7B | ~$169 |

- After 40% margin of safety: **$75**. Highest price for 20% a year: $93. **Buy price $75** (lower of the two).
- At $190.33: EV $74.2B = 37× normal OE, 27× 2026E adjusted NOPAT; expected return ~3% a year. See `valuation.md`.

## 7. Decision
**Watch, buy price $75.** Great business today in a tailwind industry, but price assumes the boom and the record margins last
and keep growing. Revisit after the FY2026 10-K (Feb 2027) and the 2027 guidance.

What would change it: margins holding above 22% through a slower data-centre year, or the price falling toward $75–95.

## TODO
- Data-centre share of sales, service share, lease liabilities (10-K FY2025 notes).
- Exact warrant losses in 2020 and 2024.
- Proxy: insider stakes, pay targets.
- Backlog at Sep 2026 (not disclosed in the summaries read).
