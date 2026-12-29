# CP — Canadian Pacific Kansas City (CPKC)

> **Current buy price: $29.45** (2026-12-29: fair value $42.07 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | transportation |
| Exchange | NYSE (also TSX: CP) |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $42 (20%-return price $27.63; sensitivity $16–50 for growth 3–11%, exit 14–26x) |
| Old buy price, before 2026-12-29 (USD/share) | **$27.63** (price $87.98, Webull close 2026-12-17; $88.48 intraday 12-18) |
| Risk / margin of safety | Medium / 30% |
| ROE on start-of-year equity | 35–39% 2019–21; 10.4% / 10.1% / 9.0% / 8.6% 2022–25; ~8% 2026 pace |
| $ earned per $1 retained | ~6c per share 2020–25 (fails 20c); 14c on company totals (flattered by KCS bought with shares) |

> Labels: **[Fact]** with a source · **[Inference]** ours · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass. CPKC reports in **Canadian dollars**; FY2018–25 from Webull annual statements
> (CAD), 2026 from Webull quarterly and CPKC's Q3 2026 release (8-K exhibit 99.1, sec.gov). USD figures at 1 USD = 1.4449 CAD
> (Bank of Canada, 2026-12-17, same as CNI). SEC EDGAR structured data not reachable from Duet. Plain-English write-up for
> Murphy (Claude Doc "Canadian Pacific Kansas City (CPKC) deep dive"): https://claude.ai/artifact/3VX5MqxVidPHzuBxpEWx5M

## 0. Thesis summary

- **How it makes money:** the only single railroad network joining Canada, the US and Mexico (Canadian Pacific + Kansas City
  Southern, control since 2023-04). Bulk (grain, fertilizer/potash, coal, energy and chemicals), autos, intermodal. [Fact: Q3 2026
  release; Inference on mix]
- **Moat:** track cannot be duplicated; best-in-class cost (core adjusted operating ratio 59.9% in 2025, a company record). [Fact: Q4 2025 release]
- **Why only Watch:** the KCS price. Paid with ~262m new shares and ~C$10.5B new debt; ~C$22B goodwill + intangibles; ROE on
  start equity dropped from ~37% to ~9%. Today's price is ~32× normal owner earnings. Expected ~1%/yr at a 20× exit. [Inference]

## 1. Financials (CAD millions, Webull annual)

| Year | Revenue | Op income | Net income | Diluted EPS | Equity end (shareholders) | Total debt | Shares out (m) | ROE on start equity |
|---|---|---|---|---|---|---|---|---|
| 2018 | 7,316 | 2,831 | 1,951 | 2.72 | 6,636 | 8,635 | 702.5 | — |
| 2019 | 7,792 | 3,124 | 2,440 | 3.50 | 7,069 | 8,757 | 685.0 | 36.8% |
| 2020 | 7,710 | 3,311 | 2,444 | 3.59 | 7,319 | 9,771 | 666.5 | 34.6% |
| 2021 | 7,995 | 3,804 | 2,852 | 4.18 | 33,829 | 20,127 | 929.7 | 39.0% |
| 2022 | 8,814 | 3,329 | 3,517 | 3.77 | 38,886 | 19,651 | 930.5 | 10.4% |
| 2023 | 12,555 | 4,382 | 3,927 | 4.21 | 41,492 | 22,494 | 932.1 | 10.1% |
| 2024 | 14,546 | 5,201 | 3,718 | 3.98 | 47,892 | 22,623 | 933.5 | 9.0% |
| 2025 | 15,078 | 5,618 | 4,141 | 4.52 | 45,877 | 23,188 | 897.6 | 8.6% |
| Q3 2026 | 9M 12,084 | 9M 4,217 | 9M 2,787 | 9M 3.14 | 45,779 | 25,846 | 870.8 | ~8.1% (annualized) |

Notes [Fact: Webull; Inference on reading]:
- KCS: shares issued Dec 2021 (~262m); KCS held in a voting trust until 2023-04-14 (shown as a C$42–45B long-term investment in
  2021–22), then consolidated. 2023 GAAP net income includes the KCS remeasurement (Webull: C$-3.9B before and +C$7.8B
  extraordinary items). 2025 includes a C$333m gain on selling an equity investment. Core adjusted EPS: 2024 C$4.25, 2025 C$4.61
  (+8%); 2026 guide low double-digit growth. [Fact: Q4 2025 release; Railway Age 2026-10-28]
- 2024 equity includes ~C$3.3B currency translation gain on US/Mexico assets (other equity −621 → 2,685).
- Q3 2026: revenue C$4,219m (+15%), RTM +6%, reported OR 64.8%, core adjusted OR 61.9% (fuel cost −190 bp), core adj EPS C$1.28 (+16%). [Fact: Q3 2026 release]
- Goodwill C$19.1B + intangibles C$2.9B at Q3 2026 vs shareholders' equity C$45.8B.

## 2. Retained earnings test (20 cents per $1 kept)

- **Per share, 2020→2025:** EPS 2021–25 sum C$20.66 − dividends C$4.14 = C$16.52 kept per share. EPS C$3.59 → C$4.52 (+C$0.92;
  core basis +~C$1.08). → **~6c per $1** (fails). [Inference from Webull figures]
- **Company totals (tools/valuation.py):** 14c per $1 (US$8.4B kept, net income +US$1.2B). Flattered: KCS's profit came in
  through ~C$26B of new shares, not retained money. Fails either way.
- Industry study table (Webull): 6c (5y) / 9c (9y). Consistent.

## 3. Management, capital allocation, issues

- CEO Keith Creel (PSR operator, Hunter Harrison school). Strong operator; deal-maker. [Reference]
- **Buybacks with borrowed money:** 9M 2026 cash from operations C$4,252m − capex C$2,035m ≈ C$2.2B free cash; dividends C$0.64B
  + buybacks C$3.43B (28.1m shares at ~C$122 avg; Q3 at C$128.80). Debt C$23.2B → C$25.8B, plus C$1.8B notes 2026-10-06.
  Net debt / TTM EBITDA (C$5,830m op income + C$2,079m D&A) ≈ 3.2×. [Fact: Q3 release, Webull; Inference on ratio]
- **Trade policy:** cross-border franchise most exposed to tariffs and the 2026 USMCA review; CEO (2026-03-19) said foreign
  investment in new Mexican plants is on hold pending a deal; Mexico–Canada traffic grew from ~2% to >3% of revenue. [Reference: FreightWaves]
- **Tax disputes:** Mexico SAT 2014 assessment C$528m (ICSID arbitration filed 2026-03-24 under CPTPP); Mexico 2020–21 settlement
  C$20m paid + C$17m tax; CRA reassessment of prior KCS years, C$94m tax expense Q3 2026, objection filed. [Fact: Q3 2026 release]
- **UP–NS merger:** CPKC is opposing it at the STB (C$44m advisory costs YTD 2026). A bigger coast-to-coast rival is a competitive risk. [Fact: Q3 release; Inference]
- **Safety:** Q3 2026 FRA train accidents 0.46 per million train-miles (−60%), personal injuries 1.12 per 200k hours (vs 0.93). Lac-Mégantic
  leave applications dismissed by the Supreme Court of Canada (2026-05-14); cleanup order annulment agreed 2026-10-16. Environmental provisions C$247m. [Fact: Q3 2026 release]
- Jefferies downgrade to Hold, target $100 (2026-12-08), no reason given. [Reference: Benzinga via Webull]
- No sign of dishonesty → not Too hard.

## 4. Valuation (details in valuation.md)

- Normal unlevered owner earnings ≈ **C$4,300m = US$2,976m**: TTM (Q4'25–Q3'26) operating income C$5,830m × (1 − 24.75%) =
  C$4,387m + D&A C$2,079m − maintenance capex ~C$2,300m = C$4,166m; 2026 guide (core EPS ~C$5.12) gives ~C$4,600m. Cross-check:
  TTM FCF C$2,928m + after-tax interest ~C$715m + growth capex ~C$550m ≈ C$4,190m. [Inference]
- EV ≈ US$95.3B (market cap $76.7B at $87.98 × 872m, net debt $17.6B, minority $0.7B) → **32.0× OE**, 3.1% yield.
- Growth 7% (yrs 1–5), 5% (6–10), 3% terminal; discount 10%; exit 20×; MOS 30%.
- Intrinsic $42.07; after MOS $29.45; 20%-return price **$27.63** → buy price $27.63. Expected return at $87.98 ≈ **0.8%/yr**
  (≈11%/yr if the 32× multiple holds). [Inference]

## 5. Decision

**Watch.** Great railroad, bad price for owners after the KCS premium: ROE ~9%, 20c test ~6c, 32× owner earnings, debt rising
to fund buybacks. Buy price **$27.63**. Review on Q4 2026 results and 2027 guidance (late Jan 2027).

## TODO

- Operating lease liability from the FY2025 10-K (small).
- KCS purchase-accounting amortization per year (core adjusted add-back) from the 10-K reconciliation.
