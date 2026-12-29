# CEG — Constellation Energy Corporation

> **Current buy price: $62.86** (2026-12-29: fair value $104.76 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | utilities |
| Exchange | Nasdaq |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $104.76 (on normalised, not peak, earnings) |
| Buy price (USD/share) | **$62.86** (price $268.03 on 2026-12-17) |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity (5y avg) | 12.8% (FY2021–25; −1% in 2021–22, 34% in 2024) |
| $ earned per $1 retained (5y) | $0.66 (2020–25, passes but flattered by the 2022 low; not meaningful) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified.
> Lean deep dive. Numbers: SEC EDGAR companyfacts unless noted. Spun off from Exelon in Feb 2022.

## 0. Thesis summary

- **How it makes money:** sells power from the largest US nuclear fleet, plus Calpine's gas plants (acquired January 2026),
  to wholesale markets, businesses and homes. Not a regulated utility: profit depends on power and capacity prices and on
  contracts. [Fact: Q3 2026 release; 10-K]
- **Why it might be great:** nuclear is low-cost, always-on and carbon-free, which data centres want. 20-year deals: Microsoft
  (Crane restart), Meta (Clinton), Google (~890 MW plus a 2,700 MW 15-year agreement), Amazon (690 MW). Debt low before
  Calpine (1.0x EBITDA). [Reference: Q3 2026 release; Fact: SEC data]
- **Rule 8 (cyclical):** GAAP EPS −$0.49 (2022), $5.01, $11.89, $7.40 (2025); 2026 guide $12.50–12.80 adjusted. Today's profit
  rests on capped PJM capacity prices and high power prices. We normalise at $9.50 (~75% of 2026). [Fact: SEC; Inference]
- **Biggest risks:** power prices fall (new gas plants, policy); capacity price cap changes; Calpine added shares (diluted 313m
  → 354m) and debt (TODO: need post-Calpine net debt from the Q3 2026 10-Q); nuclear outages.
- **Valuation:** price 21x the 2026 guide, 28x normalised. **Watch at $62.86** — a price far away.

## 1. Business and moat

Moat = low marginal cost and licences that are nearly impossible to replicate (no new large US nuclear plants are cheap). But
prices are set by the market, so earnings swing. Reported operating cash flow was negative 2021–24 mainly because of how
collateral and receivables facilities are classified [Inference: TODO confirm in 10-K]; we use earnings instead.

## 2. Management and red flags

CEO Joe Dominguez since the 2022 spin-off; buybacks ($1.0B in 2023 and 2024) and a big all-in Calpine purchase. No scandal at
CEG found (the Exelon/ComEd Illinois bribery case predates the spin and sat with the utility side) [Reference].

## 3. Retained earnings and ROE

Too short and too cyclical a history to judge; ROE on new (post-Calpine) book is ~10–14%. [Fact: SEC data; Inference]

## 4. Valuation (tools/valuation.py, earnings / P/B model)

Normalised EPS $9.50, growth 6% then 4.5%, ROE 11%, exit P/B 1.45x (~14x year-5 EPS, a cyclical multiple), discount 10%.
Intrinsic $104.76 → after 40% MOS $62.86; price for 20%/yr $87.51. **Buy price $62.86.** Expected return at $268: −5.5%/yr.

## 5. Decision

**Watch, buy price $62.86** (high risk). The best asset in power, but we can't pay for peak earnings. If Murphy prefers, this
could equally sit in Too hard under rule 2.
