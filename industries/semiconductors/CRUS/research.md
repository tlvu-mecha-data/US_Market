# CRUS — Cirrus Logic

> **Current buy price: $67.10** (2026-12-29: fair value $111.83 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | semiconductors (fabless audio and mixed-signal chips, mostly for iPhones) |
| Exchange | NASDAQ |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value | $112 |
| Buy price | **$67** (price $108.25, Webull 2026-12-18 intraday; close 2026-12-17 $110.45) |
| Risk / margin of safety | High / 40% (about 91% of sales go to one customer, Apple) |
| ROE on start-of-year equity (5y avg) | 18% (FY2022–26: 23.5%, 11.1%, 16.6%, 18.3%, 21.2%) |
| $ earned per $1 retained | 63 cents over FY2021→26 (passes); ~45 cents over FY2017→26 (passes) |

> Labels: **[Fact]** with a source in company filings · **[Inference]** our own reasoning · **[Reference]** third party, not verified · **[Guess]**.
> Deep dive done in Duet (2026-12-18), lean pass. **Numbers:** data.sec.gov was blocked from this session, so yearly figures are
> Webull's annual statements (fiscal year ends late March). Q2 FY2027 revenue, net income, segment split and SBC were checked
> against Cirrus's earnings release of 2026-11-04 (match). Apple share, foundries, staff and the IRS dispute are from the FY2026
> annual report on Cirrus's IR site.

Plain-English doc: https://claude.ai/artifact/WpS4Xj8CKYwzKHRMGFp4Li

## 0. Thesis summary

- **How it makes money:** designs (does not make) small chips that run sound and power inside phones: audio codecs and speaker
  amplifiers ("Audio", ~55% of sales) and "high-performance mixed-signal" chips (haptics drivers that make the phone buzz,
  camera and battery/power chips, ~45%). Wafers come from TSMC (Taiwan) and GlobalFoundries (Singapore, Germany). [Fact: FY2026
  annual report; Q2 FY2027 release]
- **One customer:** Apple bought about **91%** of sales in FY2026 (89% FY2025, 87% FY2024), through several contract
  manufacturers. [Fact: FY2026 annual report]
- **Why it is good:** no debt, ~$1.1B cash and investments, never a loss in 10 years, gross margin ~52%, operating margin
  19–23% in FY2024–26. Shares fell from 64.3M (FY2017) to 49.5M (Sep 2026): buybacks take 76–95% of profits. [Fact: Webull]
- **Why it is not great:** sales grew only 2.6% a year FY2017→26 ($1.54B → $2.0B). Its fate rides on iPhone volumes and on Apple
  keeping Cirrus chips in each new model. EPS grew ~8% a year mostly through buybacks. [Fact: Webull; Inference]
- **Verdict:** Watch. A decent, honest, cash-rich business at a fair price, but not cheap enough for one-customer risk.
  Buy below **$67**.

## 1. Business and moat

- Custom chips co-designed with Apple each year; content per phone and Apple's choices decide revenue. Switching cost exists
  (years of joint design, software, tuning) but resets at each new iPhone. [Inference]
- New areas: PC audio/power chips (laptops), cars, AI glasses (xMEMS speaker platform shown Dec 2026 [Reference: news]).
  Still small. Bought INVENTVM Semiconductor in Oct 2026 (price TODO). [Fact: Q2 FY27 release headline]
- Moat: narrow, tied to Apple's trust. Apple has brought chips in-house before (modems, processors); audio and haptics could
  follow. [Inference]

## 2. Numbers (Webull annual, $M)

| FY | Revenue | Net income | Net margin | ROE (start equity) | Buybacks |
|---|---|---|---|---|---|
| 2017 | 1,539 | 261 | 17.0% | — | 16 |
| 2018 | 1,532 | 162* | 10.6% | 14.1% | 190 |
| 2019 | 1,186 | 90 | 7.6% | 7.7% | 171 |
| 2020 | 1,281 | 159 | 12.5% | 13.9% | 120 |
| 2021 | 1,369 | 217 | 15.9% | 17.6% | 121 |
| 2022 | 1,781 | 326 | 18.3% | 23.5% | 179 |
| 2023 | 1,898 | 177** | 9.3% | 11.1% | 230 |
| 2024 | 1,789 | 275 | 15.3% | 16.6% | 202 |
| 2025 | 1,896 | 332 | 17.5% | 18.3% | 283 |
| 2026 | 1,997 | 414 | 20.7% | 21.2% | 314 |
| H1 FY27 | 1,019 | 192 | 18.8% | — | 162 |

\* after a $60M US tax-reform charge. \*\* after a ~$96M one-off charge.
- Stock-based pay ~$80M a year (~4% of sales), already counted in net income. [Fact: Q2 FY27 release: $38.9M in H1 FY27]
- Cash flow: operating cash flow above net income most years; capex only 1–2% of sales. [Fact: Webull]

## 3. Quality tests

- **ROE on start-of-year equity:** 5-year average 18%; best 23.5%. Equity carries $436M of goodwill from old deals. [Computed]
- **Retained earnings test:** FY2021→26: kept $312M, profit rose $197M = **63 cents per $1** (passes). FY2017→26: ~45 cents
  (passes). [Computed; valuation.md]

## 4. Management and red flags

- No debt, no dividend, steady buybacks; new $500M buyback approved Oct 2026. [Fact: Q2 FY27 release]
- **IRS dispute:** the IRS proposes ~$168M extra tax plus ~$64M penalties on FY2017–19 transfer pricing; Cirrus disagrees and
  says it has reserved enough. Worst case ~$4.6 a share, covered by cash. [Fact: FY2026 annual report risk section]
- No sign of dishonesty found. TODO: need proxy (pay, insider selling) and 10-K Item 9A (controls); the annual report text read
  did not include them.

## 5. Risks

1. **Apple** ~91% of sales: lost sockets or in-house chips would cut earnings sharply. [Fact + Inference]
2. **iPhone volumes 2027:** KeyBanc downgraded the stock in 2026 on Apple cutting builds because memory costs push phone prices
   up. [Reference: news, not filings]
3. **PCs:** management says the PC outlook has worsened three calls in a row (memory shortages); Q3 FY27 guide $510–570M,
   gross margin 51–53% as a GlobalFoundries wafer benefit ends. [Fact: Q2 FY27 release; Reference: call summary]
4. Taiwan foundry concentration; tariffs and export rules. [Fact: FY2026 annual report]

## 6. Valuation

- Normal unlevered owner earnings **$355M**: ~$2.0B sales × 21% operating margin, 18% tax, plus D&A above capex. Interest
  income left out because the cash is counted separately. [Inference]
- EV at $108.25 = $4.5B (market cap $5.5B less ~$0.9B spare cash and investments) = **12.8× owner earnings** (7.8% yield).
- Growth 3% (years 1–5), 2% after; 10% discount rate → intrinsic **$112**. 40% margin (high risk) → **$67**.
  Highest price for 20% a year (12× exit, 85% handed back) → $77. Buy price = lower = **$67**.
- Expected return at $108: ~9% a year. Stock is down from a 52-week high of $180. [Fact: Webull snapshot]

## 7. What would change the view

- Apple share falling below ~75% with non-Apple sales growing (PCs, cars, glasses) → lower risk, 30% margin → ~$78.
- Apple moving audio or haptics chips in-house → Too hard.
- Review on Q3 FY2027 results (early Feb 2027) and the FY2027 10-K (May 2027).

## TODOs

- 10-K FY2026 Item 9A, legal proceedings, segment table; proxy (CEO pay, insider sales); INVENTVM price; lease liability.
