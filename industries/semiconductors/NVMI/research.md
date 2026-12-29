# NVMI — Nova Ltd.

> **Current buy price: $140.10** (2026-12-29: fair value $215.54 less a 35% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | semiconductors (metrology: measurement tools for chip fabs) |
| Exchange | NASDAQ (and TASE); Israeli company, files 20-F |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value | $216 |
| Buy price | **$140** (price $322.49, Webull 2026-12-18; previous close $330.25) |
| Risk / margin of safety | Medium-high / 35% (Israel, China export rules, few large customers, chip-equipment cycle) |
| ROE on start-of-year equity (5y avg) | 26% (2022–26E: 30%, 23%, 25%, 28%, 25%) while holding ~$1.8B cash |
| $ earned per $1 retained | 35.5 cents over 2021→2026E (passes). Part of the gain is interest on cash (~$50M/yr) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified · **[Guess]**.
> Deep dive done in Duet (2026-12-18). Lean pass. **Numbers:** data.sec.gov was blocked from this session, so yearly figures are
> Webull's annual statements (calendar fiscal year). Q3 2026 revenue, net income, cash, notes and the Q4 guide were checked against
> Nova's earnings release of 2026-11-05 and match (EPS: release $2.64 vs Webull $2.61, share-count basis). **FY2026E** = Q1–Q3
> actual + Q4 guide midpoint (revenue $310M, GAAP EPS $2.855). Plain-English doc: https://claude.ai/artifact/URNkpWi9JQiK2yVDGiRfvD

## 0. Thesis summary

- **How it makes money:** sells optical, X-ray and chemical metrology tools that measure layer thickness, shape and material
  after each fab step, plus service and upgrades on the installed base. Customers: memory makers, logic foundries, packaging
  houses (OSATs). [Fact: 20-F summary; Reference: Q3 2026 call]
- **Why it is good:** revenue $251M (2018) → $1,088M (2026E), ~20%/yr. Net margin rose from 16–18% (2019–20) to 29–31%
  (2025–26E). ROE on start equity 23–30% every year since 2021. In the 2023 downturn revenue fell only 9% and profit held.
  [Fact: Webull]
- **Tailwind:** each node needs more measuring; CEO says gate-all-around needs ~30% more tools; HBM and advanced packaging add
  steps; services record. [Reference: Q3 2026 call summaries]
- **Balance sheet:** cash and investments ~$1.80B vs $750M 0% convertible notes due 2030 → ~$1.05B net cash. No dividend; small
  buybacks ($87M 2025, $38M 2026 YTD). [Fact: Q3 2026 release; Webull]
- **Valuation:** normal owner earnings ~$230M (normal revenue ~$1.0B × 27% operating margin × 85% after tax, interest income
  excluded because cash is taken out of EV). EV ~$9.5B = 41× normal OE. Expected return at $322 ≈ 1%/yr. [Inference]

## 1. Numbers (USD millions; Webull)

| Year | Revenue | Op. income | Net income | Net margin | Equity end | ROE (start equity) |
|---|---|---|---|---|---|---|
| 2018 | 251 | 60 | 54 | 21.7% | 281 | — |
| 2019 | 225 | 36 | 35 | 15.6% | 315 | 12.5% |
| 2020 | 269 | 56 | 48 | 17.8% | 372 | 15.2% |
| 2021 | 416 | 112 | 93 | 22.4% | 474 | 25.1% |
| 2022 | 571 | 150 | 140 | 24.6% | 587 | 29.6% |
| 2023 | 518 | 132 | 136 | 26.3% | 751 | 23.2% |
| 2024 | 672 | 188 | 184 | 27.3% | 928 | 24.5% |
| 2025 | 881 | 253 | 259 | 29.4% | 1,318 | 27.9% |
| 2026E | 1,088 | ~340 | 332 | 30.5% | ~1,610 | 25.2% |

- Cash from operations tracks net income (2025: $246M vs $259M); capex small ($28M 2025), about D&A. [Fact: Webull]
- 2025 equity +$390M vs NI $259M: APIC +$119M (convertible notes issued Sep 2025 with capped calls; share issues). [Inference]
- Non-operating income (mostly interest) $51M in 2025, ~$55M 2026E run rate. [Fact: Webull]

## 2. Valuation (tools/valuation.py → valuation.md)

- Normalized OE $230M; growth 12% (yrs 1–5), 8% (6–10), 3.5% terminal; discount 10%; exit 22× EV/OE; reinvestment ROIC 30%.
- Converts counted as $750M debt; shares 32.3M (31.8M outstanding + ~0.5M options/RSUs), not the 34.4M if-converted count.
- Intrinsic $216; after 35% MOS **$140**; 20%-return price $156 → buy price $140.
- Sensitivity: at 16% growth and 28× exit the 20%-return price is only $211.

## 3. Risks

- **China / export controls:** restrictions on shipments and service to some Chinese fabs; China has been a major demand source.
  Current China share not in the release; not checked. [Fact: 20-F risk factors]
- **Israel:** main operations and manufacturing; each product line relies on one manufacturing site. [Fact: 20-F risk factors]
- **Concentration:** four customers or territories each ≥10% of product revenue. [Reference: Q3 2026 call]
- **Cycle:** 2026 is a memory/packaging boom; equipment orders swing with fab capex.
- **Competition:** KLA and Onto are larger; a new XPS (materials metrology) entrant expected late 2027. [Reference: Q3 2026 call]
- **Converts:** ~2.6M possible shares (~8%) if price stays above conversion. [Inference from diluted share count]
- **New ERP** went live Jan 2026. [Fact: 20-F risk factors]
- Stock is −48% from its 52-week high ($615.99); no company-specific bad news found — sector selloffs. [Reference: news headlines]

## 4. What would change the view

- Price near $140 → buy.
- $1.1B+ revenue at 30%+ margin holding through a downturn → normal OE ~$280–300M, 20%-return price ~$180–200.
- Export ruling cutting off a large China customer, or loss of a top customer → lower buy price.

## 5. TODO

- Read full 20-F 2025: revenue by region and top customers, conversion price, buyback authorization.
- Review on Q4 2026 results (mid-Feb 2027) and the 2026 20-F.
