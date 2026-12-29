# MATX — Matson, Inc.

> **Current buy price: $89.26** (2026-12-29: fair value $148.76 less a 40% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | transportation (Jones Act ocean shipping + China–US expedited) |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $149 (on ~$340m normal owner earnings) |
| Old buy price, before 2026-12-29 (USD/share) | **$83** (price $194.88, Webull close 2026-12-17) |
| Risk / margin of safety | High / 40% |
| ROE on start-of-year equity | 11–24% in normal years (2017–20, 2023–25); 97% / 64% in the 2021–22 boom; ~21% 2026E |
| $ earned per $1 retained | 2016–25: ~19c (borderline fail); 2020–25: 14c (fail) |
| Expected return at today's price | ~0% a year on normal profit and a 12x exit; ~8% if today's ~18x holds |

> Labels: **[Fact]** with a source · **[Inference]** ours · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass. FY2016–25 and 2026 quarters from Webull statements; Q3 2026 checked against
> Matson's Q3 2026 release (8-K Ex. 99.1, filed 2026-11-04): net income $209.4m, EPS $6.96, debt $331.2m, cash $221.9m, CCF
> $298.6m, Q4 outlook. SEC EDGAR structured data not reachable from Duet. TODO: 10-K segment history (China vs home lanes) and
> lease note.
> Plain-English write-up for Murphy (Claude Doc "Matson (MATX) deep dive"): https://claude.ai/artifact/KM6CWngJUDm8m5TohiEr71

## 0. Thesis summary

- **How it makes money:** Jones Act container/car shipping to Hawaii, Alaska and Guam (protected: only US-built, US-crewed ships
  may carry cargo between US ports); expedited China–Long Beach services (CLX/MAX) that charge a premium for speed; Logistics;
  35% of SSAT terminals. [Fact: business description; Q3 2026 release]
- **Why it is decent:** home lanes are a near-duopoly; little debt ($331m vs $222m cash, Q3 2026); shares cut from 43.3m (2019)
  to 29.6m with boom-year cash. [Fact: Webull; Q3 release]
- **Why it is not great:** profits are driven by the China lanes and swing ~5–10x (NI $83m 2019 → $1,064m 2022 → $297m 2023).
  Q3 2026 ocean profit +62% on China volume +16% and high rates vs a tariff-muted 2025 peak. [Fact: Q3 release]
- **Valuation:** ~18x normal owner earnings at $194.88. Buy price **$83**. **Watch.**

## 1. Key numbers (USD millions, Webull)

| Year | Revenue | Net income | EPS | Equity end | Total debt | ROE on start equity |
|---|---|---|---|---|---|---|
| 2016 | 1,942 | 81 | 1.85 | 472 | 739 | — |
| 2017 | 2,047 | 77* | 1.78* | 677 | 857 | 16.3% |
| 2018 | 2,223 | 109 | 2.53 | 755 | 856 | 16.1% |
| 2019 | 2,203 | 83 | 1.91 | 806 | 958 | 10.9% |
| 2020 | 2,383 | 193 | 4.44 | 961 | 745 | 24.0% |
| 2021 | 3,925 | 927 | 21.47 | 1,667 | 615 | 96.5% |
| 2022 | 4,343 | 1,064 | 27.07 | 2,297 | 505 | 63.8% |
| 2023 | 3,095 | 297 | 8.32 | 2,401 | 429 | 12.9% |
| 2024 | 3,422 | 476 | 13.93 | 2,652 | 391 | 19.8% |
| 2025 | 3,345 | 445 | 13.81 | 2,759 | 352 | 16.8% |
| 9M 2026 | 2,841 | 395 | 13.08 | 2,928 (Q3) | 331 (Q3) | ~21% (2026E) |

\* 2017 excludes a $155m tax-reform gain. 2026E net income ~$570m [Inference: 9M actual + Q4 operating income guided ~50% above
Q4 2025's $143.7m, ~20% tax].

## 2. Cycle, tariffs and normal earnings

- [Fact] April 2025 tariffs disrupted Transpacific demand and muted the 2025 peak season (Q3 2026 release). 2026 rebounded.
- [Inference] Home lanes are roughly flat-volume, price-led. The China premium is real but depends on US–China trade, e-commerce
  rules and how crowded the Pacific is. 2023 (NI $297m) is the best guide to a bad China year after the boom.
- [Inference] Normal net income ~$400m (2023–25 avg $406m). New Jones Act ships cost far more than the old ones they replace
  (~$375m new-ship spending in 2026, Q3 release), so upkeep capex is set at 1.3x D&A → normal owner earnings ~$340m.

## 3. Quality tests

- ROE on start equity 11–24% in normal years, near 17% recently; boom years far higher.
- Retained earnings test: 2016–25 retained $1,943m, NI +$364m → ~19c (borderline fail); 2020–25 14c (fail; window starts low but
  ends below the boom). Buybacks are the main use of cash, which is fine.

## 4. Valuation (tools/valuation.py, `valuation.md`)

- EV ~$6.0bn on $340m owner earnings = 17.8x. Intrinsic value $149; after 40% MOS $89; 20%-a-year price $83 → buy price **$83**.
- Bull check: $450m normal OE and a 15x exit → 20%-a-year price ~$130 [Inference, scaled from the sensitivity table].

## 5. Issues and red flags

- No governance or accounting red flags found in this lean pass. Main risks are business risks: China–US trade policy, e-commerce
  rules, ocean rate cycle, costly fleet renewal. JP Morgan cut its target to $280 on 2026-12-02 [Reference: Benzinga via Webull].

## 6. Decision

**Watch, buy at $83 or below.** Revisit on the FY2026 10-K (late Feb 2027) and on any sharp drop in a weak China year.
