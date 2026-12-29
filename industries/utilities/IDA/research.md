# IDA — IDACORP, Inc.

> **Current buy price: $50.25** (2026-12-29: fair value $67.00 less a 25% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | utilities |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $67.00 (10% discount rate) |
| Buy price (USD/share) | **$50.25** (price $135.61 on 2026-12-17) |
| Risk / margin of safety | Low / 25% |
| ROE on start-of-year equity (5y avg) | 9.7% (FY2021–25); 9.3–10.0% every year for 10 years |
| $ earned per $1 retained (5y) | $0.11 (2020–25, fails); return on all new equity 8% |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Lean deep dive. Numbers: SEC EDGAR companyfacts unless noted.

## 0. Thesis summary

- **How it makes money:** Idaho Power, the regulated electric utility for southern Idaho and part of Oregon, with a large
  hydro fleet on the Snake River. [Fact: 10-K Item 1]
- **Tailwind:** customers +2.2% in the year to Sept 2026 (~15,000), plus large new loads (one large contract customer started
  paying 1 June 2026; chip plant and data centres in the area [Reference]). EPS 2026 guide raised to $6.40–6.50 (9M $5.76 vs
  $5.13). [Fact: Q3 2026 release]
- **The catch:** the most predictable ROE in the table (always ~10%) means growth only comes from building more: capex
  jumped from ~$300m a year to $1,179m (2025) and $1.3–1.5B (2026), and shares rose from 51m to 55m in two years. Return on new
  equity only 8%. [Fact: SEC data; Q3 2026 release]
- **Risks:** a 2027 rate case and heavier funding needs [Reference: Q3 coverage]; drought cuts cheap hydro; wildfire liability
  in the West.
- **Valuation:** EPS $6.45, price 21x. Expected return at $135.61 about 5%/yr. **Watch at $50.25.**

## 1. Business and moat

Single-state legal monopoly, low-cost hydro, a constructive Idaho regulator; EPS rose every year 2014–25 ($3.85 → $5.90).
Moat = franchise; not a high-return business. [Fact: SEC data; Inference]

## 2. Management and red flags

CEO Lisa Grow since 2020 [Reference]. Conservative; no scandal found. TODO: need 10-K note on wildfire mitigation plan and
any Idaho wildfire liability law.

## 3. Retained earnings and ROE

Fails ($0.11 per $1) — the regulator holds it to ~10%. [Fact: SEC data via valuation.md]

## 4. Valuation (tools/valuation.py, earnings / P/B model)

EPS $6.45, growth 7% then 5%, ROE 10%, exit P/B 1.75x (~17x year-5 EPS), discount 10%. Intrinsic $67.00 → after 25% MOS
$50.25; price for 20%/yr $74.06. **Buy price $50.25.**

## 5. Decision

**Watch, buy price $50.25.** Fast-growing territory, but shareholders earn a capped 10% on all the new money.
