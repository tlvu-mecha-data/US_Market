# WSM — Williams-Sonoma, Inc.

> **Current buy price: $90.33** (2026-12-29: fair value $129.04 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | retail (specialty: home furnishings; retail study row 62g) |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $129 |
| Old buy price, before 2026-12-29 (USD/share) | **$87** (price $180.30, Webull close 2026-12-17; ~$184.87 intraday 2026-12-18) |
| Risk / margin of safety | Medium / 30% |
| ROE on start-of-year equity (5y avg) | 59% (FY2022–26: 68%, 68%, 56%, 53%, 51%); inflated by buybacks |
| $ earned per $1 retained (5y) | 46c FY2021–26 (pass) |

> Labels: **[Fact]** with a source · **[Inference]** ours · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass. Year labels follow Webull (FY2026 = WSM "fiscal 2025", ended 1 Feb 2026).
> Annual and quarterly numbers from Webull; tariff refunds, buybacks, SBC, cash, inventory and guidance from WSM's Q3 fiscal
> 2026 results release (19 Nov 2026). sec.gov / data.sec.gov blocked from Duet. TODO: read 10-K Items 1A/3 and proxy.
> Plain-English write-up for Murphy (Claude Doc "Williams-Sonoma (WSM) deep dive"): https://claude.ai/artifact/UVfXXBnq57Eq8NxhQ6BfNQ

## 0. Thesis summary

- How it makes money: designs and sells its own-brand furniture and housewares (Pottery Barn, West Elm, Williams Sonoma,
  PB Kids/Teen, Rejuvenation), bought direct from factories; most sales online, 517 stores (1 Nov 2026). [Fact: release]
- Why it is great: operating margin 16–18.5% since FY2022 with no debt; ROE 51–68%; 46c of extra yearly profit per $1 kept.
- Management: CEO Laura Alber; returns ~100% of profit (dividends + buybacks), share count −25% FY2019–26. [Fact: Webull]
- Biggest risk: margins are double the pre-2020 level (8–9%); furniture tariffs, freight and a long housing slump.
- Valuation: ~22x normal owner earnings at $180.30; buy price $87; ~1%/yr expected on our normal case.

## 1. Sales, profit, returns (USD millions; Webull year labels) [Fact: Webull]

| Year | Revenue | Op. margin | Net income | Start equity | ROE |
|---|---|---|---|---|---|
| FY2017 | 5,084 | 9.3% | 305 | — | — |
| FY2018 | 5,292 | 8.6% | 260 | 1,248 | 21% |
| FY2019 | 5,672 | 7.7% | 334 | 1,204 | 28% |
| FY2020 | 5,898 | 7.9% | 356 | 1,156 | 31% |
| FY2021 | 6,783 | 13.4% | 681 | 1,236 | 55% |
| FY2022 | 8,246 | 17.6% | 1,126 | 1,651 | 68% |
| FY2023 | 8,674 | 17.3% | 1,128 | 1,664 | 68% |
| FY2024 | 7,751 | 16.1% | 950 | 1,701 | 56% |
| FY2025 | 7,712 | 18.5% | 1,125 | 2,128 | 53% |
| FY2026 | 7,807 | 18.1% | 1,088 | 2,142 | 51% |

Diluted EPS (split-adjusted) $2.03 FY2019 → $8.84 FY2026. Payout (dividends + buybacks) 91% average, 107% FY2026.

## 2. Fiscal 2026 so far (year ends 31 Jan 2027) [Fact: Q3 release, Webull]

- Q3 (to 1 Nov 2026): revenue $1,991m (+5.8%), comps +5.1% (all four brands positive, West Elm +7.0%), GAAP op margin
  18.9%, non-GAAP 17.4%. GAAP gross margin 47.6% vs 46.2% excluding the refund (46.1% a year ago).
- IEEPA tariff refunds: $197.0m booked year to date (Q2 ~$168m, Q3 $29.3m), substantially all of the $197.8m claim collected.
  One-off; excluded from normal earnings.
- Year to date: buybacks $450.7m, dividends $265.2m, SBC $97.5m (vs $77.2m). Cash $991.6m, no debt. Inventory $1.64bn (+7.3%).
- Guide reiterated: revenue +4.7–7.2% (~$8.17–8.37bn), comps +4–6.5%, non-GAAP op margin 17.8–18.2%, tax ~26%.
- Stock fell ~14% on results day (in line, not raised, after trading ~26x forward EPS) [Reference: TIKR]; $260 → $180 since.

## 3. Tariffs, housing and peak margins [Inference unless marked]

- **Peak margins?** Partly. 8–9% FY2017–20 vs 16–18.5% FY2022–26. Margin held 16.1% in FY2024 while revenue fell 11% in the
  housing slump, so much of the gain looks structural (online mix, fewer markdowns, supply chain). But 18% is the record, so we
  normalise at 15.5%.
- **Tariffs:** Section 232 tariffs on imported upholstered furniture, cabinets and vanities from Oct 2025 [Reference: Simply
  Wall St, Oct 2025]; core Pottery Barn / West Elm categories. Margin held near 18% so far via sourcing shifts and pricing; the
  release lists the ability to mitigate tariffs as a risk. Oil-driven freight cost took ~50bp in Q3 [Reference: TIKR].
- **Housing:** revenue fell from $8.67bn (FY2023) to $7.71bn (FY2025) and grew only 1% in FY2026; growing again in 2026
  (+5.8% in Q3). A long housing slump would keep growth near 0–3%.

## 4. Valuation (tools/valuation.py, `valuation.md`)

- Normal owner earnings $925m (unlevered): $8.27bn × 15.5% op margin, 25.5% tax, less ~$30m capex above D&A. Today ~$1.08bn.
- EV $20.7bn at $180.30 (excess cash $692m after $300m operating cash) → **22.4x normal OE** (~19x today's).
- Intrinsic $129 (4% growth 10 years, 3% terminal, 10% discount); × 0.7 = $90; 20%-a-year price $87 (exit 15x) → **buy $87**.
- Expected return at $180.30: ~1%/yr (normal case); ~9%/yr only if 18% margins and today's multiple both hold.

## 5. Issues and risks

- No serious red flags found. [Reference] FTC civil penalty (~$3m, 2024) over "Made in USA" claims on imported goods; small,
  but noted for honesty. TODO: confirm in the 10-K.
- Rising stock pay (SBC +26% year to date). Inventory growing faster than sales.
- Discretionary, big-ticket, housing-linked; tariff policy can change quickly.

## 6. Decision

**Watch, buy price $87** (price $180.30; needs ~52% fall). Excellent business, no debt, passes the 20c test, but priced for
peak margins. Review on fiscal 2026 results (mid-March 2027, fiscal 2027 guide) or if the price nears $100.
