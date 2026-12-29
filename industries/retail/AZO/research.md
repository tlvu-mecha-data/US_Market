# AZO — AutoZone

> **Current buy price: $2,084.44** (2026-12-29: fair value $2,977.78 less a 30% margin of safety). The owner dropped the old 20%-a-year return test that day, so any price or decision below that rests on it is history. Figures: `valuation.md`. <!-- buy-price-rule-2026-12-29 -->

| | |
|---|---|
| Industry | retail (auto parts; retail study row 62c) |
| Exchange | NYSE |
| Updated | 2026-12-18 |
| Status | Watch |
| Intrinsic value (USD/share) | $2,978 |
| Old buy price, before 2026-12-29 (USD/share) | **$1,634** (price $2,962.94, Webull close 2026-12-17) |
| Risk / margin of safety | Medium / 30% (business low risk; debt-funded buybacks, falling return on new capital) |
| ROE on start-of-year equity | Not usable: equity negative every year FY2017–26 (−$2.5B at 29 Aug 2026). Return on capital used instead |
| Return on capital (start of year) | 41–105% every year FY2018–26; 53% in FY2026 (after-tax EBIT ÷ debt + equity − cash, leases excluded) |
| $ earned per $1 retained | 39c on capital FY2017–26 (pass); 9c FY2022–26 (fail) |

> Labels: **[Fact]** with a source · **[Inference]** ours · **[Reference]** third party, not verified.
> Deep dive done in Duet (2026-12-18), lean pass. FY2017–26 and Q1 FY2027 from Webull; stores, buybacks, debt, EBITDAR, LIFO,
> SBC and company ROIC from AutoZone's Q4/FY2026 and Q1 FY2027 8-K Ex. 99.1 (sec.gov stored copies). SEC EDGAR structured data
> not reachable from Duet. Plain-English write-up for Murphy (Claude Doc "AutoZone (AZO) deep dive"):
> https://claude.ai/artifact/9ZkxG3F4f2Z39YiScjyWAY

## 0. Thesis summary

- **How it makes money:** 8,081 auto parts stores (6,902 US, 1,012 Mexico, 167 Brazil) at 21 Nov 2026; mostly do-it-yourself
  drivers, with repair shops ("commercial") growing fastest. [Fact: Q1 FY2027 8-K] [Reference: split from company descriptions]
- **Moat:** parts within the hour via mega hubs and nearby distribution; ageing US fleet. [Inference]
- **Quality:** operating margin 16.1–20.5% FY2017–26 (avg 19.1%); never a loss; EPS +14.8%/yr (net income +8.1%/yr, shares
  −5.9%/yr). [Fact: Webull]
- **Capital allocation:** buybacks $22.4B FY2017–26 vs net income $20.6B and FCF $19.6B; the gap is new debt. Adjusted
  debt/EBITDAR held at 2.5×. [Fact: Webull, 8-K]
- **Valuation:** normal owner earnings ~$3.1B vs EV ~$57.3B (18.5×, 5.4% yield). Intrinsic ~$2,978; buy price **$1,634**;
  expected ~8%/yr at $2,963 (exit 16×), ~11%/yr if the multiple stays at 18.5×. **Watch.**

## 1. Sales, margins, earnings (USD millions)

| FY (ends late Aug) | Revenue | Growth | EBIT | EBIT margin | Net income | EPS (diluted) | Return on capital (start) |
|---|---|---|---|---|---|---|---|
| 2017 | 10,889 | — | 2,080 | 19.1% | 1,281 | 44.07 | — |
| 2018 | 11,221 | 3.1% | 1,811 | 16.1% | 1,338 | 48.77 | 41% |
| 2019 | 11,864 | 5.7% | 2,216 | 18.7% | 1,617 | 63.43 | 52% |
| 2020 | 12,632 | 6.5% | 2,418 | 19.1% | 1,733 | 71.93 | 56% |
| 2021 | 14,630 | 15.8% | 2,945 | 20.1% | 2,170 | 95.19 | 76% |
| 2022 | 16,252 | 11.1% | 3,271 | 20.1% | 2,430 | 117.19 | 101% |
| 2023 | 17,457 | 7.4% | 3,474 | 19.9% | 2,528 | 132.36 | 105% |
| 2024 (53 wk) | 18,490 | 5.9% | 3,789 | 20.5% | 2,662 | 149.55 | 90% |
| 2025 | 18,939 | 2.4% | 3,610 | 19.1% | 2,498 | 144.87 | 65% |
| 2026 | 20,339 | 7.4% | 3,723 | 18.3% | 2,573 | 152.55 | 53% |

[Fact: Webull] FY2018 EBIT includes a one-off write-down and net income a $191M tax-reform gain; FY2017 has the 35% tax rate.
Revenue CAGR FY2017–26 7.2%; net income 8.1%; EPS 14.8%. Return on capital = EBIT × (1 − 22%) ÷ (total debt + equity − cash)
at the start of the year; operating leases excluded on both sides (rent is inside EBIT). [Inference]

