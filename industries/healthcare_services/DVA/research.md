# DVA — DaVita Inc.

> **Current buy price: $68.61** (2026-12-29: fair value $114.35 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | healthcare_services (kidney dialysis) |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | ~$114 (bear ~$54 if operating profit stays flat; bull ~$145 at +3%/yr) |
| Old buy price, before 2026-12-29 (USD/share) | **$69** (intrinsic less 40%; price $162.87, Webull close 2026-12-17, so ~58% fall needed). The repo tool's whole-business 20% test gives $37; the shareholder-level 20% price is ~$125 (section 6) |
| Risk / margin of safety | High / 40% (debt ~3.4x EBITDA, commercial-payer dependence, flat volumes, HHS kidney plan, past fraud settlements) |
| ROE on start-of-year equity | Meaningless: equity went from $4.6bn (2016) to -$591m (Q3 2026) through buybacks; computed ROE runs 14% → 617%. On capital used (debt + equity incl. partners − cash, ~$11.3bn incl. $7.5bn goodwill) after-tax operating return ~12-13% |
| $ earned per $1 retained | **n/a** classic (2019-25 buybacks $9.9bn vs net income $5.5bn: nothing retained). **On capital: ~35c** (capital +$0.83bn 2019→Q3 2026; after-tax operating profit to DaVita +$0.29bn) → passes |

> Plain-English Claude Doc: https://claude.ai/artifact/4j3aMjp4gcvvFxS4hEQ1iS

> Labels: **[Fact]** with a source · **[Inference]** our reasoning · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass. **Numbers:** data.sec.gov blocked for this session; yearly figures are
> Webull's annual statements 2016-2025 and quarters to Q3 2026. Q3 2026 revenue ($3,578m), operating income ($499m), diluted
> EPS ($3.40), total debt ($10,832m), leverage 3.38x, 63.4m shares, buybacks and 2026 guidance checked against DaVita's Q3 2026
> results release (8-K ex. 99.1, copy on stockanalysis.com) and match.

## 0. Thesis summary

- **How it makes money:** ~2,600 US dialysis clinics plus home dialysis and some international clinics. Patients with kidney
  failure need treatment ~3x a week. Medicare pays a fixed bundled rate for most patients; commercial insurers pay several
  times more for a minority of patients, and that minority produces nearly all the profit [Reference: industry study; TODO
  confirm mix in 10-K]. DaVita and Fresenius treat most US patients [Reference].
- **Quality:** revenue $10.7bn (2016) → $13.6bn (2025), profit every year. But reported operating income was $2.03bn in 2016
  and $2.03bn in 2025 [Fact: Webull]; TTM $2.11bn; 2026 adjusted guide $2,175-2,250m [Fact: Q3 release]. US treatments per
  day +1.2% y/y, +0.4% normalized non-acquired [Fact: Q3 release].
- **Capital allocation:** no dividend; everything to buybacks, funded by free cash and added debt. Shares 194.6m (2016) →
  63.4m (Sep 2026) [Fact: Webull; Q3 release]. 2019-2025 buybacks $9.9bn vs net income $5.5bn (180%); 2019 included the
  $4.3bn DaVita Medical Group sale proceeds [Reference]. EPS ~$4 → ~$13.5 TTM is mostly the share count.
- **Management:** CEO Javier Rodriguez [Reference]. Capital allocation is shareholder-friendly but leans on leverage.
- **Biggest risks:** commercial rate pressure and payer mix; flat patient numbers; GLP-1 drugs slowing kidney disease; HHS
  Kidney Care National Plan (Oct 20, 2026); debt; history of government settlements.

## 1. Business and moat

Dialysis is a must-have, recurring treatment with local scale advantages (clinic density, nephrologist relationships, supply
contracts). Two national players. The moat is real but the pricing power is not: Medicare sets most prices, and commercial
insurers push back. [Inference]

## 2. Numbers (Webull, USD m)

| Year | Revenue | Op. income | NI to DaVita | Buybacks | DaVita equity end | Total debt | Shares end (m) |
|---|---|---|---|---|---|---|---|
| 2016 | 10,707 | 2,030 | 880 | 1,061 | 4,648 | 9,105 | 194.6 |
| 2019 | 11,388 | 1,610 | 811 | 2,372 | 2,133 | 8,108 | 125.8 |
| 2021 | 11,619 | 1,797 | 978 | 1,599 | 756 | 8,908 | 97.3 |
| 2023 | 12,140 | 1,595 | 692 | 320 | 1,056 | 8,392 | 88.8 |
| 2024 | 12,816 | 2,071 | 936 | 1,500 | 121 | 9,447 | 80.5 |
| 2025 | 13,643 | 2,029 | 747 | 1,805 | -651 | 10,273 | 68.5 |
| TTM Q3'26 | 14,168 | 2,110 | 920 | ~1,100 | -591 | 10,832 | 63.4 |

Partners' share (noncontrolling interests) TTM ~$299m; interest ~$600m/yr at 5.54% [Fact: Q3 release].

## 3. Returns and the 20-cent test

- ROE on start equity is meaningless (equity driven to zero and below by buybacks; tool shows 14% → 617%).
- Classic retained-earnings test: n/a, nothing retained.
- On capital used: invested capital (total debt + total equity incl. partners − cash) $10.49bn (2019) → $11.33bn (Q3 2026),
  +$0.83bn. Operating income $1,610m → $2,110m TTM; after 24% tax and less the rise in partners' share ($210m → $299m), DaVita's
  after-tax operating profit rose ~$0.29bn → **~35c per extra $1 → passes**. Much of the gain is Medicare/commercial rate
  increases on a flat patient base, not new clinics. [Inference]

## 4. Issues and red flags

1. **Debt** $10.8bn, 3.38x leverage (covenant max 5.0x) [Fact: Q3 release]. Negative book equity.
2. **Commercial payers:** the Q3 release flags downward pressure on commercial rates and unfavorable YTD payer mix [Fact].
3. **GLP-1 drugs:** semaglutide's FLOW trial showed slower kidney-disease progression [Reference]; long-run risk to new patient
   numbers. [Inference: slow, 5-10 year effect]
4. **HHS Kidney Care National Plan** (Oct 20, 2026): more competition, home dialysis, transplants; no payment changes spelled
   out yet. Stock fell 6.4% to $175.08 that day [Reference: Healio 2026-10-22; StockStory].
5. **Pomerantz investor "investigation"** opened Oct 27, 2026 [Reference: IBTimes 2026-11-03]; law-firm marketing, nothing
   proven.
6. **Government settlements:** $34.5m kickbacks (DOJ, July 2024) [Reference: justice.gov]; earlier ~$350m (2014, JV
   kickbacks), ~$450m (2015, drug waste), ~$270m (2017, DaVita Medical Group coding) [Reference; TODO verify in 10-K]. Pattern
   of billing/kickback cases = reason for the high margin of safety; not a fresh dishonesty finding, so not Too hard.
7. 2025 ransomware incident; $62m China impairment in Q3 2026 [Fact: Q3 release].

## 5. Berkshire Hathaway

~28.3m shares after an Oct 27, 2026 sale of 382,563 shares at ~$180.43 ($69m) [Reference: IBTimes, Form 4], ~45% of shares.
Under a share repurchase agreement dated April 30, 2024, Berkshire sells shares back to DaVita so its stake stays at or below
45% as DaVita buys back stock [Reference: agreement filed as 8-K exhibit; TODO read terms]. So the sales are mostly mechanical
[Inference].

## 6. Valuation

- **Unlevered owner earnings ~$1,400m:** operating income ~$2,150m + ~$100m depreciation above maintenance capex = $2,250m,
  × (1 − 24%) = $1,710m, less ~$300m to JV partners. EV $20.96bn → **EV/OE 15.0x** (EV/EBITDA ~7.2x).
- **Intrinsic (DCF 10%, growth 2%):** EV ~$17.85bn → equity ~$7.3bn → **~$114/share**. 0% growth → ~$54; 3% → ~$145.
- **Buy price:** $114 × (1 − 40%) = **$69** (override in valuation.yaml).
- **Shareholder-level 5-year model** (levered FCF ~$1,050m growing 2%, new debt +2%/yr to keep leverage, exit EV/OE 14x):
  expected return at $162.87 ≈ **12%/yr** (bear 0% growth, 12x: ~3%; bull 3%, 16x: ~18%). 20%-a-year price ≈ $125
  (bear $92, bull $153). The tool's whole-business test (20% on EV) gives $37 and 7.3% at today's price; that test ignores
  the permanent leverage, so we use the stricter of intrinsic-less-MOS and the shareholder 20% price. [Inference]

## 7. Decision

**Watch, buy price $69.** Review at Q4 2026 results (Feb 2027), the 2026 10-K, any HHS payment detail, or price near $70-90.

## TODO

- Confirm commercial vs government patient mix and the 2014/2015/2017 settlements in the 10-K.
- Read the Berkshire repurchase agreement terms.
- Maintenance vs development capex split from the 10-K.