Q1 FY2027 (12 weeks to 21 Nov 2026): sales $4.96B (+7.2%), US comps +3.5%, op margin 18.1% (16.9%), EPS $37.51 (+20.9%),
helped by a 167 bp LIFO credit; opex 34.6% of sales vs 34.0% (growth spending). [Fact: Q1 FY2027 8-K]

## 2. Returns: why ROE is replaced

Equity −$1.43B (FY2017) → −$4.75B (FY2024) → −$2.50B (FY2026). ROE on start-of-year equity is negative or undefined every year
and says nothing about the business. [Fact: Webull] [Inference]

**Retained-earnings test (on capital).** Capital (debt + equity − cash) rose from $3,408m (FY2017) to $6,653m (FY2026):
+$3,245m. After-tax EBIT rose $1,282m a year: **39c per $1 (pass).** But FY2022 → FY2026: capital +$4,074m, after-tax EBIT
+$353m: **~9c per $1 (fail)**; FY2023 → FY2026 ~6c. New hubs, distribution centres and foreign stores have not paid off yet,
and FY2025–26 LIFO charges depress EBIT (61 bp in FY2026 ≈ $0.12B). Even adding that back the recent test stays below 20c.
Company-reported adjusted after-tax ROIC (with leases): 41.3% FY2025 → 35.8% FY2026. [Inference from Webull; Fact: 8-K]

## 3. Debt and buybacks

- Debt $5.1B (FY2017) → $9.5B (FY2026) → $9.28B (Q1 FY2027); adjusted debt/EBITDAR 2.5× (target). EBIT ÷ interest ≈ 7.9×
  (FY2026). [Fact: Webull, 8-K]
- Buybacks FY2026 $2.0B (579k sh at ~$3,496); Q1 FY2027 $877M (279k at ~$3,136); $730M authorisation left. Shares
  29.1m → 15.9m in ten years. [Fact: 8-K, Webull]
- Capex $0.46B (FY2020) → $1.43B (FY2026) → $1.65B planned FY2027; D&A $0.68B, so ~$0.75–1.0B a year is growth. FCF ~$1.8B.

## 4. Valuation (EV / owner earnings)

- Normal unlevered owner earnings: FY2027 revenue ~$21.6B (+~6%; Q1 +7.2%) × 18.5% operating margin (10-year average 19.1%,
  but 18.3% in FY2026 and costs rising faster than sales) = $3,996m × (1 − 22%) = $3,117m → **$3,100m**. Maintenance capex
  ≈ D&A; SBC (~$137m) inside EBIT.
- EV: 16.2m diluted shares × $2,962.94 = $48.0B + debt $9.28B = **$57.3B → 18.5× OE (5.4% yield)**.
- Growth 7% years 1–5, 5% years 6–10, 3% after; discount 10%; payout 70%; exit 16× OE after 5 years. [Inference/Guess]
- Result (`valuation.md`): intrinsic **$2,977.78**; × 0.70 = $2,084; highest price for 20%/yr **$1,633.81 = buy price**.
- Expected return at $2,962.94: ~8%/yr (exit 16×); ~11%/yr if the multiple stays at 18.5×. [Inference]

## 5. Risks and issues

- **Falling return on new capital** (see §2) while spending rises again in FY2027.
- **Debt-funded buybacks:** equity −$2.5B; safe at 2.5× but depends on debt markets.
- **Cost deleverage:** opex growing faster than sales from growth initiatives.
- **Tariffs / inflation:** passed on so far; tariff refunds helped FY2026 gross margin (+48 bp). LIFO swings move margins.
- **Electric vehicles** need fewer parts; slow-moving. [Inference]
- **Legal / management:** no red flags. Routine cases: Pennsylvania website-tracking settlement (~$1.23M), FMLA retaliation
  settlement, 401(k) case won at trial. [Reference: classaction.org, Law360, Bloomberg Law — headlines only] TODO: 10-K Item 3.

## 6. AutoZone vs O'Reilly (row 62b)

| | AZO | ORLY |
|---|---|---|
| EV / normal OE | 18.5× | 27.1× |
| Expected return at price | ~8%/yr | ~4%/yr |
| Op margin, 10 years | 16.1–20.5% | 18.9–21.9% |
| Return on capital, latest | 53% (FY2026) | 67% (2025) |
| 20c test, full decade | 39c | 81c |
| Buy price vs price | $1,634 vs $2,963 | $40 vs $87.10 |

AZO is the cheaper of the two; ORLY has steadier returns on new money. Neither is near its buy price. [Inference]

## 7. Decision

**Watch, buy price $1,634.** Review on Q2 FY2027 results (early March 2027), or if the price falls toward $2,000.
